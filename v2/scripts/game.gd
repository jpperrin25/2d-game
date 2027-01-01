extends Node2D
# Entire gameplay loop; room geometry and gates are supplied by data/world.json.

const W := 1280.0
const H := 720.0
const FLOOR := 660.0
const MAIN_FONT := "Noto Sans"
const Guide = preload("res://scripts/campaign_guide.gd")
const TouchPad = preload("res://scripts/touch_controls.gd")
const SAVE_PATH := "user://orpheus-v2-campaign.json"
var world_size := Vector2(1280,720)
var floor_y := 660.0
var camera: Camera2D
var audio_muted:=false
var audio_ambient: AudioStreamPlayer
var audio_fx: Array[AudioStreamPlayer]=[]
var audio_cache: Dictionary={}
var audio_index:=0
var current_ambient:=""
var save_path := SAVE_PATH
var world: Dictionary
var run: RunState
var room_id := "A01"
var room: Dictionary
var biome: Dictionary
var accent := Color("#63DFD8")
var terrain := Color("#233F49")
var darkness := Color("#10232D")
var background: Texture2D
var bg_cache: Dictionary = {}
var terrain_cache: Dictionary = {}
var terrain_texture: Texture2D
var icon_cache: Dictionary = {}
var player: ExpeditionPlayer
var enemies: Array[NereideEnemy] = []
var projectiles: Array[Dictionary] = []
var particles: Array[Dictionary] = []
var solids: Array[Rect2] = []
var level: Node2D
var world_clock := 0.0
var hud: CanvasLayer
var radar: RoomRadar
var screen_decor: ExpeditionScreenDecor
var signal_label: Label
var signal_time:=0.0
var scene_details:=true
var scene_depth:=SceneDepth.new()
var overlay: Control
var overlay_box: VBoxContainer
var overlay_panel: PanelContainer
var overlay_shade: ColorRect
var title_label: Label
var gameplay_hud_nodes: Array[Control]=[]
var mission_label: Label
var info_label: Label
var hpbar: ProgressBar
var enbar: ProgressBar
var bossbar: ProgressBar
var boss_label: Label
var prompt_label: Label
var toast_label: Label
var toast_time := 0.0
var mode := "menu"
var toast_text := ""
var screen_flash := 0.0
var target_interaction: Dictionary = {}
var objective:Dictionary={}
var objective_index:=-1
var guide_enabled:=true
var controls_return:="menu"
var touch_mode:=0 # auto / on / off
var touch_controls:Control
var keyboard_hint:Label
var font := ThemeDB.fallback_font

func _ready() -> void:
	_setup_inputs()
	world=WorldData.load_world()
	if world.is_empty():
		push_error("ORPHEUS: data/world.json invalid")
		return
	run=RunState.new()
	level=Node2D.new()
	add_child(level)
	player=ExpeditionPlayer.new()
	player.game=self
	add_child(player)
	player.state=run
	camera=Camera2D.new()
	add_child(camera)
	camera.enabled=true
	camera.make_current()
	_setup_audio()
	_build_hud()
	_enter_room(world["start"],"",Vector2.ZERO)
	_show_menu()

# Original environmental sound design; optional, low default volume.
func _setup_audio() -> void:
	if DisplayServer.get_name()=="headless":
		audio_muted=true
	audio_ambient=AudioStreamPlayer.new()
	audio_ambient.volume_db=-28.0
	add_child(audio_ambient)
	for i in range(5):
		var fx:=AudioStreamPlayer.new()
		fx.volume_db=-23.0
		add_child(fx)
		audio_fx.append(fx)

func _audio_stream(name: String) -> AudioStream:
	if not audio_cache.has(name):
		var path:="res://assets/audio/"+name+".wav"
		audio_cache[name]=load(path) as AudioStream if ResourceLoader.exists(path) else null
	return audio_cache[name] as AudioStream

func _play_ambient(name: String) -> void:
	if audio_ambient==null:
		return
	if current_ambient==name:
		return
	current_ambient=name
	audio_ambient.stop()
	var source:=_audio_stream(name)
	if source is AudioStreamWAV:
		var looped:AudioStreamWAV=source.duplicate() as AudioStreamWAV
		looped.loop_mode=AudioStreamWAV.LOOP_FORWARD
		looped.loop_begin=0
		looped.loop_end=int(looped.get_length()*looped.mix_rate)
		audio_ambient.stream=looped
	else:
		audio_ambient.stream=source
	if not audio_muted and audio_ambient.stream!=null:
		audio_ambient.play()

func play_sfx(name: String) -> void:
	if audio_muted or audio_fx.is_empty():
		return
	var source:=_audio_stream(name)
	if source==null:
		return
	var fx:=audio_fx[audio_index%audio_fx.size()]
	audio_index+=1
	fx.stream=source
	fx.play()

func _toggle_audio() -> void:
	audio_muted=not audio_muted
	if audio_muted:
		audio_ambient.stop()
		for fx: AudioStreamPlayer in audio_fx:
			fx.stop()
	elif audio_ambient.stream!=null:
		audio_ambient.play()
	_show_toast("AUDIO COUPÉ" if audio_muted else "AUDIO ACTIF",2)
	if mode=="menu":
		_show_menu()

func _setup_inputs() -> void:
	var binds: Dictionary = {
		"move_left":[KEY_LEFT,KEY_A,KEY_Q], "move_right":[KEY_RIGHT,KEY_D],
		"jump":[KEY_SPACE], "fire":[KEY_F,KEY_J],
		"interact":[KEY_E], "dash":[KEY_CTRL,KEY_K],
		"run":[KEY_SHIFT], "morph":[KEY_M], "charge":[KEY_C],
		"missile":[KEY_R], "aim_up":[KEY_UP,KEY_W,KEY_Z],
		"aim_down":[KEY_DOWN,KEY_S], "pause":[KEY_ESCAPE],
		"grapple":[KEY_G], "map":[KEY_TAB], "codex":[KEY_I], "mute":[KEY_V]
	}
	for action: String in binds:
		if not InputMap.has_action(action):
			InputMap.add_action(action)
		for logical: int in binds[action]:
			var event := InputEventKey.new()
			# The controls menu advertises printed letters, not QWERTY positions.
			# In particular French M physically occupies the US semicolon key.
			event.keycode=logical
			InputMap.action_add_event(action,event)
	var joy: Dictionary = {"jump":JOY_BUTTON_A,"fire":JOY_BUTTON_X,"interact":JOY_BUTTON_Y,
		"dash":JOY_BUTTON_B,"morph":JOY_BUTTON_LEFT_SHOULDER,"missile":JOY_BUTTON_RIGHT_SHOULDER,
		"charge":JOY_BUTTON_RIGHT_STICK,"grapple":JOY_BUTTON_LEFT_STICK,"map":JOY_BUTTON_BACK,"pause":JOY_BUTTON_START,
		"move_left":JOY_BUTTON_DPAD_LEFT,"move_right":JOY_BUTTON_DPAD_RIGHT,
		"aim_up":JOY_BUTTON_DPAD_UP,"aim_down":JOY_BUTTON_DPAD_DOWN}
	for action: String in joy:
		var event := InputEventJoypadButton.new()
		event.button_index=joy[action]
		InputMap.action_add_event(action,event)
	for pair: Array in [["move_left",JOY_AXIS_LEFT_X,-1.0],["move_right",JOY_AXIS_LEFT_X,1.0],["aim_up",JOY_AXIS_LEFT_Y,-1.0],["aim_down",JOY_AXIS_LEFT_Y,1.0]]:
		var motion:=InputEventJoypadMotion.new()
		motion.axis=int(pair[1])
		motion.axis_value=float(pair[2])
		InputMap.action_add_event(pair[0],motion)

func _new_run() -> void:
	run=RunState.new()
	objective_index=-1
	player.state=run
	player.heal_full()
	_enter_room(world["start"],"",Vector2.ZERO)
	_set_play()
	_show_toast("MISSION REÇUE  /  NÉRÉIDE-7 — Retrouvez les traces de l'expédition.",5)
	_save()

func _continue_run() -> void:
	var loaded:=RunState.new()
	if not loaded.load_from_disk(world,save_path):
		_show_toast("Sauvegarde introuvable ou invalide.",4)
		return
	run=loaded
	objective_index=-1
	player.state=run
	player.heal_full()
	_enter_room(run.checkpoint,"",run.checkpoint_pos)
	_set_play()
	_show_toast("Sauvegarde reprise",3)

func _save() -> void:
	if not run.save_to_disk(save_path):
		_show_toast("Sauvegarde impossible sur ce disque.",4)

func _enter_room(next: String, from: String, exact: Vector2) -> void:
	if not world["rooms"].has(next):
		push_error("Unknown room: "+next)
		return
	for child: Node in level.get_children():
		level.remove_child(child)
		child.queue_free()
	for enemy: NereideEnemy in enemies:
		if is_instance_valid(enemy):
			remove_child(enemy)
			enemy.queue_free()
	enemies.clear()
	solids.clear()
	projectiles.clear()
	particles.clear()
	room_id=next
	room=world["rooms"][room_id]
	world_size=WorldData.to_vec(room.get("size",[1280,720]))
	floor_y=world_size.y-60.0
	biome=world["biomes"][room["biome"]]
	accent=WorldData.color_hex(biome["accent"])
	terrain=WorldData.color_hex(biome["terrain"])
	darkness=WorldData.color_hex(biome["dark"])
	var biome_id: String=room["biome"]
	scene_depth.configure(room_id,biome_id,world_size,floor_y,accent)
	if not bg_cache.has(biome_id):
		var path:="res://assets/backgrounds/"+biome_id+".webp"
		bg_cache[biome_id]=load(path) as Texture2D if ResourceLoader.exists(path) else null
	background=bg_cache[biome_id] as Texture2D
	if not terrain_cache.has(biome_id):
		var texture_path:="res://assets/terrain/"+biome_id+".svg"
		terrain_cache[biome_id]=load(texture_path) as Texture2D if ResourceLoader.exists(texture_path) else null
	terrain_texture=terrain_cache[biome_id] as Texture2D
	_play_ambient(biome_id)
	var segments:Array=room.get("floor_segments",[[0,world_size.x]])
	for part:Array in segments:
		_add_platform(Rect2(float(part[0]),floor_y,float(part[1]),world_size.y-floor_y))
	for raw: Array in room.get("platforms",[]):
		_add_platform(Rect2(float(raw[0]),float(raw[1]),float(raw[2]),float(raw[3])))
	for roof: Rect2 in WorldData.tunnel_roofs(room):
		_add_platform(roof)
	# World boundaries do not have decorative hitboxes.
	_add_boundary(Rect2(-24,0,24,world_size.y))
	_add_boundary(Rect2(world_size.x,0,24,world_size.y))
	_add_boundary(Rect2(0,-24,world_size.x,24))
	for spec: Dictionary in room.get("enemies",[]):
		_spawn_enemy(spec)
	var boss_id: String=room.get("boss","")
	if boss_id!="" and not run.bosses.has(boss_id):
		var spec: Dictionary=world["bosses"][boss_id].duplicate()
		spec["x"]=world_size.x*.56
		spec["y"]=floor_y-200 if spec.get("type","")=="flying" else floor_y-22
		_spawn_enemy(spec,boss_id)
	var pos:=WorldData.to_vec(room["spawn"])
	if exact!=Vector2.ZERO:
		pos=exact
	elif from!="":
		for door: Dictionary in room.get("doors",[]):
			if door["to"]==from:
				pos=Vector2(clampf(float(door["x"])+(48 if float(door["x"])<640 else -48),45,world_size.x-45),float(door["y"]))
				break
	player.reset_for_room(pos)
	_update_camera(0.0,true)
	var first_visit:=not run.visited.has(room_id)
	run.visited[room_id]=true
	if radar!=null:
		radar.setup(world,run,room_id)
		radar.set_player_position(player.position)
	if signal_label!=null:
		signal_label.text=EnvironmentalStory.hint(room_id)
		signal_time=8.0 if first_visit else 4.0
	screen_flash=.22
	queue_redraw()
	_update_hud()

func _add_platform(rect: Rect2) -> void:
	solids.append(rect)
	_add_boundary(rect)

func _add_boundary(rect: Rect2) -> void:
	var body:=StaticBody2D.new()
	body.collision_layer=1
	body.collision_mask=0
	body.position=rect.get_center()
	var shape:=RectangleShape2D.new()
	shape.size=rect.size
	var c:=CollisionShape2D.new()
	c.shape=shape
	body.add_child(c)
	level.add_child(body)

func _spawn_enemy(spec: Dictionary,boss_id: String="") -> void:
	var e:=NereideEnemy.new()
	e.configure(spec,self,boss_id)
	add_child(e)
	enemies.append(e)

func fire_player(pos: Vector2,dir: Vector2,damage: int,color: Color,radius: float,speed: float) -> void:
	projectiles.append({"pos":pos,"prev":pos,"vel":dir.normalized()*speed,"damage":damage,"color":color,"r":radius,"life":1.25,"enemy":false})
	spawn_effect(pos,color,4)
	play_sfx("fire")

func fire_enemy(pos: Vector2,dir: Vector2,damage: int,color: Color,radius: float) -> void:
	projectiles.append({"pos":pos,"prev":pos,"vel":dir.normalized()*330.0,"damage":damage,"color":color,"r":radius,"life":3.0,"enemy":true})
	spawn_effect(pos,color,4)

func enemy_defeated(enemy: NereideEnemy) -> void:
	spawn_effect(enemy.hit_rect().get_center(),enemy.tint,35 if enemy.boss else 12)
	player.energy=minf(100,player.energy+15)
	if not enemy.boss:
		player.health=mini(run.max_health,player.health+5)
		return
	var spec: Dictionary=world["bosses"][enemy.id]
	if run.grant_boss(enemy.id,spec):
		play_sfx("unlock")
		player.heal_full()
		_show_toast(spec["line"],6)
		_save()
		if run.won:
			_show_ending()

func player_hurt(pos: Vector2,remaining: int) -> void:
	screen_flash=.15
	play_sfx("hurt")
	spawn_effect(pos-Vector2(0,20),Color("#FA736E"),12)
	if remaining<=0:
		_show_death()

func spawn_effect(pos: Vector2,color: Color,count: int) -> void:
	for i in range(count):
		if particles.size() >= 230:
			break
		var d:=Vector2.from_angle(randf()*TAU)*randf_range(45,180)
		var life:=randf_range(.15,.43)
		particles.append({"pos":pos,"vel":d,"life":life,"max":life,"color":color,"size":randf_range(1.5,4.0)})

func _update_camera(dt: float,snap: bool=false) -> void:
	if camera==null:
		return
	var desired:=player.position+Vector2(player.face*64,-125)
	# If the room is smaller than the viewport, center it. Otherwise clamp to real room bounds.
	var min_x:=minf(W*.5,world_size.x*.5)
	var max_x:=maxf(world_size.x-W*.5,world_size.x*.5)
	var min_y:=minf(H*.5,world_size.y*.5)
	var max_y:=maxf(world_size.y-H*.5,world_size.y*.5)
	desired.x=clampf(desired.x,min_x,max_x)
	desired.y=clampf(desired.y,min_y,max_y)
	camera.position=desired if snap else camera.position.lerp(desired,1.0-exp(-dt*8.0))
	camera.offset=Vector2.ZERO if snap else Vector2(sin(world_clock*85.0),cos(world_clock*77.0))*screen_flash*12

func _physics_process(dt: float) -> void:
	if world.is_empty():
		return
	world_clock+=dt
	screen_flash=maxf(0,screen_flash-dt)
	toast_time=maxf(0,toast_time-dt)
	if mode=="play": signal_time=maxf(0,signal_time-dt)
	toast_label.visible=toast_time>0
	toast_label.modulate.a=minf(1.0,toast_time*2.0)
	if mode=="play":
		player.step(dt)
		_hazard_step()
		for enemy: NereideEnemy in enemies:
			if enemy.hp>0 and mode=="play":
				enemy.step(dt,player)
		if mode=="play":
			_step_projectiles(dt)
			_interaction()
		_step_particles(dt)
		_update_camera(dt)
	_update_hud()
	queue_redraw()

func _step_projectiles(dt: float) -> void:
	for i in range(projectiles.size()-1,-1,-1):
		var p: Dictionary=projectiles[i]
		var old: Vector2=p["pos"]
		var v: Vector2=p["vel"]
		var new_pos: Vector2=old+v*dt
		p["prev"]=old
		p["pos"]=new_pos
		p["life"]=float(p["life"])-dt
		var dead: bool=p["life"]<=0 or new_pos.x<0 or new_pos.x>world_size.x or new_pos.y<0 or new_pos.y>world_size.y
		for rect: Rect2 in solids:
			if rect.has_point(new_pos):
				dead=true
				break
		if not dead:
			var radius: float=p["r"]
			var hit:=Rect2(new_pos-Vector2.ONE*radius,Vector2.ONE*radius*2.0)
			if bool(p["enemy"]):
				if hit.intersects(player.hit_rect()):
					player.damage(int(p["damage"]),old.x)
					dead=true
			else:
				for enemy: NereideEnemy in enemies:
					if enemy.hp>0 and hit.intersects(enemy.hit_rect()):
						enemy.take_hit(int(p["damage"]))
						dead=true
						break
		if dead:
			spawn_effect(new_pos,p["color"],4)
			projectiles.remove_at(i)

# Authored non-solid traversal aids. Feet coordinate permits a ladder entry at
# either end or from a mid-air crossing without modifying physical platforms.
func find_ladder(feet: Vector2) -> Array:
	var best:Array=[]
	var score:=34.0
	for ladder:Array in room.get("ladders",[]):
		var dx:=absf(feet.x-float(ladder[0]))
		if dx<score and feet.y>=float(ladder[1])-18 and feet.y<=float(ladder[2])+12:
			best=ladder.duplicate()
			score=dx
	return best

func grapple_line_clear(origin: Vector2,target: Vector2) -> bool:
	var ray:=PhysicsRayQueryParameters2D.create(origin,target,1)
	return get_world_2d().direct_space_state.intersect_ray(ray).is_empty()

func find_grapple_anchor(origin: Vector2,max_range: float) -> Vector2:
	var best:=Vector2(INF,INF)
	var range_left:=max_range
	for raw:Array in room.get("grapple_anchors",[]):
		var point:=WorldData.to_vec(raw)
		var distance:=origin.distance_to(point)
		if point.y<origin.y-25 and distance<range_left and grapple_line_clear(origin,point):
			best=point
			range_left=distance
	return best

func movement_multiplier(rect: Rect2) -> float:
	for hazard: Dictionary in room.get("hazards",[]):
		var raw:Array=hazard["rect"]
		var area:=Rect2(float(raw[0]),float(raw[1]),float(raw[2]),float(raw[3]))
		if hazard["kind"]=="water" and area.intersects(rect):
			return .64
	return 1.0

# One timing source for visual warnings and real damage. Consoles can deactivate
# authored hazards without spawning an unrelated invisible barrier.
func _hazard_active(hazard:Dictionary) -> bool:
	var disabled_by:String=hazard.get("disabled_by","")
	if disabled_by!="" and run.has(disabled_by): return false
	var kind:String=hazard["kind"]
	var period:float=float(hazard.get("period",2.4 if kind in ["steam","pulse"] else 0.0))
	return period<=0.0 or fmod(world_clock,period)<=float(hazard.get("active_time",1.05))

func _hazard_step() -> void:
	for hazard: Dictionary in room.get("hazards",[]):
		var raw:Array=hazard["rect"]
		var area:=Rect2(float(raw[0]),float(raw[1]),float(raw[2]),float(raw[3]))
		if not area.intersects(player.hit_rect()):
			continue
		var kind:String=hazard["kind"]
		if kind=="water" or (kind=="cold" and run.has("ice_armor")):
			continue
		if not _hazard_active(hazard):
			continue
		player.damage(int(hazard.get("damage",8)),area.get_center().x)

func _step_particles(dt: float) -> void:
	for i in range(particles.size()-1,-1,-1):
		var p: Dictionary=particles[i]
		p["pos"]+=p["vel"]*dt
		p["vel"]*=pow(.15,dt)
		p["life"]-=dt
		if p["life"]<=0:
			particles.remove_at(i)

func _objects() -> Array[Dictionary]:
	var list: Array[Dictionary]=[]
	for kind: String in ["doors","keys","terminals","archives","upgrades"]:
		for item: Dictionary in room.get(kind,[]):
			if kind=="keys" and (run.keys.has(item["id"]) or (item.has("boss") and not run.bosses.has(item["boss"]))):
				continue
			if kind=="upgrades" and run.upgrades.has(item["id"]):
				continue
			list.append({"kind":kind,"item":item,"pos":Vector2(float(item["x"]),float(item["y"]))})
	if room.has("checkpoint"):
		list.append({"kind":"checkpoint","item":{},"pos":WorldData.to_vec(room["checkpoint"])})
	return list

func _interaction() -> void:
	target_interaction={}
	var best:=104.0
	for obj: Dictionary in _objects():
		var p: Vector2=obj["pos"]
		var d:=player.position.distance_to(p)
		if d<best:
			target_interaction=obj
			best=d
	prompt_label.text=""
	if target_interaction.is_empty():
		return
	var kind: String=target_interaction["kind"]
	var item: Dictionary=target_interaction["item"]
	var line: String=""
	match kind:
		"doors":
			if not WorldData.door_clue_known(item,run):
				line="Inspecter une trace anormale"
			else:
				line=item["label"]
				if not WorldData.door_archive_known(item,run):
					line+="  /  "+String(item.get("archive_requirement","CODE ANTENNE REQUIS"))
				elif not run.meets(item.get("need",[])):
					line+="  /  VERROUILLÉ : "+_requirements(item.get("need",[]))
				elif not WorldData.door_is_unlocked(item,run):
					line+="  /  GARDIEN ACTIF"
				elif item.get("mode","")=="morph" and not player.morphed:
					line+="  /  Activez M (morphose)"
		"keys":
			line="Récupérer "+item["id"]
		"terminals":
			var t: Dictionary=world["terminals"][item["id"]]
			line=t["name"]+("  /  ACTIVE" if run.has(t["unlock"]) else "")
		"archives":
			line="Lire "+item["title"]
		"upgrades":
			line="Intégrer module de santé"
		"checkpoint":
			line="Synchroniser / soigner / sauvegarder"
	prompt_label.text=("[ACT.]   " if touch_controls!=null and touch_controls.visible else "[E] / [Y]   ")+line
	if Input.is_action_just_pressed("interact"):
		_do_interaction(kind,item)

func _do_interaction(kind: String,item: Dictionary) -> void:
	match kind:
		"doors":
			if not WorldData.door_clue_known(item,run):
				_show_toast(item.get("trace","Une preuve reste à retrouver."),5)
				return
			if not WorldData.door_archive_known(item,run):
				_show_toast(item.get("archive_hint","Code du sas manquant : traversez les passerelles vers l’antenne."),4)
				return
			if not run.meets(item.get("need",[])):
				_show_toast("Accès refusé : "+_requirements(item.get("need",[])),3)
				return
			if not WorldData.door_is_unlocked(item,run):
				_show_toast("Le gardien maintient le relais verrouillé.",4)
				return
			if item.get("mode","")=="morph" and not player.morphed:
				_show_toast("Activez la morphose avec M pour passer.",3)
				return
			if item.get("mode","")=="wall":
				spawn_effect(player.position-Vector2(0,22),accent,24)
			var old:=room_id
			_enter_room(item["to"],old,Vector2.ZERO)
			_show_toast(biome["name"]+"  //  "+room["name"],2.5)
		"keys":
			run.keys[item["id"]]=true
			play_sfx("unlock")
			_show_toast("CLÉ ACQUISE : "+item["id"],3)
			_save()
		"terminals":
			var t: Dictionary=world["terminals"][item["id"]]
			if run.has(t["unlock"]):
				_show_toast(t["name"]+" déjà active",2)
			elif run.activate_terminal(item["id"],t):
				play_sfx("unlock")
				player.missile_charge=4
				_show_toast("TERMINAL ACTIF : "+t["name"],4)
				_save()
			else:
				_show_toast("Clé requise : "+t["key"],3)
		"archives":
			run.archives[item["id"]]=true
			play_sfx("archive")
			_save()
			_show_archive(item)
		"upgrades":
			if run.collect_upgrade(item["id"],int(item["amount"])):
				play_sfx("unlock")
				player.heal_full()
				_show_toast("MODULE INTÉGRÉ  +"+str(item["amount"])+" SANTÉ MAX",4)
				_save()
		"checkpoint":
			run.checkpoint=room_id
			run.checkpoint_pos=WorldData.to_vec(room["checkpoint"])
			player.heal_full()
			_save()
			_show_toast("SYNCHRONISATION OK  /  SAUVEGARDE",3)

func _requirements(needs: Array) -> String:
	var names: Dictionary={"morph":"Morphose","double_jump":"Double saut","elevators":"Ascenseurs","portals":"Portails","missiles":"Armurerie","ice_armor":"Armure cryostable","wall_break":"Brise-paroi","grapple":"Filin magnétique","charged_plasma":"Plasma chargé"}
	var missing:=PackedStringArray()
	for flag: String in needs:
		if not run.has(flag):
			missing.append(names.get(flag,flag))
	return ", ".join(missing)

# ----- HUD / menus (CanvasLayer, all in design resolution) -----
func _label(text: String,size: int,color: Color=Color("#E3F7F1")) -> Label:
	var label:=Label.new()
	label.text=text
	label.add_theme_font_size_override("font_size",size)
	label.add_theme_color_override("font_color",color)
	return label

func _style(bg: Color,border: Color=Color("#365669")) -> StyleBoxFlat:
	var s:=StyleBoxFlat.new()
	s.bg_color=bg
	s.border_color=border
	s.set_border_width_all(1)
	s.set_corner_radius_all(3)
	s.content_margin_left=12
	s.content_margin_right=12
	s.content_margin_top=8
	s.content_margin_bottom=8
	return s

func _bar(color: Color,max_val: float) -> ProgressBar:
	var b:=ProgressBar.new()
	b.max_value=max_val
	b.value=max_val
	b.show_percentage=false
	b.custom_minimum_size=Vector2(200,9)
	b.add_theme_stylebox_override("background",_style(Color("#142635"),Color("#3A596A")))
	b.add_theme_stylebox_override("fill",_style(color,color))
	return b

func _build_hud() -> void:
	hud=CanvasLayer.new()
	add_child(hud)
	var top:=PanelContainer.new()
	top.position=Vector2(22,16)
	top.size=Vector2(352,94)
	top.add_theme_stylebox_override("panel",_style(Color("#102531BA")))
	hud.add_child(top)
	gameplay_hud_nodes.append(top)
	var vb:=VBoxContainer.new()
	top.add_child(vb)
	title_label=_label("ORPHEUS // SUIT TELEMETRY",15,Color("#96F4E2"))
	title_label.clip_text=true
	title_label.text_overrun_behavior=TextServer.OVERRUN_TRIM_ELLIPSIS
	vb.add_child(title_label)
	hpbar=_bar(Color("#71DFC9"),100)
	enbar=_bar(Color("#F1BC76"),100)
	vb.add_child(hpbar)
	vb.add_child(enbar)
	info_label=_label("100 PV / 100 ÉNERGIE",12)
	vb.add_child(info_label)
	var right:=PanelContainer.new()
	right.position=Vector2(906,16)
	right.size=Vector2(352,106)
	right.add_theme_stylebox_override("panel",_style(Color("#102531BA")))
	hud.add_child(right)
	gameplay_hud_nodes.append(right)
	mission_label=_label("",14)
	mission_label.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	right.add_child(mission_label)
	boss_label=_label("",17,Color("#F6D6C0"))
	boss_label.position=Vector2(240,106)
	boss_label.size=Vector2(800,25)
	boss_label.horizontal_alignment=HORIZONTAL_ALIGNMENT_CENTER
	hud.add_child(boss_label)
	bossbar=_bar(Color("#EA98C9"),100)
	bossbar.position=Vector2(420,132)
	bossbar.size=Vector2(440,12)
	hud.add_child(bossbar)
	prompt_label=_label("",18,Color("#F4EBD0"))
	prompt_label.position=Vector2(230,594)
	prompt_label.size=Vector2(820,44)
	prompt_label.horizontal_alignment=HORIZONTAL_ALIGNMENT_CENTER
	prompt_label.add_theme_color_override("font_shadow_color",Color.BLACK)
	prompt_label.add_theme_constant_override("shadow_offset_x",2)
	prompt_label.add_theme_constant_override("shadow_offset_y",2)
	hud.add_child(prompt_label)
	toast_label=_label("",18,Color("#A9FAE7"))
	toast_label.position=Vector2(180,169)
	toast_label.size=Vector2(920,52)
	toast_label.horizontal_alignment=HORIZONTAL_ALIGNMENT_CENTER
	toast_label.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	toast_label.add_theme_color_override("font_outline_color",Color("#101D2B"))
	toast_label.add_theme_constant_override("outline_size",6)
	hud.add_child(toast_label)
	var controls:=_label("Q/D OU FLÈCHES    ESPACE  SAUT    F  PLASMA    E  INTERAGIR    Z/S  ÉCHELLE    G  GRAPPIN    TAB  CARTE    I  ARCHIVES    ESC  PAUSE",13,Color("#B0C7CA"))
	controls.position=Vector2(165,684)
	controls.size=Vector2(970,22)
	controls.horizontal_alignment=HORIZONTAL_ALIGNMENT_CENTER
	hud.add_child(controls)
	gameplay_hud_nodes.append(controls)
	keyboard_hint=controls
	radar=RoomRadar.new()
	radar.position=Vector2(23,495)
	radar.size=Vector2(166,180)
	hud.add_child(radar)
	gameplay_hud_nodes.append(radar)
	signal_label=_label("",14,Color("#BEE8E5"))
	signal_label.position=Vector2(24,118)
	signal_label.size=Vector2(342,65)
	signal_label.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	signal_label.add_theme_color_override("font_outline_color",Color("#081923"))
	signal_label.add_theme_constant_override("outline_size",4)
	hud.add_child(signal_label)
	touch_controls=TouchPad.new()
	touch_controls.size=Vector2(W,H)
	hud.add_child(touch_controls)
	touch_controls.menu_request.connect(_touch_menu)
	overlay=Control.new()
	overlay.mouse_filter=Control.MOUSE_FILTER_STOP
	hud.add_child(overlay)
	overlay.size=Vector2(W,H)
	overlay_shade=ColorRect.new()
	overlay_shade.color=Color("#08131ED8")
	overlay_shade.size=Vector2(W,H)
	overlay.add_child(overlay_shade)
	screen_decor=ExpeditionScreenDecor.new()
	overlay.add_child(screen_decor)
	overlay_panel=PanelContainer.new()
	overlay_panel.position=Vector2(260,105)
	overlay_panel.size=Vector2(760,510)
	overlay_panel.add_theme_stylebox_override("panel",_style(Color("#132935EC"),Color("#5F9DA8")))
	overlay.add_child(overlay_panel)
	var scroll:=ScrollContainer.new()
	scroll.horizontal_scroll_mode=ScrollContainer.SCROLL_MODE_DISABLED
	overlay_panel.add_child(scroll)
	overlay_box=VBoxContainer.new()
	overlay_box.custom_minimum_size=Vector2(710,0)
	overlay_box.size_flags_horizontal=Control.SIZE_EXPAND_FILL
	overlay_box.add_theme_constant_override("separation",10)
	scroll.add_child(overlay_box)

func _update_hud() -> void:
	if hud==null or player==null:
		return
	for control:Control in gameplay_hud_nodes:
		control.visible=mode=="play"
	var touch_active:=mode=="play" and (touch_mode==1 or (touch_mode==0 and DisplayServer.is_touchscreen_available()))
	if touch_controls!=null:
		touch_controls.unlocked={"morph":run.has("morph"),"missile":run.has("missiles"),"charge":run.has("charged_plasma"),"grapple":run.has("grapple")}
		touch_controls.set_active(touch_active)
	if keyboard_hint!=null:keyboard_hint.visible=mode=="play" and not touch_active
	prompt_label.position.y=521 if touch_active else 594
	if radar!=null:
		radar.position.y=305 if touch_active else 495
		radar.set_player_position(player.position)
		radar.modulate.a=radar.opacity_for(player.position-camera.position+Vector2(W,H)*.5)
	if signal_label!=null:
		signal_label.visible=mode=="play" and signal_time>0 and not signal_label.text.is_empty()
		signal_label.modulate.a=minf(1,signal_time)
	title_label.text=String(biome.get("short",biome["name"]))+"  /  "+room_id+" · "+room["name"]
	title_label.add_theme_color_override("font_color",accent.lightened(.23))
	hpbar.max_value=run.max_health
	hpbar.value=player.health
	enbar.value=player.energy
	info_label.text="%d/%d PV  •  %d ÉNERGIE   •  %d MISSILES   •  %d/5 MODULES" % [player.health,run.max_health,int(player.energy),player.missile_charge if run.has("missiles") else 0,run.powers.size()]
	objective=Guide.current(world,run,room_id)
	mission_label.text=Guide.ACTS[objective["act"]]+"\n"+_mission()
	if radar!=null:
		radar.route_target=objective["position"] if guide_enabled else Vector2(INF,INF)
	if mode=="play" and objective_index!=int(objective["index"]):
		var previous:=objective_index
		objective_index=int(objective["index"])
		if previous<0:
			signal_label.text=Guide.TRANSMISSIONS[objective["act"]]
		else:
			signal_label.text=Guide.BEATS[objective_index]
		signal_time=13.0
	var boss:NereideEnemy=null
	for e: NereideEnemy in enemies:
		if e.boss and e.hp>0:
			boss=e
			break
	boss_label.visible=boss!=null and mode=="play"
	bossbar.visible=boss_label.visible
	if boss!=null:
		boss_label.text=boss.display_name+"   /   "+boss.boss_status()
		bossbar.max_value=boss.max_hp
		bossbar.value=boss.hp
	if mode!="play":
		prompt_label.text=""

func _mission() -> String:
	if objective.is_empty():
		return ""
	return Guide.description(objective,world) if guide_enabled else String(biome["name"])+" / Guidage désactivé"

func _show_toast(text: String,secs: float) -> void:
	toast_text=text
	toast_label.text=text
	toast_label.modulate.a=1.0
	toast_time=secs
	toast_label.visible=true

func _clear_overlay(next: String,title: String,kicker: String) -> void:
	mode=next
	if touch_controls!=null: touch_controls.set_active(false)
	for c: Node in overlay_box.get_children():
		overlay_box.remove_child(c)
		c.queue_free()
	overlay.visible=true
	screen_decor.configure(next,accent)
	var cinema:=next=="menu"
	overlay_shade.color=Color("#08131E7A" if cinema else "#08131ED8")
	overlay_panel.position=Vector2(72,100) if cinema else (Vector2(260,168) if next=="dead" else Vector2(260,105))
	overlay_panel.size=Vector2(655,548) if cinema else (Vector2(760,365) if next=="dead" else Vector2(760,510))
	overlay_box.custom_minimum_size=Vector2(598 if cinema else 710,0)
	overlay_box.add_theme_constant_override("separation",7 if cinema else 10)
	var dead:=next=="dead"
	var panel_style:=_style(Color("#211B24F2" if dead else ("#102632EE" if cinema else "#132935F2")),Color("#E5A06F" if dead else "#69B7B4"))
	panel_style.set_border_width(SIDE_LEFT,3)
	panel_style.shadow_color=Color("#000000A0")
	panel_style.shadow_size=14
	panel_style.content_margin_left=22
	panel_style.content_margin_right=22
	panel_style.content_margin_top=20
	panel_style.content_margin_bottom=16
	overlay_panel.add_theme_stylebox_override("panel",panel_style)
	var small:=_label(kicker,14,Color("#E7A47D" if dead else "#87DED6"))
	overlay_box.add_child(small)
	var big:=_label(title,46 if cinema else 39,Color("#F4EBD8"))
	big.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	overlay_box.add_child(big)
	var sep:=HSeparator.new()
	overlay_box.add_child(sep)

func _paragraph(text: String,size: int=20) -> void:
	var l:=_label(text,size,Color("#D7E5E3"))
	l.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	overlay_box.add_child(l)

func _button(text: String,fn: Callable,disabled: bool=false) -> void:
	var b:=Button.new()
	b.text=text
	b.disabled=disabled
	b.custom_minimum_size=Vector2(0,40 if mode=="menu" else 46)
	b.alignment=HORIZONTAL_ALIGNMENT_LEFT
	b.size_flags_horizontal=Control.SIZE_EXPAND_FILL
	b.add_theme_font_size_override("font_size",19)
	var normal:=_style(Color("#33242B" if mode=="dead" else "#173742"),Color("#A56C58" if mode=="dead" else "#426C7A"))
	normal.set_border_width(SIDE_LEFT,3)
	b.add_theme_stylebox_override("normal",normal)
	b.add_theme_stylebox_override("hover",_style(Color("#245567"),Color("#83E4D6")))
	b.add_theme_stylebox_override("focus",_style(Color("#1C4657"),Color("#ACFFF1")))
	b.pressed.connect(fn)
	var first_enabled:=true
	for c:Node in overlay_box.get_children():
		if c is Button and not c.disabled: first_enabled=false
	overlay_box.add_child(b)
	if first_enabled and not disabled: b.grab_focus()

func _set_play() -> void:
	mode="play"
	overlay.visible=false
	_update_hud()

func _show_menu() -> void:
	_clear_overlay("menu","O R P H E U S","NÉRÉIDE-7    //    LOST SIGNAL    //    V2.3 / CAMPAGNE")
	_paragraph("Un SOS reçu avant la catastrophe. Un équipage disparu.\nVous êtes Orpheus, envoyé sur Néréide-7 pour retrouver la source du signal.",21)
	_button("01   /   Nouvelle mission",_new_run)
	_button("02   /   Continuer la mission",_continue_run,not FileAccess.file_exists(save_path))
	_button("03   /   Commandes et systèmes",_show_controls)
	_button("Audio : coupé" if audio_muted else "Audio : actif",_toggle_audio)
	_button("Décors : enrichis" if scene_details else "Décors : essentiels",_toggle_details)
	_button(_touch_label(),_toggle_touch)
	if not OS.has_feature("web"):
		_button("Quitter",func(): get_tree().quit())

func _touch_label()->String:
	return ["Tactile : automatique","Tactile : activé","Tactile : désactivé"][touch_mode]

func _toggle_touch()->void:
	touch_mode=(touch_mode+1)%3
	if mode=="menu":_show_menu()
	elif mode=="pause":_show_pause()

func _touch_menu(action:String)->void:
	if mode!="play":return
	match action:
		"pause":_show_pause()
		"map":_show_map()
		"codex":_show_codex()

func _toggle_details() -> void:
	scene_details=not scene_details
	if mode=="menu": _show_menu()
	elif mode=="pause": _show_pause()

func _command_row(parent:VBoxContainer,keys:String, action:String) -> void:
	var row:=VBoxContainer.new()
	row.add_theme_constant_override("separation",1)
	var col:=_label(keys,15,Color("#91EBDC"))
	row.add_child(col)
	var desc:=_label(action,16)
	desc.autowrap_mode=TextServer.AUTOWRAP_WORD_SMART
	row.add_child(desc)
	parent.add_child(row)

func _show_controls() -> void:
	controls_return="pause" if mode=="pause" else "menu"
	_clear_overlay("controls","Commandes clavier","MANUEL DE L'ARMURE / AZERTY + QWERTY")
	overlay_panel.position=Vector2(112,62)
	overlay_panel.size=Vector2(1056,594)
	overlay_box.custom_minimum_size.x=980
	_button("Retour au menu précédent",_return_from_controls)
	var grid:=HBoxContainer.new()
	grid.add_theme_constant_override("separation",40)
	overlay_box.add_child(grid)
	var left:=VBoxContainer.new()
	var right:=VBoxContainer.new()
	for column:VBoxContainer in [left,right]:
		column.size_flags_horizontal=Control.SIZE_EXPAND_FILL
		column.add_theme_constant_override("separation",7)
		grid.add_child(column)
	var entries:Array=[
		["Q / D · A / D · flèches","Se déplacer"],
		["ESPACE","Saut / double saut après déblocage"],
		["MAJ","Courir"],
		["F / J","Tirer au plasma"],
		["Z / S · haut / bas","Viser / monter et descendre une échelle"],
		["E","Interagir, ouvrir, sauvegarder"],
		["CTRL / K","Dash d'esquive"],
		["M","Morphose (une fois acquise)"],
		["R","Projectile lourd (débloqué)"],
		["C (maintenir)","Charger puis relâcher le plasma"],
		["G (maintenir)","Filin magnétique (débloqué)"],
		["TAB","Atlas et itinéraire"],
		["I","Archives"],
		["V / ÉCHAP","Audio / pause"]]
	for n in range(entries.size()):
		_command_row(left if n<7 else right,entries[n][0],entries[n][1])
	_paragraph("TACTILE : choisissez le mode dans le menu. Tournez le téléphone en paysage. Deux pouces : croix à gauche, actions à droite. Les pouvoirs non acquis restent grisés.",15)
	_paragraph("MANETTE : stick gauche / croix, A saut, X tir, Y interaction, B dash, LB morphose, RB projectile lourd, clic stick droit charge, clic stick gauche grappin, Start pause, Back carte.",15)

func _return_from_controls() -> void:
	if controls_return=="pause":_show_pause()
	else:_show_menu()

func _show_journal() -> void:
	_clear_overlay("journal","Journal de mission","DOSSIER ORPHEUS / TRANSMISSIONS")
	_button("Retour mission",_set_play)
	var current:=Guide.current(world,run,room_id)
	for n in range(int(current["act"])+1):
		_paragraph(Guide.ACTS[n],20)
		_paragraph(Guide.TRANSMISSIONS[n],17)
	_paragraph("TRANSMISSIONS REÇUES",18)
	for n in range(int(current["index"])+1):
		_paragraph(Guide.BEATS[n],16)
	_paragraph("DOSSIER DU SECTEUR",18)
	_paragraph(EnvironmentalStory.zone_report(world,run,room["biome"]),16)
	_paragraph("OBJECTIF ACTUEL",18)
	_paragraph(Guide.description(current,world),18)
	_paragraph("Les archives consultées contiennent les preuves de cette expédition. Les voies secondaires et les réserves sont libres à explorer.",16)
	_button("Retour mission",_set_play)

func _toggle_guide() -> void:
	guide_enabled=not guide_enabled
	_show_pause()

func _show_pause() -> void:
	_clear_overlay("pause","Mission suspendue","RELAIS ARGOS  /  LIAISON MAINTENUE")
	_paragraph(room_id+"  •  "+room["name"]+"   /   "+str(player.health)+" PV",18)
	_paragraph(Guide.description(Guide.current(world,run,room_id),world),17)
	_button("Reprendre l'exploration",_set_play)
	_button("Commandes clavier et manette",_show_controls)
	_button("Carte des secteurs",_show_map)
	_button("Archives collectées",_show_codex)
	_button("Journal de mission",_show_journal)
	_button("Guidage : actif" if guide_enabled else "Guidage : désactivé",_toggle_guide)
	_button("Décors : enrichis" if scene_details else "Décors : essentiels",_toggle_details)
	_button(_touch_label(),_toggle_touch)
	_button("Retour au menu (dernière sauvegarde)",_show_menu)

func _show_death() -> void:
	_clear_overlay("dead","SIGNAL PERDU","GAME OVER  /  ARMURE HORS SERVICE")
	_paragraph("Le relais conserve les traces de votre dernière synchronisation. Les modules acquis et les archives sauvegardées vous attendent.")
	_button("Revenir au checkpoint",_continue_run)
	_button("Menu principal",_show_menu)

func _show_archive(item: Dictionary) -> void:
	_clear_overlay("archive",item["title"],"ARCHIVE  /  "+item["author"])
	_paragraph(item["body"],23)
	_button("Fermer l'archive",_set_play)

func _show_codex() -> void:
	_clear_overlay("codex","Archives du Réseau","%d FRAGMENTS COLLECTÉS"%run.archives.size())
	_button("Retour mission",_set_play)
	if run.archives.is_empty():
		_paragraph("Aucune archive collectée. Les bornes lumineuses se consultent avec E.")
	for rid: String in world["rooms"]:
		for item: Dictionary in world["rooms"][rid].get("archives",[]):
			if run.archives.has(item["id"]):
				_paragraph(item["title"]+" — "+item["author"],18)
				_paragraph(item["body"],16)
	_button("Retour mission",_set_play)

func _show_map() -> void:
	_clear_overlay("map","Atlas de Néréide-7","%d / %d SALLES DÉCOUVERTES"%[run.visited.size(),world["rooms"].size()])
	_button("Retour mission",_set_play)
	var map_view:=WorldMapView.new()
	map_view.setup(world,run,room_id)
	map_view.highlighted_route=Guide.current(world,run,room_id)["route"] if guide_enabled else []
	var route_info:=Guide.current(world,run,room_id)
	_paragraph(Guide.description(route_info,world),17)
	if guide_enabled and route_info["route"].size()>1:
		_paragraph("ITINÉRAIRE : "+"  >  ".join(PackedStringArray(route_info["route"])),15)
	overlay_box.add_child(map_view)
	var module_names: Dictionary = {"double_jump":"Double saut","morph":"Morphose","ice_armor":"Armure cryo","wall_break":"Brise-paroi","grapple":"Filin magnétique"}
	var labels:=PackedStringArray()
	for flag: String in run.powers:
		labels.append(module_names.get(flag,flag))
	_paragraph("Modules : "+(", ".join(labels) if not labels.is_empty() else "Aucun")+"   /   Terminaux : "+str(run.terminals.size())+" sur "+str(world["terminals"].size()),14)
	_button("Retour mission",_set_play)

func _show_ending() -> void:
	_clear_overlay("ending","Le silence retrouvé","TRANSMISSION FINALE  /  ARGOS")
	_paragraph("Venn voulait maintenir une liaison permanente. Voss a tenté de la sectionner ; ARGOS a obéi au dernier protocole valide, MAINTENIR. Le Réseau gardait des empreintes d'expériences vécues — pas des personnes ressuscitées. L'avertissement répété était l'empreinte de Voss, piégée dans ce cycle.",21)
	_paragraph("Vous interrompez la boucle sans effacer les souvenirs. Vous ne ramenez pas les disparus : vous leur rendez une fin. ARGOS revient au silence, Néréide-7 répond une dernière fois, puis les échos s'apaisent.",21)
	_paragraph("%d archives • %d modules • %d salles découvertes"%[run.archives.size(),run.powers.size(),run.visited.size()],18)
	_button("Explorer les secrets restants",_set_play)
	_button("Menu principal",_show_menu)

func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("mute"):
		_toggle_audio()
		get_viewport().set_input_as_handled()
	elif event.is_action_pressed("pause"):
		if mode=="play":
			_show_pause()
		elif mode=="controls":
			_return_from_controls()
		elif mode in ["pause","map","codex","archive","ending","journal"]:
			_set_play()
		get_viewport().set_input_as_handled()
	elif event.is_action_pressed("map") and mode in ["play","map"]:
		if mode=="play":
			_show_map()
		else:
			_set_play()
		get_viewport().set_input_as_handled()
	elif event.is_action_pressed("codex") and mode in ["play","codex"]:
		if mode=="play":
			_show_codex()
		else:
			_set_play()
		get_viewport().set_input_as_handled()

# ----- original scene art / procedural fallback -----
func _draw() -> void:
	if world.is_empty() or room.is_empty():
		return
	draw_rect(Rect2(0,0,world_size.x,world_size.y),darkness)
	var view_origin:=camera.position-Vector2(W,H)/2.0
	if background!=null:
		var size:=background.get_size()
		# Reserve enough overscan for 10% parallax displacement across the
		# entire room, including a long traversal or vertical shaft.
		var travel:=Vector2(maxf(0.0,world_size.x-W),maxf(0.0,world_size.y-H))
		var scale_factor:=maxf((W+140+travel.x*.20)/size.x,(H+100+travel.y*.20)/size.y)
		var target:=size*scale_factor
		var parallax:=view_origin*.90
		draw_texture_rect(background,Rect2(parallax+(Vector2(W,H)-target)/2.0,target),false)
		draw_rect(Rect2(0,0,world_size.x,world_size.y),Color(0.02,0.06,0.10,.30))
	else:
		_draw_fallback()
	if scene_details: scene_depth.draw_mid(self,view_origin,world_clock)
	# Controlled bottom shadow rail and ground. Geometry is separate from background.
	for rect: Rect2 in solids:
		if not WorldData.tunnel_roofs(room).has(rect): _draw_terrain(rect)
	_draw_tunnels()
	_draw_architecture()
	if scene_details: _draw_environmental_mark()
	_draw_hazards()
	_draw_traversal()
	for obj: Dictionary in _objects():
		_draw_object(obj)
	for p: Dictionary in projectiles:
		var pos: Vector2=p["pos"]
		var prev: Vector2=p["prev"]
		var c: Color=p["color"]
		var r: float=p["r"]
		draw_line(prev,pos,Color(c,.45),r*2.5,true)
		draw_circle(pos,r*2.1,Color(c,.12))
		draw_circle(pos,r,c)
		draw_circle(pos,r*.5,Color("#F5FFF1"))
	for p: Dictionary in particles:
		var alpha: float=float(p["life"])/float(p["max"])
		draw_circle(p["pos"],p["size"],Color(p["color"],alpha))
	for i in range(28):
		var x:=fmod(float(i)*97.1+world_clock*(5.0+float(i%3)*3.0),world_size.x)
		var y:=fmod(float(i)*143.3+sin(world_clock*.4+i)*32.0,world_size.y-80)
		draw_circle(Vector2(x,y),1.0+float(i%3)*.65,Color(accent,.13))
	if scene_details: scene_depth.draw_foreground(self,view_origin,world_clock)
	if mode=="play" and guide_enabled and not objective.is_empty():
		var target:Vector2=objective.get("position",Vector2(INF,INF))
		if target.is_finite():
			var pos:=target-Vector2(0,100)
			var safe:=Rect2(view_origin+Vector2(220,210),Vector2(W-440,H-340))
			var marker:=pos.clamp(safe.position,safe.end)
			if not safe.has_point(pos):
				var dir:Vector2=(pos-marker).normalized()
				var tip:=marker+dir*11
				draw_colored_polygon(PackedVector2Array([tip,marker-dir*7+dir.orthogonal()*7,marker-dir*7-dir.orthogonal()*7]),Color("#F9D58A"))
				draw_string(font,marker+Vector2(-42,-15),"%d m" % int(player.position.distance_to(target)/32),HORIZONTAL_ALIGNMENT_LEFT,-1,15,Color("#F9D58A"))
			elif objective.get("next","")=="":
				draw_arc(marker,13+sin(world_clock*4)*2,0,TAU,32,Color("#F9D58A"),2,true)
	if screen_flash>0:
		draw_rect(Rect2(0,0,world_size.x,world_size.y),Color(accent,screen_flash*.5))

func _draw_tunnels() -> void:
	for path:Rect2 in WorldData.tunnel_rects(room):
		var roof:=Rect2(path.position.x,0,path.size.x,path.position.y)
		draw_rect(roof,terrain.darkened(.56))
		if terrain_texture!=null:draw_texture_rect(terrain_texture,roof,true,Color(1,1,1,.46))
		draw_rect(roof,accent.darkened(.48),false,3)
		for y in range(24,int(path.position.y)-36,64):
			draw_line(Vector2(path.position.x+7,y),Vector2(path.end.x-7,y+16),Color(accent,.24),2,true)
		draw_rect(path,Color("#07161EE0"))
		draw_line(path.position,Vector2(path.end.x,path.position.y),accent,3,true)
		draw_line(Vector2(path.position.x,path.end.y-1),Vector2(path.end.x,path.end.y-1),accent.darkened(.2),2,true)
		for x in range(int(path.position.x)+10,int(path.end.x)-5,26):
			draw_line(Vector2(x,path.position.y+7),Vector2(x,path.end.y-3),Color(accent,.18),2,true)
		for x:float in [path.position.x,path.end.x]:
			draw_circle(Vector2(x,path.position.y+14),6,Color(accent,.60))
			draw_string(font,Vector2(x-30,path.position.y-10),"M · CONDUIT",HORIZONTAL_ALIGNMENT_LEFT,110,12,Color("#F9D58A"))

func _draw_environmental_mark() -> void:
	var mark:=EnvironmentalStory.mark(room_id)
	if mark.is_empty(): return
	var spawn:=WorldData.to_vec(room["spawn"])
	var p:=Vector2(clampf(spawn.x+125,60,world_size.x-310),clampf(spawn.y-145,85,world_size.y-100))
	var width:=font.get_string_size(mark,HORIZONTAL_ALIGNMENT_LEFT,-1,12).x+18
	draw_rect(Rect2(p,Vector2(width,27)),Color("#0B2029A8"))
	draw_line(p,p+Vector2(2,27),Color(accent,.70),2,true)
	draw_string(font,p+Vector2(9,18),mark,HORIZONTAL_ALIGNMENT_LEFT,-1,12,Color(accent,.83))

func _draw_traversal() -> void:
	for ladder:Array in room.get("ladders",[]):
		var x:=float(ladder[0]); var top:=float(ladder[1])-24; var bottom:=float(ladder[2])
		draw_rect(Rect2(x-18,top,36,bottom-top),Color(darkness,.75))
		for rail:float in [-15.0,15.0]:
			draw_line(Vector2(x+rail,top),Vector2(x+rail,bottom),terrain.lightened(.5),5,true)
			draw_line(Vector2(x+rail,top),Vector2(x+rail,bottom),Color(accent,.68),1.5,true)
		for y in range(int(top)+14,int(bottom),18):
			draw_line(Vector2(x-12,y),Vector2(x+12,y),terrain.lightened(.48),4,true)
			draw_line(Vector2(x-12,y-2),Vector2(x+12,y-2),Color(accent,.46),1,true)
		draw_string(font,Vector2(x-18,top-5),"Z/S",HORIZONTAL_ALIGNMENT_LEFT,44,13,Color(accent,.93))
	for raw:Array in room.get("grapple_anchors",[]):
		var p:=WorldData.to_vec(raw)
		var c:=Color("#F6CB82") if run.has("grapple") else Color("#728C91")
		var selected:bool=player.grapple_active and player.grapple_anchor==p
		draw_circle(p,21+sin(world_clock*3)*3,Color(c,.13 if not selected else .5))
		draw_circle(p,11,Color("#10242F"))
		draw_arc(p,10,0,TAU,24,c,3,true)
		draw_line(p+Vector2(-5,0),p+Vector2(5,0),c,2,true)
		draw_string(font,p+Vector2(-6,-18),"G" if run.has("grapple") else "×",HORIZONTAL_ALIGNMENT_LEFT,22,12,c)

func _draw_fallback() -> void:
	var bio: String=room["biome"]
	for i in range(ceili(world_size.y/90.0)):
		var y:=float(i)*90
		draw_rect(Rect2(0,y,world_size.x,90),darkness.lightened(float(i)*.016))
	for i in range(ceili(world_size.x/136.0)+1):
		var x:=float(i)*136-30
		var h:=250+float((i*71)%180)
		if bio=="arrival":
			draw_rect(Rect2(x+23,175,96,floor_y-175),darkness.lightened(.08))
			draw_rect(Rect2(x+30,192,3,floor_y-200),accent.darkened(.68))
			draw_rect(Rect2(x+38,260,55,3),accent.darkened(.48))
		elif bio=="organic":
			draw_colored_polygon(PackedVector2Array([Vector2(x,floor_y),Vector2(x+35,floor_y-h),Vector2(x+105,floor_y-h-44),Vector2(x+116,floor_y)]),darkness.lightened(.07))
			draw_line(Vector2(x+43,floor_y),Vector2(x+74,floor_y-h),accent.darkened(.7),6,true)
		elif bio=="cryo":
			draw_colored_polygon(PackedVector2Array([Vector2(x,floor_y),Vector2(x+50,floor_y-h),Vector2(x+113,floor_y)]),darkness.lightened(.12))
			draw_line(Vector2(x+50,floor_y-h),Vector2(x+78,floor_y-55),accent.darkened(.69),2,true)
		else:
			draw_circle(Vector2(x+58,370+sin(float(i))*70),55.0,Color(accent,.07))
			draw_arc(Vector2(x+58,370+sin(float(i))*70),51.0,0,TAU,18,accent.darkened(.62),2,true)
	draw_rect(Rect2(0,0,world_size.x,145),Color(0.02,0.04,0.07,.23))
	draw_rect(Rect2(0,floor_y-70,world_size.x,70),Color(0.02,0.04,0.07,.21))

func _draw_terrain(rect: Rect2) -> void:
	var bio:String=room["biome"]
	var x0:=rect.position.x
	var y0:=rect.position.y
	var y1:=rect.end.y
	# Decorative supports are deliberately darker than collidable tops.
	if y0<floor_y-35 and rect.size.x>40:
		var support_color:=terrain.darkened(.45)
		for fraction:float in [.22,.78]:
			var x:=x0+rect.size.x*fraction
			var depth:=minf(40.0,floor_y-y1-3.0)
			if depth>8:
				if bio=="arrival":
					draw_colored_polygon(PackedVector2Array([Vector2(x-14,y1-1),Vector2(x+18,y1-1),Vector2(x+7,y1+depth),Vector2(x-4,y1+depth)]),support_color)
					draw_line(Vector2(x-10,y1),Vector2(x+5,y1+depth-2),terrain.darkened(.2),2,true)
				elif bio=="organic":
					draw_line(Vector2(x,y1-1),Vector2(x+10,y1+depth*.75),support_color,7,true)
					draw_line(Vector2(x,y1+9),Vector2(x-17,y1+depth),support_color,4,true)
				elif bio=="cryo":
					draw_colored_polygon(PackedVector2Array([Vector2(x-11,y1),Vector2(x+14,y1),Vector2(x+3,y1+depth)]),support_color)
				else:
					draw_line(Vector2(x-12,y1),Vector2(x+5,y1+depth*.5),support_color,5,true)
					draw_line(Vector2(x+5,y1+depth*.5),Vector2(x+5,y1+depth),support_color,5,true)
	draw_rect(rect,terrain.darkened(.38))
	draw_rect(Rect2(x0,y0,rect.size.x,minf(11,rect.size.y)),terrain)
	# Geometry's top edge is precise; the detailing sits inside collision.
	draw_line(Vector2(x0,y0+.7),Vector2(rect.end.x,y0+.7),accent.lightened(.10),2,true)
	draw_line(Vector2(x0+2,y0+7),Vector2(rect.end.x-2,y0+7),terrain.lightened(.2),1,true)
	if terrain_texture!=null and rect.size.y>9:
		draw_texture_rect(terrain_texture,Rect2(x0,y0+9,rect.size.x,rect.size.y-9),true,Color(1,1,1,.84))
		if rect.size.y>24:
			draw_line(Vector2(x0,y1-2),Vector2(rect.end.x,y1-2),darkness.lightened(.15),2)
		return
	var columns:=ceili(rect.size.x/58.0)
	for i in range(columns):
		var x:=x0+float(i)*58+8
		if x+22>rect.end.x:
			continue
		var h:=minf(rect.size.y-12,32)
		if bio=="arrival":
			draw_colored_polygon(PackedVector2Array([Vector2(x,y0+11),Vector2(x+36,y0+11),Vector2(x+40,y0+17),Vector2(x+31,y0+11+h),Vector2(x,y0+11+h)]),terrain.darkened(.08))
			draw_line(Vector2(x,y0+12),Vector2(x,y0+11+h),terrain.lightened(.08),1)
			draw_circle(Vector2(x+5,y0+15),1.7,accent.darkened(.32))
		elif bio=="organic":
			var end:=Vector2(x+22,minf(y1-2,y0+21))
			draw_line(Vector2(x,y0+8),end,accent.darkened(.58),2,true)
			draw_line(end,Vector2(x+40,minf(y1-2,y0+13)),terrain.lightened(.24),2,true)
			draw_circle(end,2.4,accent.darkened(.15))
		elif bio=="cryo":
			draw_colored_polygon(PackedVector2Array([Vector2(x,y0+9),Vector2(x+21,y0+10+h),Vector2(x+40,y0+9)]),terrain.lightened(.12))
			draw_line(Vector2(x+21,y0+10+h),Vector2(x+27,y0+10),Color(accent,.4),1,true)
		else:
			draw_line(Vector2(x,y0+10),Vector2(x+14,minf(y1-2,y0+18)),accent.darkened(.44),2,true)
			draw_line(Vector2(x+14,minf(y1-2,y0+18)),Vector2(x+38,minf(y1-2,y0+18)),accent.darkened(.44),2,true)
			draw_circle(Vector2(x+38,minf(y1-2,y0+18)),2.0,accent)
	if rect.size.y>24:
		draw_line(Vector2(x0,y1-2),Vector2(rect.end.x,y1-2),darkness.lightened(.15),2)

func _draw_hazards() -> void:
	# Pits have a visible lower warning band; floor collision comes from segments.
	if room.has("floor_segments"):
		draw_line(Vector2(0,world_size.y-4),Vector2(world_size.x,world_size.y-4),Color("#C36F55"),3,true)
	for hazard: Dictionary in room.get("hazards",[]):
		var raw:Array=hazard["rect"]
		var area:=Rect2(float(raw[0]),float(raw[1]),float(raw[2]),float(raw[3]))
		var kind:String=hazard["kind"]
		var colors:Dictionary={"steam":Color("#F2B46D"),"cold":Color("#84CAF4"),"spores":Color("#ACDD6F"),"water":Color("#5CB8C9"),"pulse":Color("#EF8FB1")}
		var c:Color=colors.get(kind,accent)
		var pulse:float=.36+.23*sin(world_clock*3.0)
		if not _hazard_active(hazard):
			pulse=.09
		draw_rect(area,Color(c,pulse*.35))
		draw_line(area.position,Vector2(area.end.x,area.position.y),Color(c,pulse),2,true)
		var count:=maxi(3,int(area.size.x/20))
		for i in range(count):
			var x:=area.position.x+fmod(i*37.0+world_clock*13,area.size.x)
			var y:=area.end.y-fmod(float(i)*29.0+world_clock*18.0,area.size.y)
			draw_circle(Vector2(x,y),2.0+float(i%2),Color(c,pulse))

func _draw_architecture() -> void:
	var bio: String=room["biome"]
	for x in [32.0,world_size.x-32.0]:
		draw_rect(Rect2(x-8,160,16,floor_y-160),Color(darkness,.82))
		draw_line(Vector2(x,165),Vector2(x,floor_y-10),accent.darkened(.42),2)
	if bio=="arrival" or bio=="cryo":
		draw_line(Vector2(50,285),Vector2(world_size.x-50,285),Color(accent,.16),2)
		for x in range(110,int(world_size.x)-80,155):
			draw_rect(Rect2(x,281,24,8),accent.darkened(.37))
	elif bio=="organic":
		for i in range(ceili(world_size.x/125.0)):
			var x:=130.0+i*125
			draw_arc(Vector2(x,floor_y-32),32+float(i%3)*7,PI,TAU,13,Color(accent,.28),2,true)
	else:
		var center:=world_size/2.0
		draw_arc(center,170,0,TAU,48,Color(accent,.20),2,true)
		draw_arc(center,185,world_clock*.12,world_clock*.12+TAU*.62,48,Color(accent,.27),2,true)

func _icon(name: String) -> Texture2D:
	if not icon_cache.has(name):
		var path:="res://assets/ui/"+name+".svg"
		icon_cache[name]=load(path) as Texture2D if ResourceLoader.exists(path) else null
	return icon_cache[name] as Texture2D

func _draw_object(obj: Dictionary) -> void:
	var p: Vector2=obj["pos"]
	var item: Dictionary=obj["item"]
	var kind: String=obj["kind"]
	if kind=="doors":
		# An unexplained secret looks like a material seam, not a labelled portal.
		if not WorldData.door_clue_known(item,run):
			var seam:=Rect2(p.x-27,p.y-78,54,96)
			draw_rect(seam,terrain.darkened(.32))
			if terrain_texture!=null:draw_texture_rect(terrain_texture,seam,true,Color(1,1,1,.75))
			draw_rect(seam,Color(accent,.24),false,2)
			draw_line(p+Vector2(-12,-63),p+Vector2(12,-56),Color(accent,.48),2,true)
			draw_line(p+Vector2(12,-56),p+Vector2(-8,-28),Color(accent,.32),2,true)
			draw_circle(p+Vector2(13,-15),2+sin(world_clock*2)*.6,Color(accent,.65))
			return
		var locked:=not WorldData.door_is_unlocked(item,run)
		var secret:=bool(item.get("secret",false))
		var c:=Color("#EAA16D") if locked else accent
		var h:=94.0
		var t:=p.y-h+18
		var door_shape:=PackedVector2Array([Vector2(p.x-30,p.y+22),Vector2(p.x-30,t+18),Vector2(p.x-18,t),Vector2(p.x+18,t),Vector2(p.x+30,t+18),Vector2(p.x+30,p.y+22)])
		draw_colored_polygon(door_shape,Color("#101C28"))
		draw_polyline(PackedVector2Array([door_shape[0],door_shape[1],door_shape[2],door_shape[3],door_shape[4],door_shape[5]]),c.darkened(.15),4,true)
		draw_line(Vector2(p.x-23,t+25),Vector2(p.x-23,p.y+14),Color(c,.35),2,true)
		draw_line(Vector2(p.x+23,t+25),Vector2(p.x+23,p.y+14),Color(c,.35),2,true)
		if locked:
			draw_line(Vector2(p.x-17,t+34),Vector2(p.x+17,p.y-4),c.darkened(.45),3,true)
			draw_line(Vector2(p.x+17,t+34),Vector2(p.x-17,p.y-4),c.darkened(.45),3,true)
		else:
			var sweep:=fmod(world_clock*29,h-15)
			draw_line(Vector2(p.x-19,t+sweep+8),Vector2(p.x+19,t+sweep+8),Color(c,.30),2,true)
		draw_rect(Rect2(p.x-7,p.y-10,14,7),c)
		var highlighted:bool=guide_enabled and objective.get("next","")==item.get("to","") and not locked
		if highlighted:
			draw_arc(p+Vector2(0,-h-14),12+sin(world_clock*4)*2,0,TAU,32,Color("#F9D58A"),2,true)
			draw_colored_polygon(PackedVector2Array([p+Vector2(-7,-h-19),p+Vector2(7,-h-19),p+Vector2(0,-h-6)]),Color("#F9D58A"))
		var caption: String="DÉCODÉ" if secret and not run.visited.has(item.get("to","")) else ("VERROU" if locked else ("OBJECTIF" if highlighted else "ACCÈS"))
		if not secret or WorldData.door_clue_known(item,run):
			var dest:String=String(item["to"])+" · "+String(item["label"])
			draw_string(font,p+Vector2(-70,-h-28),dest,HORIZONTAL_ALIGNMENT_LEFT,185,12,Color("#F9D58A") if highlighted else c)
		draw_string(font,p+Vector2(-30,-h+12),caption,HORIZONTAL_ALIGNMENT_LEFT,80,11,c)
		return
	var color:=accent
	var icon_name: String=""
	match kind:
		"keys":
			color=Color("#FFD073")
			icon_name="key"
		"terminals":
			color=Color("#A5F1CF") if run.has(world["terminals"][item["id"]]["unlock"]) else Color("#F3BF6F")
			icon_name="terminal"
		"archives":
			color=Color("#AFC8F0") if not run.archives.has(item["id"]) else Color("#718B99")
			icon_name="archive"
		"checkpoint":
			color=Color("#8DF4C5")
			icon_name="checkpoint"
		"upgrades":
			color=Color("#F2BAEA")
			icon_name="plasma"
	var center:=p+Vector2(0,-20)
	draw_circle(center,23+sin(world_clock*3.0)*3,Color(color,.09))
	draw_rect(Rect2(p.x-15,p.y-3,30,12),darkness.lightened(.14))
	draw_rect(Rect2(p.x-13,p.y-37,26,34),color.darkened(.65))
	draw_rect(Rect2(p.x-13,p.y-37,26,34),color,false,2)
	var tx:=_icon(icon_name)
	if tx!=null:
		draw_texture_rect(tx,Rect2(center-Vector2.ONE*13,Vector2.ONE*26),false,color)
	else:
		draw_circle(center,6,color)
