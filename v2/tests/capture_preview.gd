extends SceneTree
# Local GPU preview. Captures only Godot viewport pixels, not the desktop.
# Usage: godot --path v2 --script tests/capture_preview.gd --resolution 1280x720
const CAPTURE_SAVE := "user://orpheus-v2-capture.json"
var game: Node2D
var failures:=0
func _initialize() -> void:
	call_deferred("_capture")

func _shot(name: String) -> void:
	await process_frame
	await RenderingServer.frame_post_draw
	var buffer:=game.get_viewport().get_texture().get_image()
	if buffer==null or buffer.is_empty():
		printerr("No rendered viewport: "+name)
		failures+=1
		return
	var path:="res://screenshots/"+name+".png"
	var result:=buffer.save_png(path)
	if result!=OK:
		failures+=1
		printerr("Cannot save "+path)
	else:
		print("VIEWPORT_CAPTURE "+path+" "+str(buffer.get_size()))

# Set only the prior progression flags needed for each capture. These are isolated
# scripted test views (not a recording of an uninterrupted human playthrough).
func _grant_prerequisites(boss_ids: Array[String], terminal_ids: Array[String]) -> void:
	for boss_id:String in boss_ids:
		game.run.grant_boss(boss_id,game.world["bosses"][boss_id])
	for terminal_id:String in terminal_ids:
		var terminal:Dictionary=game.world["terminals"][terminal_id]
		game.run.keys[terminal["key"]]=true
		game.run.activate_terminal(terminal_id,terminal)

func _capture() -> void:
	# Output directory ignored by Git; no personal file reads.
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path("res://screenshots"))
	var scene:PackedScene=load("res://scenes/main.tscn")
	game=scene.instantiate()
	game.save_path=CAPTURE_SAVE
	game.audio_muted=true
	root.add_child(game)
	await _shot("00-menu")
	game._new_run()
	for room_id:String in ["A01","B01","C01","D01","D02"]:
		if room_id=="B01":
			_grant_prerequisites(["aeralith"],["elevators"])
		elif room_id=="C01":
			_grant_prerequisites(["kerak"],["portals","missiles"])
		elif room_id=="D01":
			_grant_prerequisites(["iskra","basalte"],[])
		elif room_id=="D02":
			_grant_prerequisites([],["charged_plasma"])
		game._enter_room(room_id,"",Vector2.ZERO)
		# Place the explorer away from the dial to show the actual new art.
		game.player.reset_for_room(Vector2(1300 if room_id=="D01" else 350,game.floor_y-2))
		game.player.invincible=0.0
		game._update_camera(0.0,true)
		game.toast_time=0.0
		# allow floor settling and camera update
		for i in range(10):
			await physics_frame
		await _shot(room_id)
	game._enter_room("B01","",Vector2(550,818))
	game._update_hud()
	game._show_map()
	await _shot("map")
	game._set_play()
	game._enter_room("A04","",Vector2(2150,698))
	game.player.reset_for_room(Vector2(2150,698))
	game._update_camera(0.0,true)
	for i in range(10): await physics_frame
	await _shot("A04-wide")
	game._enter_room("B05","",Vector2(900,600))
	game.player.reset_for_room(Vector2(900,600))
	game._update_camera(0.0,true)
	for i in range(10): await physics_frame
	await _shot("B05-tall")

	# Same camera for the incremental visual-technique comparison.
	game._enter_room("B01","",Vector2.ZERO)
	game.player.reset_for_room(Vector2(550,game.floor_y-2))
	game._update_camera(0.0,true)
	game.set_physics_process(false)
	game.player.invincible=0.0
	game.scene_details=false
	game.queue_redraw()
	await _shot("B01-essential")
	game.scene_details=true
	game.queue_redraw()
	await _shot("B01-enriched")
	game.set_physics_process(true)
	game._show_pause()
	game._update_hud()
	await _shot("pause")
	game._show_controls()
	await _shot("controls")
	game._return_from_controls()
	game._show_journal()
	await _shot("journal")
	game._set_play()
	game._enter_room("A03","",Vector2(330,game.floor_y-2))
	game.player.reset_for_room(Vector2(335,game.floor_y-2))
	game.player.morphed=true
	game.player._set_shape(true)
	game.player.position.x=420
	game._update_camera(0.0,true)
	for i in range(10):await physics_frame
	await _shot("morph-tunnel")
	# Prepared shot from the actual input/action and articulated sprite.
	game._enter_room("A01","",Vector2(394,game.floor_y-2))
	game.player.reset_for_room(Vector2(394,game.floor_y-2))
	game.player.face=1.0
	game.player.invincible=0.0
	for i in range(10): await physics_frame
	game.player.fire_timer=0.0
	Input.action_press("fire")
	await physics_frame
	await process_frame
	await physics_frame
	Input.action_release("fire")
	game.set_physics_process(false)
	game._update_camera(0.0,true)
	game.prompt_label.text=""
	await _shot("cannon-fire")
	game.set_physics_process(true)
	# Prepared threat view: the ordinary enemy's actual warning before attack.
	game._enter_room("A01","",Vector2.ZERO)
	for e in game.enemies:
		if e.kind=="sentinel":
			game.player.reset_for_room(e.position-Vector2(175,0))
			game.player.invincible=0
			e._ordinary_begin(game.player)
			break
	game.set_physics_process(false)
	game._update_camera(0.0,true)
	game.prompt_label.text=""
	await _shot("enemy-warning")
	game.set_physics_process(true)
	game._enter_room("B01","",Vector2(550,818))
	game.touch_mode=1
	game._update_hud()
	await _shot("touch")
	game.touch_mode=2
	game._update_hud()
	game._set_play()
	# Prepared phase 3 state, actual boss telegraph drawn by the game.
	game.run.bosses.erase("iskra")
	game._enter_room("C02","",Vector2(385,game.floor_y-2))
	game.player.reset_for_room(Vector2(385,game.floor_y-2))
	for e in game.enemies:
		if e.id=="iskra":
			e.hp=maxi(1,e.max_hp/4)
			e.pattern_cursor=2
			e._begin_boss_pattern(game.player)
	game._update_camera(0.0,true)
	game._update_hud()
	await _shot("boss-phase")
	game.player.health=0
	game._show_death()
	game._update_hud()
	await _shot("game-over")
	DirAccess.remove_absolute(ProjectSettings.globalize_path(CAPTURE_SAVE))
	quit(1 if failures>0 else 0)
