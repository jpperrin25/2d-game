class_name RoomRadar
extends Control
## Compact true room geometry, with undiscovered secret doors omitted.
const DIAL_CENTER := Vector2(83,81)
const MAP_RADIUS := 63.0
var world:Dictionary={}
var room:Dictionary={}
var progress:RunState
var current_id:=""
var player_pos:=Vector2.ZERO
var route_target:=Vector2(INF,INF)
var dimensions:=Vector2.ONE
var hue:=Color("#83E7DA")
var scale_factor:=1.0
var f:=ThemeDB.fallback_font
func _ready() -> void:
	mouse_filter=Control.MOUSE_FILTER_IGNORE
	custom_minimum_size=Vector2(166,180)
func setup(data:Dictionary,state:RunState,id:String) -> void:
	world=data
	progress=state
	current_id=id
	room=world.get("rooms",{}).get(id,{})
	dimensions=WorldData.to_vec(room.get("size",[1280,720]))
	scale_factor=(MAP_RADIUS*2.0)/maxf(1.0,dimensions.length())
	hue=WorldData.color_hex(world.get("biomes",{}).get(room.get("biome",""),{}).get("accent","83E7DA"))
	queue_redraw()
func set_player_position(world_pos:Vector2) -> void:
	player_pos=world_pos.clamp(Vector2.ZERO,dimensions)
	queue_redraw()
func opacity_for(screen_pos:Vector2) -> float:
	# Do not hide the hero when the camera is clamped near the lower-left.
	return .16 if Rect2(position-Vector2(28,85),size+Vector2(56,112)).has_point(screen_pos) else 1.0
func project(p:Vector2) -> Vector2:
	return DIAL_CENTER+(p-dimensions*.5)*scale_factor
func exit_visible(id:String) -> bool:
	var target:Dictionary=world.get("rooms",{}).get(id,{})
	if target.is_empty() or progress==null: return false
	for door:Dictionary in room.get("doors",[]):
		if door.get("to","")==id:
			if bool(door.get("secret",false)) or bool(target.get("secret",false)):
				return progress.visited.has(id) or (door.has("clue") and WorldData.door_clue_known(door,progress))
			return true
	return false
func _rect(r:Rect2,c:Color) -> void:
	var start:=project(r.position.clamp(Vector2.ZERO,dimensions))
	var stop:=project(r.end.clamp(Vector2.ZERO,dimensions))
	draw_rect(Rect2(start,Vector2(maxf(stop.x-start.x,1.3),maxf(stop.y-start.y,1.3))),c)
func _draw() -> void:
	if room.is_empty(): return
	var center:=DIAL_CENTER
	draw_circle(center,77,Color("#07111EE8"))
	draw_circle(center,71,Color("#101D27"))
	draw_arc(center,75,0,TAU,64,Color(hue,.20),2,true)
	draw_arc(center,70,0,TAU,64,Color(hue,.36),1,true)
	for ring in [23.0,45.0,63.0]:
		draw_arc(center,ring,0,TAU,48,Color(hue,.12),1,true)
	for i in range(24):
		var d:=Vector2.from_angle(i*TAU/24.0)
		draw_line(center+d*73,center+d*(68 if i%6==0 else 71),Color(hue,.54 if i%6==0 else .19),1,true)
	var outline:=Rect2(project(Vector2.ZERO),dimensions*scale_factor)
	draw_rect(outline,Color(hue,.10),false,1)
	var floor_y:=float(room.get("floor_y",dimensions.y-60))
	for part:Array in room.get("floor_segments",[[0,dimensions.x]]):
		_rect(Rect2(float(part[0]),floor_y,float(part[1]),dimensions.y-floor_y),Color(hue,.45))
	for raw:Array in room.get("platforms",[]):
		_rect(Rect2(float(raw[0]),float(raw[1]),float(raw[2]),float(raw[3])),Color(hue,.65))
	for roof:Rect2 in WorldData.tunnel_roofs(room):
		_rect(roof,Color(hue,.65))
	for ladder:Array in room.get("ladders",[]):
		var a:=project(Vector2(float(ladder[0]),float(ladder[1])))
		var b:=project(Vector2(float(ladder[0]),float(ladder[2])))
		draw_line(a,b,Color("#B2D2DE90"),1.2,true)
	for anchor:Array in room.get("grapple_anchors",[]):
		draw_arc(project(WorldData.to_vec(anchor)),2.0,0,TAU,10,Color("#E3A25E" if progress.has("grapple") else "#728C91"),.8,true)
	for hazard:Dictionary in room.get("hazards",[]):
		var raw:Array=hazard.get("rect",[])
		if raw.size()==4:_rect(Rect2(float(raw[0]),float(raw[1]),float(raw[2]),float(raw[3])),Color("#F0946640"))
	for door:Dictionary in room.get("doors",[]):
		if not exit_visible(door.get("to","")):continue
		var p:=project(Vector2(float(door["x"]),float(door["y"])-12))
		var c:=Color("#8CECDC") if WorldData.door_is_unlocked(door,progress) else Color("#E3A25E")
		draw_circle(p,2.4,c)
	if room.has("checkpoint"):
		var checkpoint:=project(WorldData.to_vec(room["checkpoint"]))
		draw_arc(checkpoint,4,0,TAU,16,Color("#B7E3FF"),1.3,true)
	if route_target.is_finite():
		var goal:=project(route_target.clamp(Vector2.ZERO,dimensions))
		draw_arc(goal,5,0,TAU,16,Color("#F9D58A"),1.8,true)
		draw_circle(goal,2,Color("#F9D58A"))
	var p:=project(player_pos)
	draw_circle(p,6,Color(hue,.17))
	draw_circle(p,3.8,Color("#EDFFFC"))
	draw_circle(p,1.8,hue)
	draw_string(f,Vector2(45,12),"SCAN LOCAL",HORIZONTAL_ALIGNMENT_LEFT,-1,10,Color(hue,.88))
	draw_string(f,Vector2(0,169),current_id+"  •  TAB : ATLAS",HORIZONTAL_ALIGNMENT_CENTER,166,12,Color("#D0E6E7"))
