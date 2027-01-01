extends SceneTree
var checks:=0
var failures:=0
func _initialize() -> void: call_deferred("_run")
func expect(ok:bool,title:String)->void:
	checks+=1
	if not ok:
		failures+=1
		printerr("FAIL: "+title)
	else:print("PASS: "+title)
func finger(index:int,point:Vector2,pressed:bool,canceled:bool=false)->void:
	var e:=InputEventScreenTouch.new()
	e.index=index
	e.position=root.get_final_transform()*point
	e.pressed=pressed
	e.canceled=canceled
	Input.parse_input_event(e)
	Input.flush_buffered_events()
	await process_frame
func _run()->void:
	var game=load("res://scenes/main.tscn").instantiate()
	game.save_path="user://orpheus-v22-touch-test.json"
	root.add_child(game)
	await process_frame
	expect("touch_controls" in game,"touch input interface exists")
	if not "touch_controls" in game:
		quit(1)
		return
	game.touch_mode=1
	game._new_run()
	await process_frame
	var pad=game.touch_controls
	expect(pad.visible,"manual tactile activation")
	for i in range(10): await physics_frame
	var initial:Vector2=game.player.position
	await finger(0,Vector2(184,625),true)
	await finger(1,Vector2(1190,650),true)
	expect(Input.is_action_pressed("move_right") and Input.is_action_pressed("jump"),"two fingers move and jump simultaneously")
	for i in range(12): await physics_frame
	expect(game.player.position.x>initial.x+10 and game.player.position.y<initial.y-10,"tactile inputs move and jump in actual physics")
	await finger(0,Vector2(184,625),false)
	expect(not Input.is_action_pressed("move_right") and Input.is_action_pressed("jump"),"releasing one finger preserves other")
	await finger(1,Vector2(1190,650),false,true)
	expect(not Input.is_action_pressed("jump"),"cancel releases held action")
	await finger(2,Vector2(184,625),true)
	game._show_pause()
	game._update_hud()
	expect(not pad.visible and not Input.is_action_pressed("move_right"),"pause hides pad and releases input")
	game._set_play()
	await finger(3,Vector2(530,45),true)
	expect(game.mode=="map","touch map opens the actual atlas")
	await finger(3,Vector2(530,45),false)
	game._set_play()
	game.touch_mode=2
	game._update_hud()
	expect(not pad.visible,"keyboard mode hides pad")
	DirAccess.remove_absolute(ProjectSettings.globalize_path(game.save_path))
	await process_frame
	print("TOUCH_CHECKS ",checks," FAILURES ",failures)
	quit(1 if failures else 0)
