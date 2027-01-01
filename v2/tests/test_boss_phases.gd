extends SceneTree
# V2.2 boss regression: real room entities, real projectile queue and hitboxes.
var checks:=0
var failures:=0
var game: Node2D
const DT:=1.0/60
const ROOMS: Dictionary={"aeralith":"A02","kerak":"B02","iskra":"C02","basalte":"C03","echo":"D02"}
const FIRST: Dictionary={"aeralith":"dive","kerak":"pounce","iskra":"frost_fan","basalte":"shockwave","echo":"echo_fan"}
const SECOND: Dictionary={"aeralith":"wind_fan","kerak":"web_fan","iskra":"ice_columns","basalte":"fault_line","echo":"echo_columns"}
const THIRD: Dictionary={"aeralith":"crosswind","kerak":"lunge","iskra":"frost_lane","basalte":"crush_run","echo":"resonance_lane"}

func _initialize() -> void:
	call_deferred("_run")

func expect(condition: bool,label:String) -> void:
	checks+=1
	if not condition:
		failures+=1
		printerr("FAIL: "+label)
	else:
		print("PASS: "+label)

func find_boss(boss_id:String)->NereideEnemy:
	for enemy:NereideEnemy in game.enemies:
		if enemy.id==boss_id:
			return enemy
	return null

func advance(enemy:NereideEnemy,seconds:float)->void:
	for i in range(ceili(seconds/DT)):
		enemy.step(DT,game.player)

func seek(enemy:NereideEnemy,phase:String,limit:=420)->bool:
	for i in range(limit):
		if enemy.phase==phase:
			return true
		enemy.step(DT,game.player)
	return false

func _run()->void:
	game=load("res://scenes/main.tscn").instantiate()
	game.save_path="user://orpheus-v2-boss-test.json"
	root.add_child(game)
	await process_frame
	game._new_run()
	game.set_physics_process(false)
	for boss_id:String in ROOMS:
		game._enter_room(ROOMS[boss_id],"",Vector2(490,game.floor_y-2))
		var e:=find_boss(boss_id)
		expect(e!=null,boss_id+" real arena boss")
		if e==null: continue
		var api:bool=e.has_method("boss_tier") and e.has_method("boss_status")
		expect(api,boss_id+" multi-tier state/status implemented")
		expect(e.max_hp>=int(float(game.world["bosses"][boss_id]["hp"])*1.5),boss_id+" durable enough for phase cycles")
		if not api: continue
		game.player.invincible=0
		game.player.health=100
		game.player.position=e.position
		# Telegraph never applies contact damage, even at point blank.
		expect(seek(e,"telegraph"),boss_id+" begins telegraph")
		expect(e.get("pattern")==FIRST[boss_id],boss_id+" first unique attack")
		var warning_duration:float=e.phase_time
		var locked_target:Vector2=e.target
		expect(warning_duration>=.65,boss_id+" fair warning >=650ms")
		await process_frame
		var shots:int=game.projectiles.size()
		advance(e,warning_duration*.45)
		expect(game.player.health==100 and game.projectiles.size()==shots,boss_id+" warning is harmless")
		game.player.position=Vector2(game.world_size.x-140,game.world_size.y-60)
		advance(e,warning_duration*.20)
		expect(e.target==locked_target,boss_id+" warning target locked despite movement")
		expect(seek(e,"attack"),boss_id+" active attack follows warning")
		var before:=e.position
		advance(e,.24)
		expect(game.projectiles.size()>shots or e.position.distance_to(before)>9 or e.get("warning_zones").size()>0,boss_id+" actual projectile/motion/area attack")
		expect(seek(e,"recovery"),boss_id+" attack has recovery")
		expect(game.player.health==100,boss_id+" moving from the locked attack remains a counterplay")
		game.player.position=e.position
		game.player.invincible=0
		game.player.health=100
		advance(e,.3)
		expect(game.player.health==100,boss_id+" close recovery is safe")
		var old_hp:=e.hp
		e.take_hit(6)
		expect(e.hp==old_hp-6,boss_id+" full reward damage during recovery")
		# Damage crossing thresholds uses real take_hit and phase transitions.
		e.hp=floori(float(e.max_hp)*2.0/3.0)+1
		e.take_hit(3)
		expect(int(e.call("boss_tier"))==2 and e.phase=="transition",boss_id+" enters tier 2 with visible transition")
		game.player.position=Vector2(game.world_size.x*.5,game.world_size.y-60)
		game.player.health=100
		game.player.invincible=0
		advance(e,.25)
		expect(game.player.health==100,boss_id+" tier change has no damage")
		expect(seek(e,"telegraph"),boss_id+" tier 2 attack telegraphed")
		expect(e.get("pattern")==SECOND[boss_id],boss_id+" tier 2 starts unique evolved attack")
		if e.get("warning_zones").size()>0:
			var zones:Array=e.get("warning_zones")
			var is_targeted:=false
			for zone:Rect2 in zones:
				if zone.has_point(e.target-Vector2(0,24)): is_targeted=true
			expect(is_targeted,boss_id+" zone warning really targets the snapshotted player")
			# Find a genuinely safe player-sized rectangle elsewhere in the arena.
			var safe:=Vector2.ZERO
			for y:float in [game.floor_y-2,game.floor_y-180,game.floor_y-320]:
				for x:float in [100,320,640,960,game.world_size.x-100]:
					game.player.position=Vector2(x,y)
					var free:=true
					for z:Rect2 in zones:
						if z.intersects(game.player.hit_rect()): free=false
					if free:
						safe=game.player.position
						break
				if safe!=Vector2.ZERO:break
			expect(safe!=Vector2.ZERO,boss_id+" area always leaves an actual safe region")
			game.player.position=safe
			game.player.health=100
			game.player.invincible=0
			expect(seek(e,"attack"),boss_id+" area activates only after its tell")
			advance(e,.08)
			expect(game.player.health==100,boss_id+" safe region takes no area damage")
			var zone:Rect2=zones[0]
			game.player.position=zone.get_center()+Vector2(0,24)
			game.player.invincible=0
			advance(e,.08)
			expect(game.player.health<100,boss_id+" entering visible area causes real damage")
			var one_hit: int=game.player.health
			game.player.invincible=0
			advance(e,.09)
			expect(game.player.health==one_hit,boss_id+" area never damages twice in the same activation")
		e.hp=floori(float(e.max_hp)/3.0)+1
		e.take_hit(3)
		expect(int(e.call("boss_tier"))==3 and e.phase=="transition",boss_id+" enters tier 3")
		expect(seek(e,"telegraph"),boss_id+" tier 3 attack telegraphed")
		expect(e.get("pattern")==THIRD[boss_id],boss_id+" tier 3 starts distinctive final attack")
		var tier3_pattern:String=e.get("pattern")
		var third_zones:Array=e.get("warning_zones").duplicate(true)
		var third_start:Vector2=e.position
		var projectiles_before: int=game.projectiles.size()
		game.player.invincible=10
		if tier3_pattern in ["frost_lane","resonance_lane"]:
			expect(third_zones.size()==1 and third_zones[0].size.y<=76,boss_id+" final lane leaves vertical dodge room")
		await process_frame
		expect(seek(e,"attack"),boss_id+" final-tier attack really activates")
		advance(e,.60)
		await process_frame
		expect(game.projectiles.size()>projectiles_before or e.position.distance_to(third_start)>5 or not third_zones.is_empty(),boss_id+" evolved attack acts on world")
		if tier3_pattern=="crosswind":
			expect(game.projectiles.size()-projectiles_before==6,boss_id+" double rafale produces two real salvos")
		expect(seek(e,"telegraph"),boss_id+" final-tier cycle continues")
		expect(e.get("pattern")!=tier3_pattern,boss_id+" final phase alternates distinct attacks")
		# Real projectile reward system remains compatible: one huge test hit.
		var old_center:Vector2=e.hit_rect().get_center()
		game.fire_player(old_center,Vector2.RIGHT,e.hp*4,Color.WHITE,4,0)
		game._step_projectiles(0)
		expect(e.hp==0 and game.run.bosses.has(boss_id),boss_id+" real kill/progression preserved")
		expect(not e.visible,boss_id+" defeated boss disappears from the arena")
	game._enter_room("A01","",Vector2(175,638))
	var ordinary:NereideEnemy=null
	for candidate:NereideEnemy in game.enemies:
		if not candidate.boss:
			ordinary=candidate
			break
	expect(ordinary!=null,"ordinary enemy in real arena")
	if ordinary!=null:
		var old_center:Vector2=ordinary.hit_rect().get_center()
		game.fire_player(old_center,Vector2.RIGHT,ordinary.hp*3,Color.WHITE,4,0)
		game._step_projectiles(0)
		expect(ordinary.hp==0 and is_instance_valid(ordinary),"ordinary enemy dies without invalidating progression reference")
		expect(not ordinary.visible,"ordinary defeated sprite disappears immediately")
		game.player.position=ordinary.position
		game.player.health=100
		game.player.invincible=0
		advance(ordinary,.5)
		expect(game.player.health==100,"defeated ordinary enemy cannot deal contact damage")
	print("Boss phases: ",checks-failures,"/",checks," passed")
	quit(1 if failures>0 else 0)
