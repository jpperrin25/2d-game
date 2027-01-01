extends Control
## A multi-pointer pad. Each finger owns its own action; release/cancel/blur
## tears down only that finger, except when leaving gameplay (all released).
signal menu_request(action:String)
const KEYS: Array = [
	["move_left",Vector2(52,625),"G"],["move_right",Vector2(184,625),"D"],
	["aim_up",Vector2(118,557),"HAUT"],["aim_down",Vector2(118,690),"BAS"],
	["interact",Vector2(1010,470),"ACT."],["morph",Vector2(1100,470),"MORPH"],
	["grapple",Vector2(1190,470),"FILIN"],["missile",Vector2(1010,560),"LOURD"],
	["charge",Vector2(1100,560),"CHARGE"],["dash",Vector2(1190,560),"DASH"],
	["fire",Vector2(1060,650),"TIR"],["jump",Vector2(1190,650),"SAUT"],
	["map",Vector2(530,45),"CARTE"],["codex",Vector2(625,45),"ARCH."],["pause",Vector2(720,45),"PAUSE"]]
const MENUS:=["map","codex","pause"]
var fingers:Dictionary={}
var unlocked:Dictionary={}
var f:=ThemeDB.fallback_font
func _ready()->void:
	mouse_filter=Control.MOUSE_FILTER_IGNORE
	hide()
func set_active(active:bool)->void:
	if visible==active: return
	if not active: release_all()
	visible=active
	set_process_input(active)
	queue_redraw()
func button_action(pos:Vector2)->String:
	var best:=""
	var distance:=42.0
	for k:Array in KEYS:
		var d:float=pos.distance_to(k[1])
		if d<distance and _allowed(k[0]):
			best=k[0]
			distance=d
	return best
func _allowed(action:String)->bool:
	return bool(unlocked.get(action,true))
func release_all()->void:
	for action:String in fingers.values():
		if action!="" and not action in MENUS:
			Input.action_release(action)
	fingers.clear()
	queue_redraw()
func _assign(idx:int,action:String)->void:
	var old:String=fingers.get(idx,"")
	if old==action:return
	fingers.erase(idx)
	if old!="" and not old in MENUS and not old in fingers.values():
		Input.action_release(old)
	fingers[idx]=action
	if action!="" and not action in MENUS:
		Input.action_press(action)
	elif action in MENUS:
		menu_request.emit(action)
	queue_redraw()
func _input(event:InputEvent)->void:
	if not visible:return
	if event is InputEventScreenTouch:
		var pos:Vector2=get_global_transform_with_canvas().affine_inverse()*event.position
		if event.pressed and not event.canceled:
			var action:=button_action(pos)
			if action=="": return
			_assign(event.index,action)
		elif fingers.has(event.index):
			_assign(event.index,"")
			fingers.erase(event.index)
		else:return
		get_viewport().set_input_as_handled()
	elif event is InputEventScreenDrag and fingers.has(event.index):
		var pos:Vector2=get_global_transform_with_canvas().affine_inverse()*event.position
		var action:=button_action(pos)
		# Dragging on the d-pad or combat buttons allows a continuous change.
		if action in MENUS: action=""
		_assign(event.index,action)
		get_viewport().set_input_as_handled()
func _notification(what:int)->void:
	if what==NOTIFICATION_APPLICATION_FOCUS_OUT or what==NOTIFICATION_WM_WINDOW_FOCUS_OUT:
		release_all()
func _draw()->void:
	for k:Array in KEYS:
		var action:String=k[0]
		var point:Vector2=k[1]
		var enabled:=_allowed(action)
		var down:=action in fingers.values()
		var tone:=Color("#80E7D7") if enabled else Color("#729098")
		var r:=38.0 if action not in MENUS else 31.0
		draw_circle(point,r+3,Color("#07121DBB"))
		draw_circle(point,r,Color(tone,.34 if down else .13))
		draw_arc(point,r,0,TAU,40,Color(tone,.92 if enabled else .35),2.0,true)
		var title:String=k[2]
		if action=="move_left" or action=="move_right":
			var d:=Vector2.LEFT if action=="move_left" else Vector2.RIGHT
			draw_colored_polygon(PackedVector2Array([point+d*16,point-d*9+d.orthogonal()*11,point-d*9-d.orthogonal()*11]),tone)
		else:
			draw_string(f,point+Vector2(-r,6),title,HORIZONTAL_ALIGNMENT_CENTER,int(r*2),14,tone)
