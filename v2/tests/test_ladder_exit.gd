extends SceneTree
# Regression: physical ladder exit must not depend on Space. Isolated campaign.
const TEST_SAVE := "user://orpheus-v22-ladder-test.json"
var game: Node2D
var checks:=0
var failures:=0

func _initialize() -> void:
	call_deferred("_run")

func expect(ok: bool,label:String) -> void:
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

func climb_and_exit(room_id:String, x:float, y:float, top:float, direction:String, keep_up:bool=false) -> void:
	game._enter_room(room_id,"",Vector2(x,y-2))
	game.player.invincible=10
	await frames(10)
	Input.action_press("aim_up")
	await frames(60)
	expect(absf(game.player.position.y-top)<3,"reached actual ladder top in "+room_id)
	if not keep_up:
		Input.action_release("aim_up")
	Input.action_press(direction)
	await frames(24)
	Input.action_release(direction)
	Input.action_release("aim_up")
	await frames(14)
	print("LADDER_EXIT ",room_id," ",direction," ",game.player.position," floor=",game.player.is_on_floor())
	expect(absf(game.player.position.y-top)<3 and game.player.is_on_floor() and absf(game.player.position.x-x)>25,"walked onto real platform without jump in "+room_id+" "+direction)

func _run() -> void:
	var scene:PackedScene=load("res://scenes/main.tscn")
	game=scene.instantiate()
	game.save_path=TEST_SAVE
	root.add_child(game)
	await process_frame
	game._new_run()
	await climb_and_exit("A01",190,660,520,"move_right")
	await climb_and_exit("B01",215,840,705,"move_right",true)
	await climb_and_exit("C01",225,900,760,"move_right")
	await climb_and_exit("D01",215,780,640,"move_right")
	# A ladder fixture on the right-hand side of the same original physical platform.
	game.world["rooms"]["A01"]["ladders"].append([400,520,660])
	await climb_and_exit("A01",400,660,520,"move_left")
	# Walking off the unsupported side must restore gravity, not levitate.
	game._enter_room("A01","",Vector2(190,658))
	await frames(10)
	Input.action_press("aim_up")
	await frames(55)
	Input.action_release("aim_up")
	Input.action_press("move_left")
	await frames(35)
	Input.action_release("move_left")
	await frames(25)
	expect(game.player.position.y>620 and game.player.is_on_floor(),"unsupported side falls normally instead of floating")
	# Mid-ladder stepping sideways is not a mantle and re-enables gravity.
	game._enter_room("A01","",Vector2(190,658))
	await frames(10)
	Input.action_press("aim_up")
	await frames(20)
	Input.action_release("aim_up")
	var mid_height:float=game.player.position.y
	Input.action_press("move_left")
	await frames(32)
	Input.action_release("move_left")
	print("MID_LADDER ",mid_height," -> ",game.player.position," mantle=",game.player.mantle_active," ladder=",game.player.climb_ladder," vel=",game.player.velocity)
	expect(not game.player.mantle_active and game.player.position.y>mid_height+5,"no airborne mantle from mid-ladder")
	# Collision fixture: block the headroom over the top ledge. A mantle must
	# refuse the obstructed route, rather than sliding the player through it.
	game._enter_room("A01","",Vector2(190,658))
	game._add_platform(Rect2(210,460,35,60))
	await frames(10)
	Input.action_press("aim_up")
	await frames(55)
	Input.action_release("aim_up")
	Input.action_press("move_right")
	await frames(8)
	Input.action_release("move_right")
	expect(not game.player.mantle_active and game.player.position.x<210,"blocked ledge refuses wall-crossing mantle")

	DirAccess.remove_absolute(ProjectSettings.globalize_path(TEST_SAVE))
	print("ORPHEUS_LADDER_TEST checks=%d failures=%d"%[checks,failures])
	quit(1 if failures>0 else 0)
