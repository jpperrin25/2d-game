class_name SceneDepth
extends RefCounted
## Purely visual parallax layers. No collisions, no random state shared with gameplay.

const VIEW := Vector2(1280.0, 720.0)
const ROOT := "res://assets/depth/"
const BIO_NAMES := ["arrival","organic","cryo","core"]
var _cache: Dictionary = {}
var _biome := "arrival"
var _accent := Color("#63DFD8")
var _room_size := VIEW
var _floor := 660.0
var _mid: Array[Dictionary] = []
var _hang: Array[Dictionary] = []
var _ground: Array[Dictionary] = []
var _air: Array[Vector2] = []
var _rng := RandomNumberGenerator.new()

func _get_texture(name: String) -> Texture2D:
	if not _cache.has(name):
		var path := ROOT+name+".svg"
		_cache[name] = load(path) as Texture2D if ResourceLoader.exists(path) else null
	return _cache[name] as Texture2D

func configure(room_id: String, biome_id: String, world_size: Vector2, floor_y: float, accent: Color) -> void:
	_biome = biome_id if biome_id in BIO_NAMES else "arrival"
	_room_size = world_size
	_floor = floor_y
	_accent = accent
	_rng.seed = absi(hash(room_id+":"+biome_id))
	_mid.clear()
	_hang.clear()
	_ground.clear()
	_air.clear()
	for name: String in ["_mid","_hanging","_floor"]:
		_get_texture(_biome+name)
	_get_texture("mist")
	_get_texture("rays")
	# Place structures in world space with fixed spacing/seed, not random each frame.
	var columns := ceili(world_size.x/360.0)+2
	var rows := maxi(1,ceili(world_size.y/570.0))
	for row in range(rows):
		for col in range(columns):
			var x := float(col)*360.0-150.0+_rng.randf_range(-105.0,80.0)
			var bottom := minf(_floor+30,float(row+1)*570.0+_rng.randf_range(-45.0,110.0))
			var h := _rng.randf_range(350.0,570.0)
			_mid.append({"rect":Rect2(x,bottom-h,h*.615,h),"alpha":_rng.randf_range(.32,.68),"flip":col%2==1})
			if row<rows-1 or col%2==0:
				var hang_w := _rng.randf_range(230.0,370.0)
				var top := maxf(-15.0,float(row)*570.0-25.0)
				_hang.append({"rect":Rect2(x+35,top,hang_w,hang_w*.619),"alpha":_rng.randf_range(.60,.90),"flip":col%2==1})
	for col in range(ceili(world_size.x/260.0)+2):
		var x := col*260.0-90+_rng.randf_range(-50,70)
		var w := _rng.randf_range(210.0,335.0)
		# Only the base of the silhouette emerges above walkable level.
		var h := w*.444
		_ground.append({"rect":Rect2(x,_floor+32-h*.54,w,h),"alpha":_rng.randf_range(.65,.94),"flip":col%2==1})
	for i in range(20):
		_air.append(Vector2(_rng.randf_range(0,VIEW.x),_rng.randf_range(0,VIEW.y)))

func _visible_rect(view_origin:Vector2) -> Rect2:
	return Rect2(view_origin-Vector2(70,70),VIEW+Vector2(140,140))

func _draw_layer(canvas: CanvasItem, items: Array[Dictionary], texture: Texture2D, offset: Vector2, view_origin: Vector2) -> void:
	if texture==null:
		return
	var visible := _visible_rect(view_origin)
	for item: Dictionary in items:
		var rect: Rect2 = item["rect"]
		rect.position+=offset
		if not rect.intersects(visible):
			continue
		var tint := Color(.80,.88,.90,float(item["alpha"]))
		if _biome=="organic":
			tint=Color(.85,.96,.80,float(item["alpha"]))
		elif _biome=="core":
			tint=Color(.94,.81,.90,float(item["alpha"]))
		if item["flip"]:
			rect.position.x+=rect.size.x
			rect.size.x=-rect.size.x
		canvas.draw_texture_rect(texture,rect,false,tint)

func draw_mid(canvas: CanvasItem, view_origin: Vector2, time: float) -> void:
	# Baked soft rays and occlusion, cheap enough for Compatibility renderer.
	_draw_layer(canvas,_mid,_get_texture(_biome+"_mid"),view_origin*.28,view_origin)
	var mist := _get_texture("mist")
	if mist!=null:
		canvas.draw_texture_rect(mist,Rect2(view_origin+Vector2(-180,220+sin(time*.12)*28),Vector2(1030,425)),false,Color(_accent,.28))
		canvas.draw_texture_rect(mist,Rect2(view_origin+Vector2(460,380+cos(time*.15)*40),Vector2(940,320)),false,Color(_accent,.20))
	var rays := _get_texture("rays")
	if rays!=null:
		var strength := .22 if _biome=="organic" or _biome=="cryo" else .11
		canvas.draw_texture_rect(rays,Rect2(view_origin+Vector2(330+sin(time*.09)*36,-50),Vector2(900,760)),false,Color(_accent,strength))
	# Ambient floating grains are deterministic and subtle, not gameplay entities.
	for i in range(_air.size()):
		var point := _air[i]
		var y := fposmod(point.y-time*(5.0+float(i%5)*2.5),VIEW.y)
		var x := fposmod(point.x+sin(time*.11+float(i))*24.0,VIEW.x)
		canvas.draw_circle(view_origin+Vector2(x,y),1.0+float(i%3)*.65,Color(_accent,.16+float(i%3)*.035))

func draw_foreground(canvas: CanvasItem, view_origin: Vector2, _time: float) -> void:
	# Nearest elements move quicker than the camera. Clamp to room edges so
	# portal transitions never expose empty areas. Art never changes hitboxes.
	var fast_x := -view_origin.x*.15
	_draw_layer(canvas,_hang,_get_texture(_biome+"_hanging"),Vector2(fast_x,view_origin.y*.05),view_origin)
	_draw_layer(canvas,_ground,_get_texture(_biome+"_floor"),Vector2(fast_x,0),view_origin)
	# Restrained edge occlusion; central playfield stays readable.
	var shade := Color(0.018,0.026,0.045,.18)
	for i in range(4):
		var a := shade
		a.a=.037*float(4-i)/4.0
		canvas.draw_rect(Rect2(view_origin+Vector2(i*6,0),Vector2(6,VIEW.y)),a)
		canvas.draw_rect(Rect2(view_origin+Vector2(VIEW.x-(i+1)*6,0),Vector2(6,VIEW.y)),a)
