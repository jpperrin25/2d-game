extends SceneTree
const SAVE := "user://orpheus-v23-zones-test.json"
var game: Node2D
var checks:=0
var failures:=0

func _initialize() -> void:
	call_deferred("_run")

func expect(ok:bool, title:String) -> void:
	checks+=1
	if not ok:
		failures+=1
		printerr("FAIL: "+title)
	else: print("PASS: "+title)

func door(src:String,dst:String) -> Dictionary:
	for d:Dictionary in game.world["rooms"][src]["doors"]:
		if d["to"]==dst: return d
	return {}

func archive(room_id:String, aid:String) -> Dictionary:
	for a:Dictionary in game.world["rooms"][room_id].get("archives",[]):
		if a["id"]==aid: return a
	return {}

func _run() -> void:
	game=load("res://scenes/main.tscn").instantiate()
	game.save_path=SAVE
	root.add_child(game)
	await process_frame
	game._new_run()
	var state:RunState=game.run
	var w:Dictionary=game.world
	var helper=load("res://scripts/world_data.gd")
	var report=load("res://scripts/environmental_story.gd")
	expect(helper.has_method("door_clue_known") and helper.has_method("door_is_unlocked"),"shared secret and boss gate helpers")
	if not helper.has_method("door_is_unlocked"):
		quit(1)
		return
	for boss:String in ["aeralith","kerak","iskra","basalte"]:
		state.grant_boss(boss,w["bosses"][boss])
	for key:String in ["securityKeyA","portalKeyB","missileKeyC","plasmaChargeKeyD"]:
		state.keys[key]=true
	for term:String in w["terminals"]:
		state.activate_terminal(term,w["terminals"][term])
	for spec:Array in [["A01","A03","A05","a05_warning"],["B03","B04","B01","b01_voss"],["C03","C05","C04","c04_voss"],["D04","D03","D04","d04_imprint"]]:
		var src:String=spec[0]
		var dst:String=spec[1]
		var clue_room:String=spec[2]
		var clue_id:String=spec[3]
		var d:=door(src,dst)
		expect(d.get("clue","")==clue_id and not String(d.get("trace","")).is_empty(),"authored trace and matching clue for "+dst)
		game._enter_room(src,"",Vector2.ZERO)
		expect(not helper.door_is_unlocked(d,state),"secret blocked before reading clue "+dst)
		game._do_interaction("doors",d)
		expect(game.room_id==src,"secret cannot be bypassed using interact "+dst)
		var item:=archive(clue_room,clue_id)
		expect(not item.is_empty() and String(item.get("body","")).contains(String(w["rooms"][src]["name"]).split(" — ")[0]),"clue describes actual entrance room "+dst)
		game._enter_room(clue_room,"",Vector2.ZERO)
		game._do_interaction("archives",item)
		expect(state.archives.has(clue_id) and game.mode=="archive","real archive interaction reveals clue "+dst)
		game._set_play()
		game._enter_room(src,"",Vector2.ZERO)
		expect(helper.door_is_unlocked(d,state) and game.radar.exit_visible(dst),"local radar reveals decoded entrance "+dst)
		game._do_interaction("doors",d)
		expect(game.room_id==dst and state.visited.has(dst),"decoded door opens "+dst)
		var old:Dictionary=state.encode().duplicate(true)
		old["archives"].erase(clue_id)
		var migrated:=RunState.new()
		expect(migrated.decode(old,w) and helper.door_is_unlocked(d,migrated),"legacy visited secret remains accessible "+dst)
	# Fresh station actually gates the first boss; a legitimately old save may bypass it.
	var fresh:=RunState.new()
	expect(not helper.door_is_unlocked(door("A01","A02"),fresh),"fresh run requires antenna before Aeralith")
	fresh.archives["a05_warning"]=true
	expect(helper.door_is_unlocked(door("A05","A02"),fresh),"antenna opens confinement without double jump")
	fresh.archives.clear()
	fresh.grant_boss("aeralith",w["bosses"]["aeralith"])
	expect(helper.door_is_unlocked(door("A01","A02"),fresh),"legacy Aeralith save bypasses new station gate")
	fresh.grant_boss("kerak",w["bosses"]["kerak"])
	fresh.terminals["portals"]=true
	fresh.powers["double_jump"]=true
	for spec:Array in [["B02","C01"],["B05","C01"]]:
		expect(not helper.door_is_unlocked(door(spec[0],spec[1]),fresh),"Cryostase cannot skip armurerie through "+spec[0])
	fresh.terminals["missiles"]=true
	for spec:Array in [["B02","C01"],["B05","C01"]]:
		expect(helper.door_is_unlocked(door(spec[0],spec[1]),fresh),"Cryostase unlocks once armurerie active through "+spec[0])
	fresh.grant_boss("iskra",w["bosses"]["iskra"])
	expect(door("C02","C03").is_empty(),"Iskra chamber has no direct route to Basalte")
	expect(not helper.door_is_unlocked(door("C04","C03"),fresh),"thermal gate needs the archive before Basalte")
	expect(helper.door_is_unlocked(door("C01","C04"),fresh),"cryostable signature opens cold gallery")
	fresh.archives["c04_voss"]=true
	expect(helper.door_is_unlocked(door("C04","C03"),fresh),"cold gallery proof unlocks Basalte")
	fresh.archives.erase("c04_voss")
	fresh.grant_boss("basalte",w["bosses"]["basalte"])
	expect(helper.door_is_unlocked(door("C04","C03"),fresh),"legacy Basalte save retains access through the thermal gallery")
	expect(not helper.door_is_unlocked(door("D02","D05"),state),"final relay remains closed before Echo defeat")
	state.grant_boss("echo",w["bosses"]["echo"])
	expect(helper.door_is_unlocked(door("D02","D05"),state),"final relay opens after Echo defeat")
	for spec:Array in [["A01","steam"],["B01","spores"],["C01","cold"],["D01","pulse"]]:
		var found:=false
		for h:Dictionary in w["rooms"][spec[0]].get("hazards",[]):
			if h["kind"]==spec[1]: found=true
		expect(found,"first route room has distinct mechanical challenge "+spec[0])
	var pulse:Dictionary={}
	for h:Dictionary in w["rooms"]["D01"].get("hazards",[]):
		if h["kind"]=="pulse":pulse=h
	if not pulse.is_empty() and game.has_method("_hazard_active"):
		game._enter_room("D01","",Vector2.ZERO)
		game.world_clock=0.0
		expect(not game._hazard_active(pulse),"powered console stops pulse damage")
		state.terminals.erase("charged_plasma")
		expect(game._hazard_active(pulse),"unpowered core pulse actually active")
		game.world_clock=1.8
		expect(not game._hazard_active(pulse),"core pulse has safe timing interval")
	else:expect(false,"reactive core hazard exists")
	# Exact C01 exits select different routes and return with safe colliders.
	for pair:Array in [["C02","B05"],["B05","C02"]]:
		game._enter_room("C01","",Vector2.ZERO)
		var d:=door("C01",pair[0])
		var other:=door("C01",pair[1])
		var pos:=Vector2(d["x"], d["y"])
		expect(pos.distance_to(Vector2(other["x"],other["y"]))>=208,"C01 distinct reachable exit "+pair[0])
		game.player.reset_for_room(pos)
		game._interaction()
		expect(game.target_interaction.get("item",{}).get("to")==pair[0],"C01 exact interaction selects "+pair[0])
		game._do_interaction("doors",d)
		expect(game.room_id==pair[0],"C01 route actually opens "+pair[0])
		game._enter_room("C01",pair[0],Vector2.ZERO)
		await physics_frame
		await process_frame
		expect(game.player.can_stand(),"C01 reciprocal spawn clear from "+pair[0])
	# The signature clue and its secret now belong to one coherent side route.
	expect(w["rooms"]["D01"]["doors"].size()==3 and door("D01","C05").is_empty() and door("D01","D03").is_empty(),"ARGOS archives have only main entrance, main exit and one side route")
	expect(w["rooms"]["C03"]["doors"].size()==3 and door("C03","C02").is_empty(),"Basalte arena has left thermal entrance, right main exit and optional secret")
	# Start from the actual archive platform; there is no teleport through the
	# optional passage. The second balcony is lower and adjacent, and the
	# door interaction must select only the sanctuary, not the relay below.
	game._enter_room("D04","D01",Vector2.ZERO)
	for e:NereideEnemy in game.enemies:
		e.hp=0
		e.hide()
	game.player.invincible=100
	game.player.reset_for_room(Vector2(1570,523))
	for i in range(10):
		await physics_frame
		await process_frame
	Input.action_press("move_right")
	for i in range(90):
		if game.player.position.x>=1835:break
		await physics_frame
		await process_frame
	Input.action_release("move_right")
	for i in range(15):
		await physics_frame
		await process_frame
	expect(game.player.is_on_floor() and absf(game.player.position.y-640)<3 and absf(game.player.position.x-1840)<50,"signature archive terrace leads physically to the concealed balcony")
	game._interaction()
	expect(game.target_interaction.get("item",{}).get("to")=="D03","balcony selects sanctuary rather than lower relay")
	Input.action_press("interact")
	await physics_frame
	await process_frame
	Input.action_release("interact")
	expect(game.room_id=="D03","real input opens sanctuary from D04")
	game._do_interaction("doors",door("D03","D04"))
	for i in range(8):
		await physics_frame
		await process_frame
	expect(game.room_id=="D04" and game.player.can_stand() and game.player.is_on_floor() and absf(game.player.position.y-640)<3,"sanctuary return safely lands on same gallery balcony")
	var zone_info:String=report.zone_report(w,state,"arrival") if report.has_method("zone_report") else ""
	expect(zone_info.contains("1/1") and zone_info.contains("Aeralith"),"zone-specific dossier counts decoded secret and defeated guardian")
	DirAccess.remove_absolute(ProjectSettings.globalize_path(SAVE))
	await process_frame
	print("ZONE_CHECKS ",checks," FAILURES ",failures)
	quit(1 if failures>0 else 0)
