extends SceneTree
# Automated engine integration. Uses an isolated test save, never the player save.
const TEST_SAVE := "user://orpheus-v2-test-campaign.json"
var failures:=0
var checks:=0
var game: Node2D

func _initialize() -> void:
	call_deferred("_run")

func expect(ok: bool, label: String) -> void:
	checks+=1
	if not ok:
		failures+=1
		printerr("FAIL: "+label)
	else:
		print("PASS: "+label)

func wait_frames(n: int) -> void:
	for i in range(n):
		await physics_frame
		await process_frame

func door(to: String) -> Dictionary:
	for d: Dictionary in game.room["doors"]:
		if d["to"]==to:
			return d
	return {}

func take_door(to: String) -> void:
	var d:=door(to)
	expect(not d.is_empty(),"exit registered "+to)
	if d.is_empty():
		return
	game._do_interaction("doors",d)

func kill_boss(id: String) -> void:
	var e:NereideEnemy=null
	for candidate:NereideEnemy in game.enemies:
		if candidate.id==id:
			e=candidate
			break
	expect(e!=null and e.hp>0,"boss spawned "+id)
	if e==null:
		return
	# Real projectile damage, not direct flag tampering.
	var p:Vector2=e.hit_rect().get_center()
	game.fire_player(p+Vector2(-12,0),Vector2.RIGHT,e.hp*3,Color.WHITE,4,0)
	# Starting position is 12 px inside the boss hitbox; process actual collision.
	game._step_projectiles(0.0)
	expect(e.hp==0 and game.run.bosses.has(id),"boss hitbox/defeat reward "+id)

func collect_terminal(key_id: String,term_id: String) -> void:
	var entry: Dictionary={}
	for k: Dictionary in game.room.get("keys",[]):
		if k["id"]==key_id:
			entry=k
			break
	expect(not entry.is_empty(),"key registered "+key_id)
	if entry.is_empty():
		return
	game._do_interaction("keys",entry)
	game._do_interaction("terminals",{"id":term_id})
	expect(game.run.keys.has(key_id) and game.run.has(term_id),"key and terminal grant separate "+term_id)

func _run() -> void:
	var packed:PackedScene=load("res://scenes/main.tscn")
	game=packed.instantiate()
	game.save_path=TEST_SAVE
	root.add_child(game)
	await process_frame
	expect(game.mode=="menu","scene initialized / main menu")
	expect(game.audio_muted,"headless sound muted")
	expect(game.audio_ambient==null or game.audio_ambient.stream==null or game.audio_ambient.stream is AudioStream,"optional audio stream accepted")
	game._new_run()
	await wait_frames(18)
	expect(game.room_id=="A01" and game.mode=="play","new campaign")
	expect(game.player.is_on_floor(),"player settles on actual collision floor")
	expect(game.player.run_sprites.size()==6 and game.player.jump_sprite!=null and game.player.land_sprite!=null,"all eight new player movement poses loaded")
	game._show_map()
	var graph: WorldMapView=null
	for child: Node in game.overlay_box.get_children():
		if child is WorldMapView: graph=child
	expect(graph!=null and graph.room_visible("A01"),"visual graph reveals current room")
	if graph!=null:
		expect(not graph.room_visible("A03"),"visual graph hides undiscovered secret")
	game._set_play()

	var start_x:float=game.player.position.x
	Input.action_press("move_right")
	await wait_frames(25)
	Input.action_release("move_right")
	expect(game.player.position.x>start_x+35,"input-driven movement")
	var floor_pos:float=game.player.position.y
	Input.action_press("jump")
	await wait_frames(10)
	Input.action_release("jump")
	expect(game.player.position.y<floor_pos-20,"input-driven jump and gravity")
	await wait_frames(35)
	# Optional first route has real gaps. A standard running jump must clear them.
	take_door("A04")
	game.player.reset_for_room(Vector2(400,698))
	await wait_frames(18)
	expect(game.player.is_on_floor(),"gap route initial ledge")
	Input.action_press("run")
	Input.action_press("move_right")
	Input.action_press("jump")
	await wait_frames(43)
	Input.action_release("jump")
	Input.action_release("move_right")
	Input.action_release("run")
	await wait_frames(15)
	print("PIT_POS ",game.player.position," floor=",game.player.is_on_floor()," health=",game.player.health," velocity=",game.player.velocity)
	expect(game.player.position.x>585 and game.player.position.y<=721 and game.player.is_on_floor(),"single running jump clears actual open floor gap")
	take_door("A01")
	var locked:Dictionary=door("A03")
	game._do_interaction("doors",locked)
	expect(game.room_id=="A01","morph secret blocked before power")
	take_door("A02")
	expect(game.room_id=="A02","arrival transition")
	game._do_interaction("terminals",{"id":"elevators"})
	expect(not game.run.has("elevators"),"terminal refuses missing key")
	take_door("B01")
	expect(game.room_id=="A02","ascenseur remains blocked")
	kill_boss("aeralith")
	expect(game.run.has("double_jump"),"double jump skill granted")
	collect_terminal("securityKeyA","elevators")
	take_door("B01")
	expect(game.room_id=="B01" and game.world_size==Vector2(1760,900),"wide biome loaded")
	game._do_interaction("checkpoint",{})
	collect_terminal("portalKeyB","portals")
	take_door("B02")
	kill_boss("kerak")
	expect(game.run.has("morph"),"morph skill granted")
	collect_terminal("missileKeyC","missiles")
	take_door("B01")
	take_door("A02")
	take_door("A01")
	# Real platforming test: from the ground beside the raised platform,
	# use an ordinary jump, second jump, then horizontal air control to land.
	game.player.reset_for_room(Vector2(175,638))
	await wait_frames(18)
	Input.action_press("jump")
	await wait_frames(22)
	Input.action_release("jump")
	await wait_frames(2)
	Input.action_press("jump")
	await wait_frames(17)
	Input.action_release("jump")
	Input.action_press("move_right")
	await wait_frames(20)
	Input.action_release("move_right")
	await wait_frames(28)
	print("PLATFORM_POS ",game.player.position," floor=",game.player.is_on_floor()," health=",game.player.health," velocity=",game.player.velocity)
	expect(game.player.position.y<=521 and game.player.position.x>=210 and game.player.position.x<=390 and game.player.is_on_floor(),"double-jump reaches raised platform by real collision")
	# Reset to entrance for the progression-state tests (physical route proven above).
	game.player.reset_for_room(Vector2(120,638))
	game.player.morphed=false
	take_door("A03")
	expect(game.room_id=="A01","secret requires actual morph mode")
	game.player.morphed=true
	take_door("A03")
	expect(game.room_id=="A03","backtrack opens secret room")
	var up:Dictionary=game.room["upgrades"][0]
	game._do_interaction("upgrades",up)
	game._do_interaction("upgrades",up)
	expect(game.run.max_health==125,"upgrade cannot be duplicated")
	game._do_interaction("archives",game.room["archives"][0])
	expect(game.mode=="archive" and game.run.archives.has("a03_voss"),"archive collected")
	game._set_play()
	take_door("A01")
	take_door("A02")
	take_door("B01")
	take_door("B02")
	take_door("C01")
	expect(game.room_id=="C01" and game.world_size.y==960,"vertical room")
	game._do_interaction("checkpoint",{})
	take_door("C02")
	kill_boss("iskra")
	expect(game.run.has("ice_armor"),"ice armor granted")
	take_door("C03")
	kill_boss("basalte")
	expect(game.run.has("wall_break"),"wall-break module granted")
	take_door("D01")
	game._do_interaction("checkpoint",{})
	collect_terminal("plasmaChargeKeyD","charged_plasma")
	var missiles_before:int=game.player.missile_charge
	Input.action_press("missile")
	await wait_frames(2)
	Input.action_release("missile")
	expect(game.player.missile_charge==missiles_before-1,"missile input consumes one unlocked charge")
	Input.action_press("charge")
	await wait_frames(45)
	var energy_before:float=game.player.energy
	Input.action_release("charge")
	await wait_frames(2)
	expect(game.player.energy<energy_before-10,"charged plasma input consumes energy")
	take_door("D03")
	expect(game.room_id=="D03","second secret via missile and double jump flags")
	game._do_interaction("archives",game.room["archives"][0])
	game._set_play()
	take_door("D01")
	take_door("D02")
	kill_boss("echo")
	expect(game.run.won and game.mode=="ending","unique campaign conclusion")
	# Real isolated save round trip.
	var loaded:=RunState.new()
	expect(loaded.load_from_disk(game.world,TEST_SAVE),"saved state reloads")
	expect(loaded.won and loaded.max_health==125 and loaded.bosses.size()==5 and loaded.terminals.size()==4 and loaded.archives.has("d03_secret"),"progress persisted")
	game._set_play()
	game.player.invincible=0
	game.player.damage(999,game.player.position.x-1)
	expect(game.mode=="dead","death screen")
	game._continue_run()
	expect(game.mode=="play" and game.room_id=="D01" and game.player.health==125 and game.run.won,"checkpoint respawn")

	# Every authored room instantiates with actual geometry; no hidden loader exception.
	for authored:String in game.world["rooms"]:
		game._enter_room(authored,"",Vector2.ZERO)
		expect(game.room_id==authored and game.solids.size()>0,"authored room loads "+authored)
	game._enter_room("B03","",Vector2.ZERO)
	expect(game.movement_multiplier(Rect2(250,635,28,40))<1.0,"water zone slows player")
	game._enter_room("C04","",Vector2.ZERO)
	game.player.position=Vector2(350,755)
	game.player.invincible=0
	var hp_before:int=game.player.health
	game._hazard_step()
	expect(game.player.health==hp_before,"cryogenic protection defeats cold hazard")
	game.run.powers.erase("ice_armor")
	game._hazard_step()
	expect(game.player.health<hp_before,"unprotected player takes real cold damage")
	game.run.powers["ice_armor"]=true

	# Additional fifth biome data is accepted without changing the engine.
	var extended:Dictionary=game.world.duplicate(true)
	extended["biomes"]["test_biome"]={"name":"Test sector","accent":"AABBC3","dark":"152B38","terrain":"344A55"}
	extended["rooms"]["T01"]={"name":"Test expansion","biome":"test_biome","size":[2100,1000],"spawn":[100,918],"platforms":[[750,830,180,22]],"doors":[{"to":"A01","x":80,"y":918,"label":"Back"}]}
	extended["rooms"]["A01"]["doors"].append({"to":"T01","x":100,"y":638,"label":"New zone"})
	expect(WorldData.validate(extended).is_empty(),"new biome/room registration")
	var wrong:Dictionary=extended.duplicate(true)
	wrong["rooms"]["T01"]["doors"][0]["to"]="NOT_A_ROOM"
	expect(not WorldData.validate(wrong).is_empty(),"unknown exit rejected")
	game.world=extended
	game._enter_room("T01","",Vector2.ZERO)
	game.player.position=Vector2(2050,918)
	game._update_camera(0.0,true)
	expect(game.room_id=="T01" and game.camera.position.x==1460 and game.camera.position.y<=640,"new zone with bounded camera")
	expect(game.world["rooms"]["A04"]["size"][0]==3840 and game.world["rooms"]["B05"]["size"][1]==1800,"wide 3-screen traversal and tall vertical shaft declared")
	game._show_map()
	var ext_graph:WorldMapView=null
	for child: Node in game.overlay_box.get_children():
		if child is WorldMapView: ext_graph=child
	expect(ext_graph!=null and ext_graph.room_visible("T01") and ext_graph.room_visible("A03"),"visual graph includes added biome and discovered secret")

	DirAccess.remove_absolute(ProjectSettings.globalize_path(TEST_SAVE))
	print("ORPHEUS_ENGINE_TEST checks=%d failures=%d"%[checks,failures])
	quit(1 if failures>0 else 0)
