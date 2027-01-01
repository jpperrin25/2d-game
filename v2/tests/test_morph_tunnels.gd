extends SceneTree
# Real physics/input test. Scene must construct roofs from world data; no mocked collision.
const TEST_SAVE := "user://orpheus-v22-morph-test.json"
var game: Node2D
var checks := 0
var failures := 0

func _initialize() -> void:
	call_deferred("_run")

func expect(ok: bool, label: String) -> void:
	checks+=1
	if not ok:
		failures+=1
		printerr("FAIL: "+label)
	else:
		print("PASS: "+label)

func frames(count: int) -> void:
	for i in range(count):
		await physics_frame
		await process_frame

func hold(action: String, count: int) -> void:
	Input.action_press(action)
	await frames(count)
	Input.action_release(action)
	await frames(2)

func _run() -> void:
	var scene: PackedScene=load("res://scenes/main.tscn")
	game=scene.instantiate()
	game.save_path=TEST_SAVE
	root.add_child(game)
	await process_frame
	game._new_run()
	for room_id: String in ["A03","B02","B04","C05","D03"]:
		expect(not game.world["rooms"][room_id].get("morph_tunnels",[]).is_empty(),"physical tunnel data in "+room_id)
	game._enter_room("A03","",Vector2(300,638))
	await frames(12)
	game.player.invincible=10
	await hold("move_right",40)
	expect(game.player.position.x<346 and game.player.position.y>=659,"standing form blocked by actual A03 roof")
	# A full-height partition cannot be jumped over or dashed through.
	Input.action_press("move_right")
	await hold("jump",65)
	await hold("dash",20)
	Input.action_release("move_right")
	await frames(12)
	expect(game.player.position.x<346 and game.player.position.y>=659,"standing jump and dash cannot bypass physical roof")

	await hold("morph",1)
	expect(not game.player.morphed,"morph remains locked until boss reward")
	game.run.powers["morph"]=true
	await hold("morph",1)
	expect(game.player.morphed,"unlocked input compacts armour")
	await hold("move_right",24)
	expect(game.player.position.x>400 and game.player.position.x<640,"ball enters physical tunnel")
	await hold("morph",1)
	expect(game.player.morphed,"cannot restore standing collision inside tunnel")
	await hold("move_right",55)
	expect(game.player.position.x>650 and game.player.is_on_floor(),"ball traverses entire tunnel")
	await hold("morph",1)
	expect(not game.player.morphed,"standing form restored after tunnel")
	await hold("move_left",45)
	expect(game.player.position.x>650,"standing form blocked from reverse direction")
	await hold("morph",1)
	await hold("move_left",70)
	expect(game.player.position.x<340 and game.player.is_on_floor(),"return traversal remains possible")
	# Every other authored tunnel must be a true bidirectional collision puzzle.
	game.run.bosses["kerak"]=true
	game.run.terminals["portals"]=true
	for room_id: String in ["B02","B03","B04","C05","D03"]:
		var room: Dictionary=game.world["rooms"][room_id]
		var tunnel: Array=room["morph_tunnels"][0]
		var left:=float(tunnel[0])
		var right:=left+float(tunnel[1])
		var height:=float(room["size"][1])-60.0
		game._enter_room(room_id,"",Vector2(left-45,height-2))
		game.player.invincible=10
		await frames(12)
		await hold("move_right",30)
		expect(game.player.position.x<left-10 and game.player.position.y>=height-1,"standing physics blocked in "+room_id)
		await hold("morph",1)
		await hold("move_right",maxi(8,int(float(tunnel[1])*.06)+3))
		# The attempt to become tall while overlapping the ceiling must fail.
		await hold("morph",1)
		expect(game.player.morphed,"standing collision refused under "+room_id+" roof")
		await hold("move_right",int((float(tunnel[1])+100)/225*60)+15)
		expect(game.player.position.x>right+16 and game.player.is_on_floor(),"physical crossing in "+room_id)
		await hold("morph",1)
		expect(not game.player.morphed,"standing restored after "+room_id)
		# The reverse is tested from a known, safe right-mouth position. This is
		# a placement fixture only: the passage itself uses keyboard physics.
		game.player.reset_for_room(Vector2(right+40,height-2))
		await frames(8)
		await hold("morph",1)
		await hold("move_left",int((float(tunnel[1])+100)/225*60)+15)
		expect(game.player.position.x<left-16 and game.player.is_on_floor(),"reverse physical crossing in "+room_id)
	# Entry and return positions must have standing clearance when the room
	# transition resets the morph form; this prevents a real corridor softlock.
	for pair:Array in [["B02","C01"],["B03","B04"],["A03","A01"],["D03","D01"]]:
		game._enter_room(pair[0],pair[1],Vector2.ZERO)
		await frames(8)
		expect(game.player.can_stand(),"standing transition spawn clear in "+str(pair[0]))

	DirAccess.remove_absolute(ProjectSettings.globalize_path(TEST_SAVE))
	print("ORPHEUS_MORPH_TEST checks=%d failures=%d"%[checks,failures])
	quit(1 if failures>0 else 0)
