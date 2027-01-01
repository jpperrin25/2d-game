class_name NereideEnemy
extends Node2D

var id := ""
var kind := "mite"
var display_name := ""
var boss := false
var max_hp := 30
var hp := 30
var tint := Color("#91DE73")
var origin_x := 600.0
var origin_y := 638.0
var clock := 0.0
var phase := "patrol"
var phase_time := 0.0
var direction := 1.0
var attack_count := 0
var flash := 0.0
var target := Vector2.ZERO
var game: Node2D
var sprite: Texture2D

func configure(spec: Dictionary, world_game: Node2D, boss_id: String = "") -> void:
	game = world_game
	id = boss_id
	boss = boss_id != ""
	kind = spec.get("type","mite")
	display_name = spec.get("name",kind)
	max_hp = int(spec.get("hp",30))
	hp = max_hp
	origin_x = float(spec.get("x",700))
	origin_y = float(spec.get("y",638 if kind != "flying" else 460))
	position = Vector2(origin_x,origin_y)
	if boss:
		tint = Color("#"+String(spec.get("color","80EFE7")))
		var path := "res://assets/sprites/"+boss_id+".webp"
		if ResourceLoader.exists(path):
			sprite = load(path) as Texture2D
	elif kind == "trench":
		tint = Color("#58C4B9")
	elif kind == "weaver":
		tint = Color("#B5D78C")
	elif kind == "sentinel":
		tint = Color("#80CFD9")
	elif kind == "warden":
		tint = Color("#9AC7F5")
	elif kind == "heart":
		tint = Color("#E48EBE")
	if not boss:
		var canonical_ids:Dictionary={"mite":"nacre_mite","glasswing":"glasswing_drifter","trench":"trench_siphon","sentinel":"orpheus_sentinel","weaver":"nacre_weaver","warden":"cryo_warden","heart":"resonant_heart"}
		var path:="res://assets/sprites/"+String(canonical_ids.get(kind,kind))+".webp"
		if ResourceLoader.exists(path):
			sprite=load(path) as Texture2D
	z_index = 4

func hit_rect() -> Rect2:
	var r := Vector2(36,38) if boss else Vector2(21,24)
	if kind == "flying" or kind == "glasswing":
		return Rect2(position-r,r*2)
	return Rect2(position-Vector2(r.x,r.y*2),r*2)

func take_hit(damage: int) -> void:
	if hp <= 0:
		return
	var actual := damage
	if boss:
		actual = damage if phase == "recovery" else maxi(3,int(float(damage)*.65))
	hp = maxi(0,hp-actual)
	flash = .1
	game.spawn_effect(hit_rect().get_center(),tint,7)
	if hp == 0:
		game.enemy_defeated(self)

func _start(next: String, secs: float) -> void:
	phase = next
	phase_time = secs

func step(dt: float, p: ExpeditionPlayer) -> void:
	if hp <= 0:
		return
	clock += dt
	flash = maxf(0,flash-dt)
	phase_time -= dt
	var flying := kind in ["flying","glasswing"]
	var distance := absf(position.x-p.position.x)
	var current_phase := 1 if hp*2 > max_hp else 2
	match phase:
		"patrol":
			if flying:
				position.y = origin_y+sin(clock*1.6)*55
			position.x = move_toward(position.x,origin_x+sin(clock*1.1)*(130 if boss else 55),(150.0 if boss else 90.0)*dt)
			if distance < (620 if boss else 330) and phase_time <= 0:
				target = p.position
				direction = 1.0 if target.x > position.x else -1.0
				_start("telegraph",.62 if boss else .46)
				if boss:
					game.play_sfx("boss_warn")
		"telegraph":
			if phase_time <= 0:
				attack_count += 1
				_start("attack",.53 if boss else .30)
				var dy := -8.0 if flying else -35.0
				var muzzle := position+Vector2(0,dy)
				if kind in ["sentinel","warden","cryo","heart","final"]:
					var count := 3 if boss and current_phase == 2 else 1
					if kind == "final":
						count = 5 if current_phase == 2 else 3
						if attack_count%3==0:
							count=7
					var aim := (target+Vector2(0,-24)-muzzle).normalized()
					for i in range(count):
						var angle := (float(i)-float(count-1)/2.0)*.20
						game.fire_enemy(muzzle,aim.rotated(angle),15 if boss else 9,tint,6.0 if boss else 4.0)
				elif kind == "slam":
					for dir: float in [-1.0,1.0]:
						game.fire_enemy(position+Vector2(0,-14),Vector2(dir,-.08),16,tint,9.0)
		"attack":
			if kind in ["mite","pounce","flying","glasswing","weaver","trench"]:
				position.x += direction*(325.0 if boss else 245.0)*dt
				if flying:
					position.y = move_toward(position.y,target.y-35,260*dt)
			elif kind == "slam":
				position.x += direction*160*dt
			position.x = clampf(position.x,100,game.world_size.x-100)
			if hit_rect().intersects(p.hit_rect()):
				p.damage(18 if boss else 10,position.x)
			if phase_time <= 0:
				_start("recovery",.92 if current_phase == 1 else .68)
		"recovery":
			if flying:
				position.y = move_toward(position.y,origin_y,190*dt)
			if phase_time <= 0:
				_start("patrol",.32 if boss else .8)
	# Body contact remains readable; off-attack contact is milder.
	if phase != "telegraph" and hit_rect().intersects(p.hit_rect()):
		p.damage(10 if boss else 6,position.x)
	queue_redraw()

func _draw() -> void:
	var rect := hit_rect()
	rect.position -= position
	var c := Color.WHITE if flash > 0 else tint
	var center := rect.get_center()
	if phase == "telegraph":
		draw_circle(center,rect.size.x*.85,Color(tint,.16))
		draw_arc(center,rect.size.x*.8,0,TAU,32,tint,2.0,true)
		var aim:Vector2=(target-position-Vector2(0,24)-center).normalized()
		var aim_end:=target-position-Vector2(0,24)
		draw_line(center,aim_end,Color(tint,.48),1.6,true)
		if kind in ["cryo","final"]:
			for angle:float in [-.20,.20]:
				draw_line(center,center+aim.rotated(angle)*255,Color(tint,.25),1.4,true)
		elif kind=="slam":
			draw_arc(center+Vector2(0,rect.size.y*.32),rect.size.x,0,TAU,32,tint,2.4,true)
	if sprite != null:
		var side := (188.0 if id=="echo" else 156.0) if boss else 65.0
		var drift:=sin(clock*5.0)*2.0 if kind in ["flying","glasswing"] else sin(clock*3.0)*1.5
		var stretch:=1.04 if phase=="telegraph" else .97 if phase=="recovery" else 1.0
		var sz:=Vector2(side/stretch,side*stretch)
		var sprite_center:=center if kind in ["flying","glasswing"] else Vector2(0,-sz.y*.46)
		draw_texture_rect(sprite,Rect2(sprite_center-sz/2+Vector2(0,drift),sz),false,Color.WHITE if flash>0 else Color(1,1,1))
		if boss and phase=="recovery":
			draw_arc(center,rect.size.x*.43,0,TAU,30,Color(tint,.74),2.0,true)
	else:
		# Each enemy family reads differently, using original geometric silhouette.
		var r := rect.size.x*.48
		if kind in ["flying","glasswing"]:
			var wing := sin(clock*11)*r*.35
			draw_colored_polygon(PackedVector2Array([center,center+Vector2(-r*1.65,-r*.55+wing),center+Vector2(-r*.8,r*.4)]),c.darkened(.4))
			draw_colored_polygon(PackedVector2Array([center,center+Vector2(r*1.65,-r*.55+wing),center+Vector2(r*.8,r*.4)]),c.darkened(.4))
		elif kind in ["pounce","mite","weaver","trench"]:
			for n in range(3):
				var back := float(n-1)*r*.45
				draw_line(center+Vector2(back,0),center+Vector2(back-r, r*.75),c.darkened(.4),4,true)
				draw_line(center+Vector2(back,0),center+Vector2(back+r, r*.75),c.darkened(.4),4,true)
		elif kind in ["slam","cryo","warden"]:
			draw_colored_polygon(PackedVector2Array([center+Vector2(-r,-r),center+Vector2(r*.45,-r*1.2),center+Vector2(r,r*.7),center+Vector2(-r*.9,r*.8)]),c.darkened(.35))
		elif kind in ["final","heart"]:
			for n in range(7):
				var a := TAU*float(n)/7+clock*.18
				draw_line(center,center+Vector2.from_angle(a)*r*1.25,c.darkened(.4),3,true)
		draw_circle(center,r*.7,c.darkened(.63))
		draw_circle(center,r*.43,c)
		draw_circle(center,r*.18,Color("#EAFBF5"))
		draw_arc(center,r*.89,0,TAU,24,c.darkened(.15),2,true)
	if not boss:
		draw_rect(Rect2(center+Vector2(-20,-rect.size.y*.65),Vector2(40,4)),Color("#15252F"))
		draw_rect(Rect2(center+Vector2(-20,-rect.size.y*.65),Vector2(40.0*hp/max_hp,4)),tint)
