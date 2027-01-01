extends SceneTree
## Physical traversal checks of the new required pre-boss route (combat isolated).
const SAVE := "user://orpheus-v23-traversal-test.json"
var game:Node2D
var checks:=0
var failures:=0
func _initialize() -> void: call_deferred("_run")
func expect(ok:bool,title:String) -> bool:
	checks+=1
	if not ok:
		failures+=1
		printerr("FAIL: "+title+" @ "+str(game.player.position))
	else:print("PASS: "+title)
	return ok
func frames(n:int) -> void:
	for i in range(n):
		await physics_frame
		await process_frame
func move_to(x:float,running:=false) -> void:
	var action:="move_right" if x>game.player.position.x else "move_left"
	var direction:=1.0 if action=="move_right" else -1.0
	if running:Input.action_press("run")
	Input.action_press(action)
	for i in range(480):
		if (x-game.player.position.x)*direction<6 or game.mode!="play":break
		await frames(1)
	Input.action_release(action)
	Input.action_release("run")
	await frames(8)
func interact() -> void:
	Input.action_press("interact")
	await frames(1)
	Input.action_release("interact")
	await frames(3)
func isolate_combat() -> void:
	for enemy:NereideEnemy in game.enemies:
		enemy.hp=0
		enemy.hide()
	game.player.invincible=100.0
func climb(x:float,top:float) -> void:
	await move_to(x)
	Input.action_press("aim_up")
	for i in range(180):
		if game.player.position.y<=top+2.0:break
		await frames(1)
	Input.action_release("aim_up")
	await frames(2)
	Input.action_press("move_right")
	await frames(22)
	Input.action_release("move_right")
	await frames(10)
func finish() -> void:
	for a:String in ["run","move_right","move_left","jump","aim_up","interact"]:Input.action_release(a)
	DirAccess.remove_absolute(ProjectSettings.globalize_path(SAVE))
	print("ZONE_ROUTE_CHECKS ",checks," FAILURES ",failures)
	quit(1 if failures>0 else 0)
func _run() -> void:
	game=load("res://scenes/main.tscn").instantiate()
	game.save_path=SAVE
	root.add_child(game)
	await process_frame
	game._new_run()
	await frames(14)
	await move_to(80)
	await interact()
	if not expect(game.room_id=="A04","fresh spawn enters mandatory exterior traversal from A01"):finish();return
	isolate_combat()
	await frames(15)
	var gaps:Array=game.room["floor_segments"]
	for i in range(gaps.size()-1):
		var end:float=float(gaps[i][0]+gaps[i][1])
		var next_start:float=float(gaps[i+1][0])
		await move_to(end-25)
		Input.action_press("run")
		Input.action_press("move_right")
		Input.action_press("jump")
		for j in range(80):
			if game.player.position.x>=next_start+60 or game.mode!="play":break
			await frames(1)
		Input.action_release("jump")
		Input.action_release("move_right")
		Input.action_release("run")
		await frames(30)
		if not expect(game.room_id=="A04" and game.mode=="play" and game.player.position.x>next_start+10 and game.player.is_on_floor(),"mandatory exterior gap %d crossed with ordinary jump"%(i+1)):finish();return
	await move_to(3745)
	await interact()
	if not expect(game.room_id=="A05","all five gaps traversed to the antenna"):finish();return
	isolate_combat()
	await frames(12)
	await climb(420,625)
	if not expect(game.player.is_on_floor() and game.player.position.y<626 and game.player.position.x>440,"antenna code platform is reachable with no double jump"):finish();return
	await move_to(515)
	await interact()
	if not expect(game.run.archives.has("a05_warning") and game.mode=="archive","real input decodes the antenna archive"):finish();return
	game._set_play()
	await climb(675,520)
	if not expect(game.player.is_on_floor() and game.player.position.y<521 and game.player.position.x>700,"upper antenna platform reachable after clue"):finish();return
	await climb(805,400)
	if not expect(game.player.is_on_floor() and game.player.position.y<401 and game.player.position.x>830,"confinement balcony reachable before boss"):finish();return
	await move_to(970)
	await interact()
	if not expect(game.room_id=="A02","actual antenna exit opens first boss room"):finish();return
	# Defeat/terminal preconditions are fixtures; physical route starts at a real
	# portal landing and never teleports while climbing to collect the B key.
	game.run.grant_boss("aeralith",game.world["bosses"]["aeralith"])
	game.run.terminals["elevators"]=true
	game._enter_room("B01","A02",Vector2.ZERO)
	isolate_combat()
	await frames(12)
	await climb(1340,520)
	if not expect(game.player.is_on_floor() and game.player.position.y<521 and game.player.position.x>1360,"Nacre canopy key platform physically reachable"):finish();return
	await move_to(1450)
	await interact()
	if not expect(game.run.keys.has("portalKeyB"),"actual input collects canopy portal key"):finish();return
	await move_to(1050)
	await frames(45)
	await interact()
	if not expect(game.run.has("portals"),"portal console powers guardian gate"):finish();return
	# Defeat Iskra fixture; prove geometry of the newly required gallery rather
	# than testing its gate by teleporting directly to the proof location.
	game.run.grant_boss("kerak",game.world["bosses"]["kerak"])
	game.run.terminals["missiles"]=true
	game.run.grant_boss("iskra",game.world["bosses"]["iskra"])
	game._enter_room("C01","C02",Vector2.ZERO)
	isolate_combat()
	await frames(14)
	await climb(225,760)
	await move_to(425)
	await interact()
	if not expect(game.room_id=="C04","actual ladder approach opens thermal gallery after Iskra"):finish();return
	isolate_combat()
	await frames(14)
	await move_to(370)
	Input.action_press("run")
	Input.action_press("move_right")
	Input.action_press("jump")
	for j in range(90):
		if game.player.position.x>=665 or game.mode!="play":break
		await frames(1)
	Input.action_release("jump")
	Input.action_release("move_right")
	Input.action_release("run")
	await frames(25)
	if not expect(game.player.position.x>610 and game.player.is_on_floor(),"thermal gallery first chasm crossed after Iskra"):finish();return
	# Last ladder is suspended above the second pit, but its foot is within
	# the 34px grip range of the left lip. Climb onto the archive balcony.
	await move_to(1130)
	Input.action_press("aim_up")
	for j in range(180):
		if game.player.position.y<=522:break
		await frames(1)
	Input.action_release("aim_up")
	await frames(2)
	Input.action_press("move_right")
	await frames(24)
	Input.action_release("move_right")
	await frames(10)
	if not expect(game.player.is_on_floor() and game.player.position.y<521 and game.player.position.x>1190,"thermal proof balcony reached via actual suspended ladder"):finish();return
	await move_to(1285)
	await interact()
	if not expect(game.run.archives.has("c04_voss") and game.mode=="archive","real input decrypts Voss’s thermal order"):finish();return
	game._set_play()
	await move_to(1910)
	await frames(30)
	await interact()
	expect(game.room_id=="C03","physical route leads to Basalte only after thermal proof")
	finish()
