extends SceneTree
var failures:=0
var checks:=0
func _initialize() -> void:
	call_deferred("_run")
func expect(ok:bool, title:String) -> void:
	checks+=1
	if not ok:
		failures+=1
		printerr("FAIL: "+title)
	else: print("PASS: "+title)
func _run() -> void:
	var radar_script=load("res://scripts/radar.gd")
	var story=load("res://scripts/environmental_story.gd")
	var decor_script=load("res://scripts/screen_decor.gd")
	if radar_script==null or story==null or decor_script==null:
		printerr("FAIL: missing exploration UI scripts")
		quit(1)
		return
	var world:Dictionary=WorldData.load_world()
	var state=RunState.new()
	var radar=radar_script.new()
	root.add_child(radar)
	state.visited["A01"]=true
	radar.setup(world,state,"A01")
	expect(not radar.exit_visible("A03"),"radar hides undiscovered secret")
	state.visited["A03"]=true
	expect(radar.exit_visible("A03"),"radar reveals discovered secret")
	for id in ["A04","B05"]:
		radar.setup(world,state,id)
		var room_size:Vector2=WorldData.to_vec(world["rooms"][id]["size"])
		for corner in [Vector2.ZERO,room_size,Vector2(room_size.x,0),Vector2(0,room_size.y)]:
			expect(radar.project(corner).distance_to(radar.DIAL_CENTER)<=radar.MAP_RADIUS+.01,"room "+id+" corner within circle")
		radar.set_player_position(room_size*.5)
		expect(radar.project(radar.player_pos).is_equal_approx(radar.DIAL_CENTER),"position projected to center "+id)
	for id in world["rooms"]:
		expect(not story.hint(id).is_empty() and not story.mark(id).is_empty(),"environmental story "+id)
	expect(story.hint("FUTURE").is_empty(),"unknown room supported")
	var decor=decor_script.new()
	root.add_child(decor)
	for mode in ["menu","pause","dead"]:
		decor.configure(mode,Color.AQUA)
		expect(decor.theme_mode==mode and decor.visible,"UI theme "+mode)
	decor.configure("archive",Color.AQUA)
	expect(not decor.visible,"reading overlay remains unadorned")
	await process_frame
	print("EXPLORATION_UI_CHECKS ",checks," FAILURES ",failures)
	quit(1 if failures>0 else 0)
