extends SceneTree

const DepthScript = preload("res://scripts/scene_depth.gd")
class VisualProbe:
	extends Node2D
	var depth: RefCounted
	var drawn := false
	func _draw() -> void:
		depth.draw_mid(self,Vector2(470,250),1.25)
		depth.draw_foreground(self,Vector2(470,250),1.25)
		drawn=true

func _initialize() -> void:
	call_deferred("_verify")

func _verify() -> void:
	var probe := VisualProbe.new()
	var depth := DepthScript.new()
	probe.depth=depth
	root.add_child(probe)
	var assertions: int=0
	for id: String in ["arrival","organic","cryo","core"]:
		for layer: String in ["_mid","_hanging","_floor"]:
			var tex := depth._get_texture(id+layer)
			assert(tex!=null and tex.get_width()>0)
			assertions+=1
		depth.configure("test-"+id,id,Vector2(2400,1360),1300,Color("#76EEEF"))
		assert(depth._mid.size()>depth._ground.size())
		assertions+=1
		assert(depth._hang.size()>0 and depth._air.size()==20)
		assertions+=1
		var copy: Array[Dictionary]=depth._mid.duplicate(true)
		depth.configure("test-"+id,id,Vector2(2400,1360),1300,Color("#76EEEF"))
		assert(copy==depth._mid)
		assertions+=1
		probe.drawn=false
		probe.queue_redraw()
		await process_frame
		await process_frame
		assert(probe.drawn)
		assertions+=1
	assert(depth._get_texture("rays")!=null and depth._get_texture("mist")!=null)
	assertions+=1
	print("SceneDepth: ", assertions," assertions passed")
	quit()
