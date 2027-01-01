extends SceneTree
# Simulate actual logical and physical keycodes from different layouts,
# not Input.action_press(), which bypasses input mapping.
var checks := 0
var failures := 0
var game: Node2D
func _initialize() -> void: call_deferred("_run")
func expect(ok: bool, label: String) -> void:
	checks += 1
	if ok: print("PASS: "+label)
	else:
		failures += 1
		printerr("FAIL: "+label)
func key(logical: Key, physical: Key, down: bool) -> void:
	var event := InputEventKey.new()
	event.keycode=logical
	event.physical_keycode=physical
	event.pressed=down
	Input.parse_input_event(event)
	Input.flush_buffered_events()
	await process_frame
	await physics_frame
	await process_frame
func _run() -> void:
	game=load("res://scenes/main.tscn").instantiate()
	game.save_path="user://orpheus-v23-keyboard-test.json"
	root.add_child(game)
	await process_frame
	game._new_run()
	game.run.grant_boss("kerak", game.world["bosses"]["kerak"])
	game._enter_room("B02","",Vector2(1070,638))
	game.player.invincible=10
	for i in range(10): await physics_frame
	var azerty_m := InputEventKey.new()
	azerty_m.keycode=KEY_M
	azerty_m.physical_keycode=KEY_SEMICOLON
	expect(InputMap.event_is_action(azerty_m,"morph"),"French AZERTY logical M matches morph action")
	await key(KEY_M,KEY_SEMICOLON,true)
	expect(game.player.morphed,"French AZERTY M compacts armour inside B02")
	await key(KEY_M,KEY_SEMICOLON,false)
	await key(KEY_M,KEY_M,true)
	expect(not game.player.morphed,"QWERTY M restores original form")
	await key(KEY_M,KEY_M,false)
	var comma := InputEventKey.new()
	comma.keycode=KEY_COMMA
	comma.physical_keycode=KEY_M
	expect(not InputMap.event_is_action(comma,"morph"),"French comma is not mistaken for M")
	await key(KEY_Q,KEY_A,true)
	expect(Input.is_action_pressed("move_left"),"AZERTY Q moves left")
	await key(KEY_Q,KEY_A,false)
	await key(KEY_D,KEY_D,true)
	expect(Input.is_action_pressed("move_right"),"D moves right")
	await key(KEY_D,KEY_D,false)
	await key(KEY_Z,KEY_W,true)
	expect(Input.is_action_pressed("aim_up"),"AZERTY Z aims up")
	await key(KEY_Z,KEY_W,false)
	print("KEYBOARD_CHECKS ",checks," FAILURES ",failures)
	quit(1 if failures else 0)
