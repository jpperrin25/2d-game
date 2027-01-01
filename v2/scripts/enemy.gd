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

# Each encounter has an authored progression. No random choice can repeat an
# unavoidable combination; target positions are snapshotted at warning start.
const BOSS_CYCLES: Dictionary = {
	"aeralith":[["dive","wind_fan"],["wind_fan","dive","crosswind"],["crosswind","dive","wind_fan"]],
	"kerak":[["pounce","web_fan"],["web_fan","pounce","lunge"],["lunge","web_fan","pounce"]],
	"iskra":[["frost_fan","ice_columns"],["ice_columns","frost_fan","frost_lane"],["frost_lane","ice_columns","frost_fan"]],
	"basalte":[["shockwave","fault_line"],["fault_line","shockwave","crush_run"],["crush_run","fault_line","shockwave"]],
	"echo":[["echo_fan","echo_columns"],["echo_columns","echo_fan","resonance_lane"],["resonance_lane","echo_fan","echo_columns"]]
}
const PATTERN_NAMES: Dictionary = {
	"dive":"Piqué verrouillé","wind_fan":"Vent divergent","crosswind":"Double rafale",
	"pounce":"Bond prédateur","web_fan":"Venin dispersé","lunge":"Ruée du Nacre",
	"frost_fan":"Aiguilles de gel","ice_columns":"Colonnes cryogènes","frost_lane":"Vague polaire",
	"shockwave":"Ondes de choc","fault_line":"Rupture du sol","crush_run":"Charge tectonique",
	"echo_fan":"Salve résonante","echo_columns":"Piliers du Réseau","resonance_lane":"Faisceau résonant"
}
const MOTION_PATTERNS: Array[String] = ["dive","pounce","lunge","crush_run"]
const ZONE_PATTERNS: Array[String] = ["ice_columns","frost_lane","fault_line","echo_columns","resonance_lane"]
var pattern := ""
var pattern_cursor := 0
var warning_total := 1.0
var warning_zones: Array[Rect2] = []
var attack_from := Vector2.ZERO
var attack_to := Vector2.ZERO
var attack_elapsed := 0.0
var attack_duration := 1.0
var attack_hit := false
var second_volley := false

# Seven distinct regular opponents, each with a finite range and an announced
# attack. Melee enemies cannot attack through solid obstacles or off ledges.
const ORDINARY_PATTERNS: Dictionary = {
	"mite": ["needle_rush", 245.0, .56, .48, .72, 76.0],
	"glasswing": ["swoop", 300.0, .62, .62, .84, 85.0],
	"trench": ["split_spit", 290.0, .66, .40, .80, 46.0],
	"sentinel": ["pulse_burst", 310.0, .64, .48, .82, 45.0],
	"weaver": ["web_leap", 265.0, .70, .62, .92, 63.0],
	"warden": ["frost_fan_small", 330.0, .76, .42, .94, 38.0],
	"heart": ["resonance_pulse", 215.0, .82, .50, 1.10, 0.0]
}
var ordinary_lane := Vector2.ZERO
var ordinary_support_y := 0.0
var ordinary_patrol_target := 0.0
var ordinary_home := Vector2.ZERO

func _ordinary_flying() -> bool:
	return kind in ["flying", "glasswing"]

func _ordinary_parameters() -> Array:
	return ORDINARY_PATTERNS.get(kind, ORDINARY_PATTERNS["mite"])

func _ordinary_rect_at(feet: Vector2) -> Rect2:
	var rect := hit_rect()
	rect.position += feet-position
	return rect

func _ordinary_free(feet: Vector2) -> bool:
	var rect := _ordinary_rect_at(feet)
	if rect.position.x < 1.0 or rect.end.x > game.world_size.x-1.0 or rect.position.y < 1.0 or rect.end.y > game.world_size.y:
		return false
	for obstacle: Rect2 in game.solids:
		if rect.intersects(obstacle):
			return false
	return true

func _ordinary_line_open(a: Vector2,b: Vector2) -> bool:
	# Check the actual rectangles, including tunnel roofs, so off-screen floors
	# and partitions suppress ranged aggro instead of wasting unseen attacks.
	for wall: Rect2 in game.solids:
		if wall.has_point(a) or wall.has_point(b):
			return false
		var points: Array[Vector2] = [wall.position, Vector2(wall.end.x,wall.position.y),wall.end,Vector2(wall.position.x,wall.end.y)]
		for i in range(4):
			if Geometry2D.segment_intersects_segment(a,b,points[i],points[(i+1)%4]) != null:
				return false
	return true

func _ordinary_initialize() -> void:
	ordinary_lane = Vector2(maxf(24.0,origin_x-140.0),minf(game.world_size.x-24.0,origin_x+140.0))
	if _ordinary_flying():
		# Some authored flying poses overlap a shelf; move only enough to clear
		# the visible physical obstacle, not into another part of the map.
		for i in range(24):
			if _ordinary_free(position):
				break
			position.y -= 4.0
		position.y=maxf(26.0,position.y)
	else:
		var support:=Rect2()
		var best:=INF
		for surface:Rect2 in game.solids:
			if origin_x < surface.position.x+22.0 or origin_x > surface.end.x-22.0:
				continue
			var gap:=surface.position.y-origin_y
			if gap < -8.0 or gap > 100.0 or absf(gap)>=best:
				continue
			best=absf(gap)
			support=surface
		if best<INF:
			position.y=support.position.y-1.0
			ordinary_lane.x=maxf(ordinary_lane.x,support.position.x+23.0)
			ordinary_lane.y=minf(ordinary_lane.y,support.end.x-23.0)
		# A roof or raised obstruction may cross the support surface; keep
		# every movement in the connected portion of the lane at this height.
		for obstacle:Rect2 in game.solids:
			if obstacle.position.y>=position.y or obstacle.end.y<=position.y-48.0:
				continue
			if obstacle.position.x>=position.x:
				ordinary_lane.y=minf(ordinary_lane.y,obstacle.position.x-23.0)
			elif obstacle.end.x<=position.x:
				ordinary_lane.x=maxf(ordinary_lane.x,obstacle.end.x+23.0)
		if ordinary_lane.y<ordinary_lane.x:
			ordinary_lane=Vector2(position.x,position.x)
		position.x=clampf(position.x,ordinary_lane.x,ordinary_lane.y)
	ordinary_home=position
	ordinary_support_y=position.y
	ordinary_patrol_target=ordinary_lane.y
	phase_time=.22

func _ordinary_move(desired: Vector2) -> void:
	# Use small fixed-step proposed displacements with the same hit rectangle
	# used by projectiles. Never cross an actual solid, even in a dive/leap.
	if not _ordinary_flying():
		desired.x=clampf(desired.x,ordinary_lane.x,ordinary_lane.y)
	if _ordinary_free(desired):
		position=desired
		return
	var vertical:=Vector2(position.x,desired.y)
	if _ordinary_free(vertical):
		position=vertical
	var horizontal:=Vector2(desired.x,position.y)
	if _ordinary_free(horizontal):
		position=horizontal

func _ordinary_acquires(p: ExpeditionPlayer) -> bool:
	var center:=hit_rect().get_center()
	var p_center:=p.hit_rect().get_center()
	var range_limit:float=_ordinary_parameters()[1]
	if center.distance_to(p_center)>range_limit:
		return false
	if kind in ["mite","weaver"] and absf(p.position.y-ordinary_support_y)>100.0:
		return false
	# The Morph Ball corridor is physically large enough for a low shot,
	# but should not act as an unseen attack window for a ground creature.
	for roof:Rect2 in WorldData.tunnel_roofs(game.room):
		if (center.x<roof.position.x and p_center.x>=roof.position.x) or (center.x>roof.end.x and p_center.x<=roof.end.x):
			return false
	return _ordinary_line_open(center,p_center)

func _ordinary_begin(p: ExpeditionPlayer) -> void:
	var spec:=_ordinary_parameters()
	pattern=String(spec[0])
	target=p.position
	direction=1.0 if target.x>=position.x else -1.0
	attack_from=position
	attack_to=position
	attack_elapsed=0.0
	attack_duration=float(spec[3])
	warning_total=float(spec[2])
	attack_hit=false
	second_volley=false
	warning_zones.clear()
	match pattern:
		"needle_rush", "web_leap":
			var extent:=210.0 if pattern=="needle_rush" else 180.0
			var x:=clampf(target.x+direction*28.0,position.x-extent,position.x+extent)
			attack_to=Vector2(clampf(x,ordinary_lane.x,ordinary_lane.y),ordinary_support_y)
		"swoop":
			var toward:=target-Vector2(0,24)-position
			attack_to=position+toward.limit_length(245.0)
			attack_to.x=clampf(attack_to.x,24.0,game.world_size.x-24.0)
			attack_to.y=clampf(attack_to.y,28.0,game.floor_y-26.0)
		"resonance_pulse":
			var center:=hit_rect().get_center()
			warning_zones.append(Rect2(center-Vector2(105,62),Vector2(210,124)))
	_start("telegraph",warning_total)

func _ordinary_shoot(angle: float,damage: int,radius: float) -> void:
	var muzzle:=hit_rect().get_center()+Vector2(direction*12,-3)
	var aim:=(target-Vector2(0,24)-muzzle).normalized()
	if aim.length_squared()<.001:
		aim=Vector2(direction,0)
	game.fire_enemy(muzzle,aim.rotated(angle),damage,tint,radius)

func _ordinary_attack() -> void:
	attack_count+=1
	_start("attack",attack_duration)
	match pattern:
		"pulse_burst":
			_ordinary_shoot(0.0,7,4.0)
		"split_spit":
			for angle:float in [-.15,.15]:
				_ordinary_shoot(angle,7,5.0)
		"frost_fan_small":
			for angle:float in [-.26,0.0,.26]:
				_ordinary_shoot(angle,8,4.5)

func _ordinary_step(dt: float,p: ExpeditionPlayer) -> void:
	var spec:=_ordinary_parameters()
	match phase:
		"patrol":
			if _ordinary_flying():
				var desired:=ordinary_home+Vector2(sin(clock*1.25)*50,sin(clock*2.0)*27)
				var next:=position.move_toward(desired,float(spec[5])*dt)
				direction=1.0 if next.x>=position.x else -1.0
				_ordinary_move(next)
			else:
				var next_x:=move_toward(position.x,ordinary_patrol_target,float(spec[5])*dt)
				direction=1.0 if next_x>=position.x else -1.0
				_ordinary_move(Vector2(next_x,ordinary_support_y))
				if absf(position.x-ordinary_patrol_target)<1.0:
					ordinary_patrol_target=ordinary_lane.x if ordinary_patrol_target==ordinary_lane.y else ordinary_lane.y
			if phase_time<=0 and _ordinary_acquires(p):
				_ordinary_begin(p)
		"telegraph":
			if phase_time<=0:
				_ordinary_attack()
		"attack":
			attack_elapsed+=dt
			var progress:=clampf(attack_elapsed/attack_duration,0,1)
			if pattern in ["needle_rush","web_leap","swoop"]:
				var desired:=attack_from.lerp(attack_to,progress)
				if pattern=="web_leap":
					desired.y-=sin(progress*PI)*74.0
				elif pattern=="swoop":
					desired.y-=sin(progress*PI)*18.0
				# Limit motion even when a collision prevented the previous step.
				_ordinary_move(position.move_toward(desired,560*dt))
				if not attack_hit and hit_rect().intersects(p.hit_rect()):
					p.damage(12 if pattern=="web_leap" else 10,position.x)
					attack_hit=true
			elif pattern=="pulse_burst" and not second_volley and progress>=.46:
				_ordinary_shoot(0.0,7,4.0)
				second_volley=true
			elif pattern=="resonance_pulse" and not attack_hit:
				for zone:Rect2 in warning_zones:
					if zone.intersects(p.hit_rect()):
						p.damage(12,position.x)
						attack_hit=true
						break
			if phase_time<=0:
				warning_zones.clear()
				_start("recovery",float(spec[4]))
		"recovery":
			if _ordinary_flying():
				_ordinary_move(position.move_toward(ordinary_home,150*dt))
			else:
				_ordinary_move(Vector2(position.x,move_toward(position.y,ordinary_support_y,200*dt)))
			if phase_time<=0:
				_start("patrol",.24)
	queue_redraw()

func _draw_ordinary_signals(rect:Rect2) -> void:
	var center:=rect.get_center()
	if phase=="recovery":
		draw_arc(center,rect.size.x*.62,0,TAU,32,Color("#98E6C7"),1.6,true)
		return
	if phase not in ["telegraph","attack"]:
		return
	var warning:=phase=="telegraph"
	var signal_color:=Color("#FFD28B") if warning else tint
	var pulse:=.65+.35*sin(clock*20.0)
	if warning:
		draw_circle(center,rect.size.x*.82,Color(signal_color,.10+.08*pulse))
		var ratio:=clampf(phase_time/maxf(.01,warning_total),0,1)
		draw_arc(center,rect.size.x*.76,-PI/2,-PI/2+TAU*(1-ratio),32,signal_color,2,true)
	if pattern=="resonance_pulse":
		for zone:Rect2 in warning_zones:
			var local:=Rect2(zone.position-position,zone.size)
			draw_rect(local,Color(signal_color,.07+.08*pulse if warning else .27))
			draw_rect(local,Color(signal_color,.70 if warning else .92),false,2.0)
			if not warning:
				draw_arc(center,18+attack_elapsed*160.0,0,TAU,32,Color(signal_color,.55),2.5,true)
	elif warning and pattern in ["needle_rush","web_leap","swoop"]:
		var points:=PackedVector2Array()
		for i in range(13):
			var t:=float(i)/12
			var point:=attack_from.lerp(attack_to,t)-position+center
			if pattern=="web_leap":
				point.y-=sin(t*PI)*74.0
			elif pattern=="swoop":
				point.y-=sin(t*PI)*18.0
			points.append(point)
		draw_polyline(points,Color(signal_color,.20),rect.size.x*.62,true)
		draw_polyline(points,Color(signal_color,.85),2,true)
	elif warning:
		var muzzle:=center+Vector2(direction*12,-3)
		var aim:=(target-Vector2(0,24)-position-muzzle).normalized()
		if aim.length_squared()<.001:
			aim=Vector2(direction,0)
		var angles:Array=[0.0] if pattern=="pulse_burst" else [-.15,.15] if pattern=="split_spit" else [-.26,0.0,.26]
		for angle:float in angles:
			draw_line(muzzle,muzzle+aim.rotated(angle)*float(_ordinary_parameters()[1]),Color(signal_color,.46),1.8,true)

func boss_tier() -> int:
	if hp*3 > max_hp*2:
		return 1
	return 2 if hp*3>max_hp else 3

func boss_status() -> String:
	var name:String=PATTERN_NAMES.get(pattern,"Observation")
	var state_name: String = {"patrol":"Observation","telegraph":"Attention : "+name,"attack":name,"recovery":"Vulnérable","transition":"Mutation"}.get(phase,phase)
	return "PHASE %d/3  •  %s" % [boss_tier(),state_name]

func _boss_flying() -> bool:
	return id=="aeralith"

func _boss_x(x: float) -> float:
	var minimum:=90.0
	var maximum:float=game.world_size.x-90.0
	# Bosses must never pass behind a full-height tunnel partition:
	# Kérak grants the very morph ability needed to traverse it.
	for roof:Rect2 in WorldData.tunnel_roofs(game.room):
		if origin_x<roof.position.x: maximum=minf(maximum,roof.position.x-70.0)
		elif origin_x>roof.end.x:minimum=maxf(minimum,roof.end.x+70.0)
	return clampf(x,minimum,maximum)

func _begin_boss_pattern(p: ExpeditionPlayer) -> void:
	var tiers:Array=BOSS_CYCLES.get(id,[["echo_fan"],["echo_columns"],["resonance_lane"]])
	var attacks:Array=tiers[boss_tier()-1]
	pattern=String(attacks[pattern_cursor%attacks.size()])
	pattern_cursor+=1
	# Warning and attack path share this exact snapshot, never retarget during attack.
	target=Vector2(_boss_x(p.position.x),clampf(p.position.y,75.0,game.floor_y))
	direction=1.0 if target.x>=position.x else -1.0
	warning_zones.clear()
	attack_from=position
	attack_to=position
	attack_hit=false
	second_volley=false
	attack_elapsed=0
	match pattern:
		"dive":
			attack_duration=.72
			attack_to=Vector2(_boss_x(target.x+direction*95),clampf(target.y-42,95.0,game.floor_y-34))
		"pounce":
			attack_duration=.78
			attack_to=Vector2(_boss_x(target.x+direction*90),origin_y)
		"lunge":
			attack_duration=.67
			attack_to=Vector2(_boss_x(target.x+direction*135),origin_y)
		"crush_run":
			attack_duration=.88
			attack_to=Vector2(_boss_x(target.x+direction*165),origin_y)
		"ice_columns","echo_columns":
			attack_duration=.52
			var width:=92.0 if pattern=="ice_columns" else 110.0
			# Max 3 thin strips, separated by >100px of safe floor.
			var offsets: Array=[0.0,direction*240.0] if boss_tier()<3 else [0.0,-240.0,240.0]
			for offset:float in offsets:
				var center_x:=clampf(target.x+offset,width*.5+25,game.world_size.x-width*.5-25)
				var zone:=Rect2(center_x-width*.5,0,width,game.floor_y)
				var distinct:=true
				for z:Rect2 in warning_zones:
					if absf(z.get_center().x-center_x)<width+65:
						distinct=false
				if distinct:
					warning_zones.append(zone)
		"frost_lane","resonance_lane":
			attack_duration=.48
			var height:=58.0 if pattern=="frost_lane" else 76.0
			var y:=clampf(target.y-26.0-height*.5,65.0,game.floor_y-height)
			# The player can leave this announced horizontal lane by jumping
			# or dropping; it is never every possible height.
			warning_zones.append(Rect2(15,y,game.world_size.x-30,height))
		"fault_line":
			attack_duration=.52
			var width:=230.0
			warning_zones.append(Rect2(clampf(target.x-width*.5,20,game.world_size.x-width-20),game.floor_y-75,width,75))
		"crosswind":
			attack_duration=.88
			attack_to=Vector2(_boss_x(position.x-direction*125),clampf(origin_y-25,100,game.floor_y-75))
		"shockwave":
			attack_duration=.50
		_:
			attack_duration=.58
	# Each damaging pattern has a readable >= 0.72s tell, even at final tier.
	warning_total=.98-float(boss_tier()-1)*.10
	if pattern in ["crush_run","resonance_lane","frost_lane"]:
		warning_total+=.14
	_start("telegraph",warning_total)
	game.play_sfx("boss_warn")

func _boss_fan(count:int,spread:float,damage:int,angle_shift:=0.0) -> void:
	var muzzle:=position if _boss_flying() else position+Vector2(0,-38)
	var aim:Vector2=(target-Vector2(0,24)-muzzle).normalized()
	if aim.length_squared()<.001:
		aim=Vector2(direction,0)
	for i in range(count):
		var angle:float=(float(i)-float(count-1)*.5)*spread+angle_shift
		game.fire_enemy(muzzle,aim.rotated(angle),damage,tint,6.0)

func _activate_boss_attack() -> void:
	attack_count+=1
	attack_elapsed=0
	attack_hit=false
	second_volley=false
	_start("attack",attack_duration)
	var tier:=boss_tier()
	match pattern:
		"wind_fan":
			_boss_fan(3 if tier<=2 else 5,.24,12)
		"crosswind":
			_boss_fan(3,.25,11)
		"web_fan":
			_boss_fan(3,.27,12)
		"frost_fan":
			_boss_fan(3 if tier==1 else 5,.20,12)
		"echo_fan":
			_boss_fan(5 if tier<=2 else 7,.21,13)
		"shockwave":
			# Low horizontal waves: a standard jump is sufficient at this point.
			for dir:float in [-1.0,1.0]:
				game.fire_enemy(Vector2(position.x,game.floor_y-21),Vector2(dir,0),15,tint,10.0)
		"fault_line","ice_columns","echo_columns","frost_lane","resonance_lane":
			for zone:Rect2 in warning_zones:
				var fx:=Vector2(zone.get_center().x,minf(zone.get_center().y,game.floor_y-15))
				game.spawn_effect(fx,tint,9)
		_:
			game.spawn_effect(position-Vector2(0,26),tint,12)

func _step_boss(dt:float,p:ExpeditionPlayer) -> void:
	match phase:
		"patrol":
			if _boss_flying():
				position.y=move_toward(position.y,origin_y+sin(clock*1.6)*35,160*dt)
			position.x=move_toward(position.x,_boss_x(origin_x+sin(clock*.8)*95),100*dt)
			# Arenas have no permanent safe idle corner; after the short rest,
			# start an attack anywhere, always preceded by its tell.
			if phase_time<=0:
				_begin_boss_pattern(p)
		"transition":
			if _boss_flying():
				position.y=move_toward(position.y,origin_y,190*dt)
			else:
				position.y=move_toward(position.y,origin_y,240*dt)
			if phase_time<=0:
				_start("patrol",.12)
		"telegraph":
			if phase_time<=0:
				_activate_boss_attack()
		"attack":
			attack_elapsed+=dt
			var t:=clampf(attack_elapsed/maxf(.05,attack_duration),0,1)
			if pattern in MOTION_PATTERNS:
				# Ground pounces use a true arc; sweeps and dives use locked endpoints.
				position=attack_from.lerp(attack_to,t)
				if pattern=="pounce":
					position.y-=sin(t*PI)*112
				elif pattern=="dive":
					position.y-=sin(t*PI)*28
				if not attack_hit and hit_rect().intersects(p.hit_rect()):
					p.damage(17 if pattern in ["dive","crush_run"] else 14,position.x)
					attack_hit=true
			elif pattern=="crosswind":
				position=attack_from.lerp(attack_to,t)
				if not second_volley and t>=.5:
					second_volley=true
					_boss_fan(3,.25,11,.12)
			elif pattern in ZONE_PATTERNS and not attack_hit:
				for zone:Rect2 in warning_zones:
					if zone.intersects(p.hit_rect()):
						p.damage(16 if id=="echo" else 14,zone.get_center().x)
						attack_hit=true
						break
			if phase_time<=0:
				warning_zones.clear()
				_start("recovery",1.14-float(boss_tier()-1)*.12)
		"recovery":
			if _boss_flying():
				position.y=move_toward(position.y,origin_y+32,135*dt)
			else:
				position.y=move_toward(position.y,origin_y,220*dt)
			if phase_time<=0:
				_start("patrol",.35-float(boss_tier()-1)*.06)
	queue_redraw()

func _draw_boss_signals(rect:Rect2) -> void:
	var center:=rect.get_center()
	var tier:=boss_tier()
	var phase_color:=tint.lerp(Color("#FFBD7F"),float(tier-1)*.20)
	# Segments communicate phase progression without relying only on HUD text.
	for i in range(tier):
		draw_arc(center,rect.size.x*.72+float(i)*7,clock*.35+float(i)*.45,clock*.35+float(i)*.45+PI*.76,32,Color(phase_color,.50),2,true)
	if phase=="transition":
		var progress:=clampf(1-phase_time/.85,0,1)
		draw_arc(center,rect.size.x*(.9+progress*.65),0,TAU,48,Color(phase_color,1-progress),3,true)
		return
	if phase=="recovery":
		draw_arc(center,rect.size.x*.56,0,TAU,40,Color("#C4FFC3"),2.5,true)
		return
	if phase not in ["telegraph","attack"]:
		return
	var warning:=phase=="telegraph"
	var pulse:=.65+.35*sin(clock*19)
	var signal_color:=Color("#FFCF82") if warning else phase_color
	if warning:
		var ratio:=clampf(phase_time/maxf(.01,warning_total),0,1)
		draw_arc(center,rect.size.x*.93,-PI/2,-PI/2+TAU*(1-ratio),40,signal_color,3,true)
		draw_circle(center,rect.size.x*.68,Color(signal_color,.07+.08*pulse))
	for zone:Rect2 in warning_zones:
		var local:=Rect2(zone.position-position,zone.size)
		draw_rect(local,Color(signal_color,.07+.08*pulse if warning else .23))
		draw_rect(local,Color(signal_color,.58 if warning else .9),false,2.0 if warning else 3.0)
		if warning:
			draw_line(Vector2(local.get_center().x,local.position.y),Vector2(local.get_center().x,local.end.y),Color(signal_color,.35),1.5,true)
		else:
			draw_line(Vector2(local.position.x+5,local.get_center().y),Vector2(local.end.x-5,local.get_center().y),Color(signal_color,.55),2.5,true)
	if warning and pattern in MOTION_PATTERNS:
		var start:=attack_from-position
		var ending:=attack_to-position
		var points:=PackedVector2Array()
		for i in range(17):
			var t:=float(i)/16
			var point:=start.lerp(ending,t)+center
			if pattern=="pounce":
				point.y-=sin(t*PI)*112
			elif pattern=="dive":
				point.y-=sin(t*PI)*28
			points.append(point)
		draw_polyline(points,Color(signal_color,.22),rect.size.x*.66,true)
		draw_polyline(points,Color(signal_color,.85),2.5,true)
		draw_circle(ending+center,25,Color(signal_color,.12))
		draw_arc(ending+center,25,0,TAU,28,Color(signal_color,.8),2,true)
	elif warning and pattern=="shockwave":
		var ground:float=game.floor_y-position.y-21
		draw_line(Vector2(-position.x,ground),Vector2(game.world_size.x-position.x,ground),Color(signal_color,.20),22,true)
		draw_line(Vector2(-position.x,ground),Vector2(game.world_size.x-position.x,ground),Color(signal_color,.8),2,true)
	elif warning and pattern not in ZONE_PATTERNS:
		var aim:Vector2=(target-position-Vector2(0,24)-center).normalized()
		var count:=5 if pattern=="echo_fan" else 3
		if tier==3 and pattern=="echo_fan":
			count=7
		elif (tier>=2 and pattern=="frost_fan") or (tier==3 and pattern=="wind_fan"):
			count=5
		var spread:=.21 if pattern=="echo_fan" else .20 if pattern=="frost_fan" else .27 if pattern=="web_fan" else .24 if pattern=="wind_fan" else .25
		for i in range(count):
			var angle:float=(float(i)-float(count-1)*.5)*spread
			draw_line(center,center+aim.rotated(angle)*430,Color(signal_color,.48),1.8,true)
			if pattern=="crosswind":
				var second:=attack_from.lerp(attack_to,.5)-position
				var second_aim:=(target-position-Vector2(0,24)-second).normalized()
				draw_line(second,second+second_aim.rotated(angle+.12)*430,Color(signal_color,.27),1.4,true)


func configure(spec: Dictionary, world_game: Node2D, boss_id: String = "") -> void:
	game = world_game
	id = boss_id
	boss = boss_id != ""
	kind = spec.get("type","mite")
	display_name = spec.get("name",kind)
	max_hp = int(spec.get("hp",30))
	# Ordinary enemies retain authored HP; bosses need time to show their phases.
	if boss:
		max_hp=ceili(float(max_hp)*1.8)
	hp = max_hp
	origin_x = float(spec.get("x",700))
	origin_y = float(spec.get("y",638 if kind != "flying" else 460))
	if boss and kind != "flying":
		origin_y=game.floor_y-2.0
	position = Vector2(origin_x,origin_y)
	if boss:
		phase_time=.65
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
	if not boss:
		_ordinary_initialize()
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
	var tier_before:=boss_tier()
	if boss:
		actual = damage if phase == "recovery" else maxi(3,int(float(damage)*.55))
	hp = maxi(0,hp-actual)
	flash = .1
	game.spawn_effect(hit_rect().get_center(),tint,7)
	if hp == 0:
		warning_zones.clear()
		hide() # Keep the reference valid until the room is left; particles show defeat.
		game.enemy_defeated(self)
	elif boss and boss_tier()!=tier_before:
		pattern_cursor=0
		warning_zones.clear()
		attack_hit=true
		_start("transition",.85)
		game.spawn_effect(hit_rect().get_center(),tint,24)

func _start(next: String, secs: float) -> void:
	phase = next
	phase_time = secs

func step(dt: float, p: ExpeditionPlayer) -> void:
	if hp <= 0:
		return
	clock += dt
	flash = maxf(0,flash-dt)
	phase_time -= dt
	if boss:
		_step_boss(dt,p)
		return
	_ordinary_step(dt,p)

func _draw() -> void:
	var rect := hit_rect()
	rect.position -= position
	var c := Color.WHITE if flash > 0 else tint
	var center := rect.get_center()
	if boss:
		_draw_boss_signals(rect)
	else:
		_draw_ordinary_signals(rect)
	if sprite != null:
		var side := (188.0 if id=="echo" else 156.0) if boss else 65.0
		var drift:=sin(clock*5.0)*2.0 if kind in ["flying","glasswing"] else sin(clock*3.0)*1.5
		var stretch:=1.04 if phase=="telegraph" else .97 if phase=="recovery" else 1.0
		if not boss:
			if phase=="telegraph" and pattern in ["needle_rush","web_leap"]:
				stretch=.78
			elif phase=="attack" and pattern in ["needle_rush","swoop"]:
				stretch=.84
			elif phase=="recovery":
				stretch=.91
			elif phase=="patrol" and ordinary_patrol_target!=position.x:
				stretch=1.0+sin(clock*13.0)*.05
			if flash>0:
				stretch*=.88
		var sz:=Vector2(side/stretch,side*stretch)
		var sprite_center:=center if kind in ["flying","glasswing"] else Vector2(0,-sz.y*.46)
		if not boss and direction<0:
			draw_set_transform(Vector2.ZERO,0,Vector2(-1,1))
		draw_texture_rect(sprite,Rect2(sprite_center-sz/2+Vector2(0,drift),sz),false,Color.WHITE if flash>0 else Color(1,1,1))
		if not boss and direction<0:
			draw_set_transform(Vector2.ZERO)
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
		if flash>0.0:
			var hit_color:=Color("#FAFFF0")
			hit_color.a=clampf(flash/.10,0,1)
			draw_arc(center,rect.size.x*.62+(.10-flash)*70,0,TAU,32,hit_color,2.5,true)
		draw_rect(Rect2(center+Vector2(-20,-rect.size.y*.65),Vector2(40,4)),Color("#15252F"))
		draw_rect(Rect2(center+Vector2(-20,-rect.size.y*.65),Vector2(40.0*hp/max_hp,4)),tint)
