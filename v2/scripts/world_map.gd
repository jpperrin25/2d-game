class_name WorldMapView
extends Control
# A room graph built from campaign data. Hidden secret rooms never appear until
# discovered. Connections are only exposed when at least one end was visited.
var campaign: Dictionary = {}
var progress: RunState
var current_id := ""
var highlighted_route:Array=[]

func setup(data: Dictionary, state: RunState, current: String) -> void:
	campaign=data
	progress=state
	current_id=current
	mouse_filter=Control.MOUSE_FILTER_IGNORE
	size_flags_horizontal=Control.SIZE_EXPAND_FILL
	var tallest:=0
	var rows:=0
	var i:=0
	for bid: String in campaign["biomes"]:
		var count:=0
		for rid: String in campaign["rooms"]:
			if campaign["rooms"][rid]["biome"]==bid and room_visible(rid):
				count+=1
		tallest=maxi(tallest,count)
		if i%4==3 or i==campaign["biomes"].size()-1:
			rows+=34+maxi(1,tallest)*38+18
			tallest=0
		i+=1
	custom_minimum_size=Vector2(0,rows+28)
	queue_redraw()

func room_visible(rid: String) -> bool:
	return campaign.get("rooms",{}).has(rid) and (not bool(campaign["rooms"][rid].get("secret",false)) or progress.visited.has(rid))

func _fit_text(f:Font,text:String,width:float,font_size:int) -> String:
	if f.get_string_size(text,HORIZONTAL_ALIGNMENT_LEFT,-1,font_size).x <= width:
		return text
	var shortened:=text
	while shortened.length()>1 and f.get_string_size(shortened+"…",HORIZONTAL_ALIGNMENT_LEFT,-1,font_size).x>width:
		shortened=shortened.left(shortened.length()-1)
	return shortened+"…"

func _draw() -> void:
	if campaign.is_empty() or progress==null:
		return
	var f: Font=ThemeDB.fallback_font
	var positions: Dictionary={}
	var r_width:=maxf(105.0,(size.x-26.0)/4.0-10.0)
	var group_y:=8.0
	var tallest:=0
	var col:=0
	var groups: Array[Dictionary]=[]
	for bid: String in campaign["biomes"]:
		var entries: Array[String]=[]
		for rid: String in campaign["rooms"]:
			if campaign["rooms"][rid]["biome"]==bid and room_visible(rid):
				entries.append(rid)
		var x:=10.0+col*(r_width+10.0)
		var hue:=WorldData.color_hex(campaign["biomes"][bid]["accent"])
		groups.append({"x":x,"y":group_y,"name":campaign["biomes"][bid]["name"],"hue":hue})
		for k in range(entries.size()):
			positions[entries[k]]=Rect2(x,group_y+29.0+k*38.0,r_width,29)
		tallest=maxi(tallest,entries.size())
		col+=1
		if col==4:
			col=0
			group_y+=34.0+maxi(1,tallest)*38.0+18.0
			tallest=0
	# Draw discovered connectivity before the room nodes.
	var done: Dictionary={}
	for rid: String in positions:
		for door: Dictionary in campaign["rooms"][rid].get("doors",[]):
			var other:=String(door.get("to",""))
			if not positions.has(other) or not (progress.visited.has(rid) or progress.visited.has(other) or (highlighted_route.has(rid) and highlighted_route.has(other))):
				continue
			var edge:=rid+"|"+other if rid<other else other+"|"+rid
			if done.has(edge):
				continue
			done[edge]=true
			var locked:=not WorldData.door_is_unlocked(door,progress)
			var c:=Color("#AE8057") if locked else Color("#517D85")
			var ai:=highlighted_route.find(rid)
			var bi:=highlighted_route.find(other)
			if ai>=0 and bi>=0 and absi(ai-bi)==1: c=Color("#F9D58A")
			var a:Vector2=positions[rid].get_center()
			var b:Vector2=positions[other].get_center()
			draw_line(a,b,c,2.0,true)
	for group: Dictionary in groups:
		var name:=String(group["name"])
		draw_string(f,Vector2(group["x"],group["y"]+17),_fit_text(f,name,r_width,13),HORIZONTAL_ALIGNMENT_LEFT,int(r_width),13,group["hue"])
	for rid: String in positions:
		var rect:Rect2=positions[rid]
		var visited:=progress.visited.has(rid)
		var here:=rid==current_id
		var on_route:=highlighted_route.has(rid)
		var title:String=rid+"  "+String(campaign["rooms"][rid]["name"]) if visited or on_route else rid+"  ?"
		draw_rect(rect,Color("#265357") if here else (Color("#203D47") if visited else Color("#162B36")))
		draw_rect(rect,Color("#A9FFF1") if here else (Color("#F9D58A") if on_route else (Color("#6C9FA2") if visited else Color("#395660"))),false,2.0)
		draw_string(f,rect.position+Vector2(8,19),_fit_text(f,title,rect.size.x-20.0,12),HORIZONTAL_ALIGNMENT_LEFT,int(rect.size.x-16.0),12,Color("#E3F8F3") if visited else Color("#8BA5AD"))
		if here:
			draw_circle(rect.position+Vector2(rect.size.x-8,6),3,Color("#92FFE8"))
	draw_string(f,Vector2(10,size.y-9),"ACTUEL : cyan     ROUTE : or     VERROU : ambre     SECRET : révélé à la découverte",HORIZONTAL_ALIGNMENT_LEFT,-1,12,Color("#B0C7CA"))
