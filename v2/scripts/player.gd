class_name ExpeditionPlayer
extends CharacterBody2D

var state: RunState
var health := 100
var energy := 100.0
var missile_charge := 4
var face := 1.0
var morphed := false
var air_jump_used := false
var grace := 0.0
var buffer := 0.0
var invincible := 0.0
var fire_timer := 0.0
# Pose and projectile share this transform. Artist-space barrel coordinates are
# taken from the existing 128x128 original armoured hero sprite (not the feet).
const FIRE_SCALE := Vector2(0.625,0.5625)
const FIRE_TOP_LEFT := Vector2(-40,-67)
const CANNON_ROOT := Vector2(85,42)
const CANNON_TIP := Vector2(110,42)
const CANNON_REGION := Rect2(85,33,28,18)
var fire_pose_time := 0.0
var muzzle_flash_time := 0.0
var fire_aim := Vector2.RIGHT
var fire_face := 1.0
var shot_color := Color("#62F5D6")
var morph_texture: Texture2D
var morph_spin := 0.0
var morph_transition := 0.0
var dash_timer := 0.0
var dash_cooldown := 0.0
var charge_time := 0.0
var hurt_flash := 0.0
var animation_time := 0.0
var shape_node: CollisionShape2D
var shape: RectangleShape2D
var game: Node2D
var sprite: Texture2D
var run_sprites: Array[Texture2D] = []
var jump_sprite: Texture2D
var land_sprite: Texture2D
var land_timer := 0.0
var climb_ladder: Array = []
var mantle_active := false
var mantle_target := Vector2.ZERO
var mantle_timeout := 0.0
var grapple_active := false
var grapple_anchor := Vector2.ZERO
var grapple_cooldown := 0.0
const GRAPPLE_RANGE := 490.0
const CLIMB_SPEED := 195.0
const GRAPPLE_SPEED := 620.0

func _ready() -> void:
	collision_layer = 2
	collision_mask = 1
	shape = RectangleShape2D.new()
	shape_node = CollisionShape2D.new()
	shape_node.shape = shape
	add_child(shape_node)
	_set_shape(false)
	var path := "res://assets/sprites/player.webp"
	if ResourceLoader.exists(path):
		sprite = load(path) as Texture2D
	for frame in range(1,7):
		var frame_path := "res://assets/sprites/player_run_%02d.webp" % frame
		if ResourceLoader.exists(frame_path):
			run_sprites.append(load(frame_path) as Texture2D)
	if ResourceLoader.exists("res://assets/sprites/player_jump.webp"):
		jump_sprite = load("res://assets/sprites/player_jump.webp") as Texture2D
	if ResourceLoader.exists("res://assets/sprites/player_land.webp"):
		land_sprite = load("res://assets/sprites/player_land.webp") as Texture2D
	if ResourceLoader.exists("res://assets/sprites/player_morph.svg"):
		morph_texture = load("res://assets/sprites/player_morph.svg") as Texture2D
	z_index = 5

func reset_for_room(pos: Vector2) -> void:
	position = pos
	velocity = Vector2.ZERO
	morphed = false
	fire_pose_time = 0.0
	muzzle_flash_time = 0.0
	morph_transition = 0.0
	morph_spin = 0.0
	if shape != null:
		_set_shape(false)
	air_jump_used = false
	buffer = 0.0
	grace = 0.0
	dash_timer = 0.0
	land_timer = 0.0
	climb_ladder.clear()
	mantle_active = false
	grapple_active = false
	grapple_cooldown = 0.0
	invincible = maxf(invincible, .25)

func _set_shape(rolling: bool) -> void:
	var h := 22.0 if rolling else 48.0
	shape.size = Vector2(28.0 if rolling else 30.0, h)
	shape_node.position = Vector2(0, -h/2.0)

# Query the actual size of the prospective standing collider, not a movement
# probe with the smaller ball collider. A tiny floor contact tolerance avoids
# reporting the supporting floor as an obstruction.
func can_stand() -> bool:
	var standing:=RectangleShape2D.new()
	standing.size=Vector2(29.8,47.6)
	var query:=PhysicsShapeQueryParameters2D.new()
	query.shape=standing
	query.transform=Transform2D(0.0,global_position+Vector2(0,-24.3))
	query.collision_mask=collision_mask
	query.exclude=[get_rid()]
	return get_world_2d().direct_space_state.intersect_shape(query,1).is_empty()

func hit_rect() -> Rect2:
	var h := 22.0 if morphed else 48.0
	return Rect2(position + Vector2(-14, -h), Vector2(28, h))

func damage(amount: int, from_x: float) -> void:
	if invincible > 0.0 or health <= 0:
		return
	health = maxi(0, health-amount)
	invincible = 0.85
	hurt_flash = 0.16
	mantle_active = false
	climb_ladder = []
	grapple_active = false
	grapple_cooldown = .30
	velocity.x = 280.0 if position.x > from_x else -280.0
	velocity.y = -220.0
	if game != null:
		game.player_hurt(position, health)

func heal_full() -> void:
	health = state.max_health
	energy = 100.0
	missile_charge = 4

func step(dt: float) -> void:
	if health <= 0:
		return
	animation_time += dt
	land_timer = maxf(0.0, land_timer-dt)
	invincible = maxf(invincible-dt,0)
	hurt_flash = maxf(hurt_flash-dt,0)
	fire_timer = maxf(fire_timer-dt,0)
	fire_pose_time = maxf(fire_pose_time-dt,0)
	muzzle_flash_time = maxf(muzzle_flash_time-dt,0)
	morph_transition = maxf(morph_transition-dt,0)
	dash_cooldown = maxf(dash_cooldown-dt,0)
	dash_timer = maxf(dash_timer-dt,0)
	grapple_cooldown = maxf(0,grapple_cooldown-dt)
	energy = minf(100.0, energy+18.0*dt)
	if is_on_floor():
		grace = .11
		air_jump_used = false
	else:
		grace = maxf(grace-dt,0)
	if Input.is_action_just_pressed("jump"):
		buffer = .12
	else:
		buffer = maxf(buffer-dt,0)
	var horizontal := Input.get_axis("move_left","move_right")
	if absf(horizontal) > .05:
		face = signf(horizontal)
	if Input.is_action_just_pressed("morph") and not state.has("morph"):
		game._show_toast("Morphose verrouillée : vaincre Kérak.",2.2)
	if Input.is_action_just_pressed("morph") and state.has("morph"):
		mantle_active = false
		climb_ladder = []
		grapple_active = false
		if morphed:
			if can_stand():
				morphed = false
				morph_transition = .16
			else:
				game.spawn_effect(position-Vector2(0,14),Color("#F4D18F"),3)
				game._show_toast("Plafond trop bas : sortez du conduit.",2.2)
		else:
			morphed = true
			morph_spin = 0.0
			morph_transition = .16
			fire_pose_time = 0.0
			muzzle_flash_time = 0.0
			charge_time = 0.0
			game.spawn_effect(position-Vector2(0,15),Color("#A1F4C8"),8)
		_set_shape(morphed)
	if Input.is_action_just_pressed("dash") and dash_cooldown <= 0.0 and energy >= 18.0:
		mantle_active = false
		climb_ladder = []
		grapple_active = false
		dash_timer = .14
		dash_cooldown = .65
		energy -= 18.0
		game.spawn_effect(position-Vector2(0,18),Color("#55F2DD"),16)
	if dash_timer > 0:
		velocity = Vector2(face*630.0,0)
	elif _traversal_step(dt,horizontal):
		pass # Ladder/grapple takes precedence over ordinary gravity this frame.
	else:
		var speed := 300.0
		if Input.is_action_pressed("run") or morphed:
			speed = 370.0
		speed *= game.movement_multiplier(hit_rect())
		velocity.x = move_toward(velocity.x,horizontal*speed,(2300.0 if is_on_floor() else 1600.0)*dt)
		velocity.y = minf(velocity.y + 1420*dt, 800)
		if buffer > 0.0:
			if grace > 0.0:
				velocity.y = -615
				game.play_sfx("jump")
				buffer = 0.0
				grace = 0.0
			elif state.has("double_jump") and not air_jump_used:
				velocity.y = -575
				game.play_sfx("jump")
				air_jump_used = true
				buffer = 0.0
				game.spawn_effect(position,Color("#88C8FF"),14)
		if Input.is_action_just_released("jump") and velocity.y < -250:
			velocity.y *= .55
	var was_airborne := not is_on_floor()
	var landing_speed := velocity.y
	var old_x := position.x
	move_and_slide()
	if morphed:
		# Rotate by actual distance, not time or input; stationary ball stays put.
		morph_spin = fposmod(morph_spin + (position.x-old_x)/13.0,TAU)
	if was_airborne and is_on_floor() and landing_speed > 140.0:
		land_timer = 0.10
	position.x = clampf(position.x,23,game.world_size.x-23)
	var aim := Vector2(face,0)
	if Input.is_action_pressed("aim_up"):
		aim = Vector2(0,-1)
	elif Input.is_action_pressed("aim_down") and not is_on_floor():
		aim = Vector2(0,1)
	if state.has("charged_plasma") and Input.is_action_pressed("charge") and not morphed:
		charge_time = minf(1.0,charge_time+dt)
		_aim_cannon(aim)
		fire_pose_time = .24
	if Input.is_action_just_released("charge"):
		if charge_time >= .65 and state.has("charged_plasma") and not morphed and energy >= 22:
			energy -= 22
			_shoot_cannon(aim,24,Color("#F6B36F"),11.0,650.0)
		charge_time = 0
	if Input.is_action_pressed("fire") and fire_timer <= 0.0 and not morphed:
		fire_timer = .17
		_shoot_cannon(aim,8,Color("#62F5D6"),4.5,900.0)
	if Input.is_action_just_pressed("missile") and state.has("missiles") and missile_charge > 0 and not morphed:
		missile_charge -= 1
		_shoot_cannon(aim,30,Color("#FF9A5F"),8.0,780.0)
	if position.y > game.world_size.y+50:
		invincible = 0.0 # Falling out of the map is fatal, even during damage immunity.
		damage(999,position.x)
	queue_redraw()

# Common artist-space muzzle for projectile, light and the visible barrel.
func _aim_cannon(aim: Vector2) -> void:
	fire_aim = aim.normalized()
	fire_face = face

func cannon_pivot_offset() -> Vector2:
	var attachment := FIRE_TOP_LEFT+CANNON_ROOT*FIRE_SCALE
	attachment.x *= fire_face
	return attachment

func _cannon_recoil() -> float:
	return 2.0*clampf(muzzle_flash_time/.09,0,1)

func cannon_muzzle_offset() -> Vector2:
	return cannon_pivot_offset()+fire_aim*((CANNON_TIP.x-CANNON_ROOT.x)*FIRE_SCALE.x-_cannon_recoil())

func _shoot_cannon(aim: Vector2, damage: int, color: Color, radius: float, speed: float) -> void:
	_aim_cannon(aim)
	fire_pose_time = .24
	muzzle_flash_time = .09
	shot_color = color
	game.fire_player(position+cannon_muzzle_offset(),fire_aim,damage,color,radius,speed)

func _draw_cannon_pose(alpha: float) -> void:
	var mod := Color(1,1,1,alpha)
	# Body and articulated arm use source regions of the same original armour
	# sprite so the metal, highlights and silhouette remain consistent.
	if sprite != null:
		draw_set_transform(Vector2.ZERO,0,Vector2(fire_face,1))
		for src: Rect2 in [Rect2(0,0,128,33),Rect2(0,33,85,18),Rect2(0,51,128,77)]:
			draw_texture_rect_region(sprite,Rect2(FIRE_TOP_LEFT+src.position*FIRE_SCALE,src.size*FIRE_SCALE),src,mod)
		draw_set_transform(Vector2.ZERO)
		var pivot:=cannon_pivot_offset()
		draw_circle(pivot,4.0,Color("#253741",alpha))
		draw_arc(pivot,3.8,0,TAU,16,Color("#9B8565",alpha),1.0,true)
		draw_set_transform(pivot-fire_aim*_cannon_recoil(),fire_aim.angle(),Vector2(1,fire_face))
		draw_texture_rect_region(sprite,Rect2((CANNON_REGION.position-CANNON_ROOT)*FIRE_SCALE,CANNON_REGION.size*FIRE_SCALE),CANNON_REGION,mod)
		draw_set_transform(Vector2.ZERO)
	else:
		draw_line(Vector2(0,-32),cannon_pivot_offset(),Color("#8297A0",alpha),12,true)
		draw_line(cannon_pivot_offset(),cannon_muzzle_offset(),Color("#8297A0",alpha),9,true)
	var muzzle := cannon_muzzle_offset()
	if charge_time>0.0:
		draw_arc(muzzle,4+charge_time*9,0,TAU,24,Color("#FFD493"),2,true)
	if muzzle_flash_time>0.0:
		var strength:=clampf(muzzle_flash_time/.09,0,1)
		var side:=fire_aim.orthogonal()
		var flash_col:=Color(shot_color,strength*.8)
		draw_circle(muzzle,8*strength,Color(shot_color,.22*strength))
		draw_colored_polygon(PackedVector2Array([muzzle-side*4*strength,muzzle+fire_aim*14*strength,muzzle+side*4*strength]),flash_col)
		draw_circle(muzzle,3.2*strength,Color(1,1,1,strength))

# Climb on demand; grab only a visible overhead authored anchor. No teleportation:
# the player continues through move_and_slide, so solid walls block the movement.
func _traversal_step(dt: float, horizontal: float) -> bool:
	if morphed:
		return false
	if mantle_active:
		if Input.is_action_just_pressed("jump") or Input.is_action_just_pressed("grapple"):
			mantle_active=false
		else:
			return _step_mantle(dt)
	if state.has("grapple") and Input.is_action_just_pressed("grapple") and grapple_cooldown<=0.0 and energy>=12.0:
		var target:Vector2=game.find_grapple_anchor(position+Vector2(0,-25),GRAPPLE_RANGE)
		if target.is_finite():
			grapple_anchor=target
			grapple_active=true
			climb_ladder=[]
			energy-=12.0
			game.spawn_effect(target,Color("#F6CB82"),14)
			game.play_sfx("unlock")
	if grapple_active:
		var delta:Vector2=grapple_anchor-(position+Vector2(0,-25))
		if Input.is_action_just_pressed("jump") or not Input.is_action_pressed("grapple") or delta.length()<46.0 or not game.grapple_line_clear(position+Vector2(0,-25),grapple_anchor):
			grapple_active=false
			grapple_cooldown=.24
			# Retain current momentum; near the ring, vault away toward horizontal input.
			if delta.length()<46.0 or Input.is_action_just_pressed("jump"):
				velocity.x=face*370.0
				velocity.y=-360.0
			buffer=0.0
			grace=0.0
			return true
		velocity=velocity.move_toward(delta.normalized()*GRAPPLE_SPEED,2600.0*dt)
		if absf(delta.x)>22:
			face=signf(delta.x)
		grace=0.0
		buffer=0.0
		return true
	var vertical:=Input.get_axis("aim_up","aim_down")
	if climb_ladder.is_empty() and absf(vertical)>.15 and not Input.is_action_just_pressed("jump"):
		climb_ladder=game.find_ladder(position)
	if climb_ladder.is_empty():
		return false
	if Input.is_action_just_pressed("jump"):
		climb_ladder=[]
		velocity=Vector2(horizontal*280,-570)
		buffer=0.0
		grace=0.0
		game.play_sfx("jump")
		return true
	var top:=float(climb_ladder[1])
	var bottom:=float(climb_ladder[2])
	# At the final rung, stepping toward an adjacent physical ledge uses a
	# short collision-checked mantle. Works with up still held or released.
	if absf(horizontal)>.15 and vertical<.15 and position.y<=top+3.0:
		if _start_ladder_mantle(signf(horizontal),top):
			climb_ladder=[]
			return _step_mantle(dt)
	if absf(horizontal)>.15 and absf(vertical)<.15:
		climb_ladder=[]
		velocity.x=horizontal*260.0
		return false
	if vertical>.15 and position.y>=bottom-.5:
		climb_ladder=[]
		return false
	var next_y:=clampf(position.y+vertical*CLIMB_SPEED*dt,top,bottom)
	velocity=Vector2(clampf((float(climb_ladder[0])-position.x)/dt,-CLIMB_SPEED,CLIMB_SPEED),(next_y-position.y)/dt)
	air_jump_used=false
	grace=0.0
	buffer=0.0
	return true

# The player may climb out only from the last rung, toward a real nearby
# platform at the ladder's height. Prefer the closest compatible platform.
# Test clearance at the exact standing collider dimensions, including the
# tiny lift that keeps the feet off the side of the solid during crossing.
func _start_ladder_mantle(direction: float, top: float) -> bool:
	var best_distance:=72.0
	var target:=Vector2(INF,INF)
	for ledge:Rect2 in game.solids:
		if ledge.size.x<36.0 or absf(ledge.position.y-top)>4.0:
			continue
		var edge:=ledge.position.x if direction>0 else ledge.end.x
		var gap:float=(edge-position.x)*direction
		if gap < -1.0 or gap>54.0:
			continue
		var candidate:=Vector2(edge+direction*19.0,ledge.position.y-2.0)
		var distance:=absf(candidate.x-position.x)
		if distance>=best_distance:
			continue
		var vertical_move:=Vector2(0,candidate.y-position.y)
		if test_move(transform,vertical_move):
			continue
		var lifted:=transform.translated(vertical_move)
		if test_move(lifted,Vector2(candidate.x-position.x,0)):
			continue
		best_distance=distance
		target=candidate
	if not target.is_finite():
		return false
	mantle_target=target
	mantle_active=true
	mantle_timeout=.48
	grace=0.0
	buffer=0.0
	return true

func _step_mantle(dt:float) -> bool:
	mantle_timeout-=dt
	var offset:=mantle_target-position
	if mantle_timeout<=0.0 or (absf(offset.x)<.4 and absf(offset.y)<.4):
		mantle_active=false
		return false # ordinary gravity lands on the target ledge
	# Lift first, then move sideways. Both phases use move_and_slide normally;
	# no position assignment, no skipping collisions, no mid-air mantle.
	if absf(offset.y)>.4:
		velocity=Vector2(0,clampf(offset.y/dt,-180.0,180.0))
	else:
		velocity=Vector2(clampf(offset.x/dt,-260.0,260.0),0)
	return true

func _draw() -> void:
	var glow := Color("#6FF3DE")
	var col := Color("#DCC7A4")
	if hurt_flash > 0:
		col = Color.WHITE
	var alpha := .42 if invincible > 0 and int(invincible*18)%2 == 0 else 1.0
	if grapple_active:
		var tether:Vector2=grapple_anchor-position
		draw_line(Vector2(0,-27),tether,Color("#111E2C"),6,true)
		draw_line(Vector2(0,-27),tether,Color("#F9D995"),2,true)
		draw_circle(tether,5,Color("#FFF1C6"))
	if morphed:
		var center:=Vector2(0,-13)
		var blend:=1.0-clampf(morph_transition/.16,0,1)
		# Never exceed the 30px physical clearance, including during transition.
		var size:=Vector2(26.0,26.0)
		if morph_texture!=null:
			draw_set_transform(center,morph_spin,Vector2.ONE)
			draw_texture_rect(morph_texture,Rect2(-size*.5,size),false,Color(1,1,1,alpha))
			draw_set_transform(Vector2.ZERO)
		else:
			draw_circle(center,12.5,Color("#10212B"))
			draw_arc(center,10,morph_spin,morph_spin+4.4,16,glow,3,true)
		if morph_transition>0:
			draw_arc(center,13.8,-PI*.5,-PI*.5+TAU*blend,24,Color(glow,.85*(1-blend)),1.6,true)
		return
	if fire_pose_time>0 or charge_time>0:
		_draw_cannon_pose(alpha)
	elif sprite != null:
		var draw_sprite: Texture2D = sprite
		if not is_on_floor() and jump_sprite != null:
			draw_sprite = jump_sprite
		elif land_timer > 0.0 and land_sprite != null:
			draw_sprite = land_sprite
		elif is_on_floor() and absf(velocity.x)>35 and not run_sprites.is_empty():
			var rate := 8.0 + 5.0*clampf(absf(velocity.x)/370.0,0.0,1.0)
			draw_sprite = run_sprites[int(animation_time*rate)%run_sprites.size()]
		var bob:=sin(animation_time*18)*2.0 if absf(velocity.x)>35 and is_on_floor() and draw_sprite==sprite else 0.0
		var stretch:=clampf(velocity.y/1600,-.08,.08) if not is_on_floor() and draw_sprite==sprite else 0.0
		var size := Vector2(80.0*(1.0-stretch),80.0*(1.0+stretch))
		var top_left:=Vector2(-size.x*.5,-size.y+5+bob)
		if face > 0:
			draw_texture_rect(draw_sprite,Rect2(top_left,size),false,Color(1,1,1,alpha))
		else:
			draw_set_transform(Vector2.ZERO,0,Vector2(-1,1))
			draw_texture_rect(draw_sprite,Rect2(top_left,size),false,Color(1,1,1,alpha))
			draw_set_transform(Vector2.ZERO)
	else:
		# Original compact deep-sea expedition silhouette, not any existing character.
		var stride := sin(animation_time*17.0)*5.0 if absf(velocity.x)>40 and is_on_floor() else 0.0
		draw_line(Vector2(-6,-17),Vector2(-8-stride,-1),Color("#596E79",alpha),10,true)
		draw_line(Vector2(7,-17),Vector2(9+stride,-1),Color("#8297A0",alpha),10,true)
		draw_rect(Rect2(-13,-37,26,22),Color("#3A5966",alpha))
		draw_rect(Rect2(-10,-36,20,16),Color(col,alpha))
		draw_circle(Vector2(0,-43),10,Color("#1B303C",alpha))
		draw_rect(Rect2(face*2-4,-46,10,5),Color(glow,alpha))
		draw_line(Vector2(face*7,-31),Vector2(face*21,-26),Color("#657C86",alpha),10,true)
		draw_circle(Vector2(face*23,-26),4,Color(glow,alpha))
		draw_rect(Rect2(-3,-31,6,9),glow.darkened(.2))
	if state!=null and state.has("ice_armor"):
		draw_arc(Vector2(0,-29),24,PI*.24,PI*1.72,22,Color("#8CCEFF55"),1.5,true)
	if morph_transition>0.0:
		draw_arc(Vector2(0,-27),18,0,TAU,24,Color(glow,morph_transition/.16*.5),2,true)
