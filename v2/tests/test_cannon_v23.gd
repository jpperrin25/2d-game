extends SceneTree
# Exercise real projectiles from input, with isolated save. Also verify the pose's
# muzzle and flash coordinates use the same local transform in every direction.
const TEST_SAVE := "user://orpheus-v23-cannon-test.json"
var game: Node2D
var checks := 0
var failures := 0

func _initialize() -> void:
	call_deferred("_run")

func expect(ok: bool, label: String) -> void:
	checks+=1
	if not ok:
		failures+=1
		printerr("FAIL: "+label)
	else:
		print("PASS: "+label)

func frames(count: int) -> void:
	for i in range(count):
		await physics_frame
		await process_frame

func shot_case(label: String, direction: Vector2, facing: float, action: String) -> void:
	game.projectiles.clear()
	game.player.face=facing
	game.player.fire_timer=0
	if direction==Vector2.UP:
		Input.action_press("aim_up")
	elif direction==Vector2.DOWN:
		Input.action_press("aim_down")
	Input.action_press(action)
	await frames(1)
	Input.action_release(action)
	Input.action_release("aim_up")
	Input.action_release("aim_down")
	var actual: Dictionary={}
	for p: Dictionary in game.projectiles:
		if not p["enemy"]:
			actual=p
			break
	expect(not actual.is_empty(),label+" emits projectile through actual input")
	if not actual.is_empty():
		expect(actual["vel"].normalized().is_equal_approx(direction),label+" travels in visual aim direction")
		var muzzle: Vector2=game.player.position+game.player.cannon_muzzle_offset()
		expect(actual["prev"].distance_to(muzzle)<.1,label+" projectile starts at visible muzzle")
		expect(game.player.fire_pose_time>0 and game.player.muzzle_flash_time>0,label+" firing pose and flash are activated")
		var pivot: Vector2=game.player.cannon_pivot_offset()
		expect((game.player.cannon_muzzle_offset()-pivot).normalized().dot(direction)>.999,label+" muzzle follows rotated cannon sprite")
	await frames(20)

func _run() -> void:
	game=load("res://scenes/main.tscn").instantiate()
	game.save_path=TEST_SAVE
	root.add_child(game)
	await process_frame
	game._new_run()
	game.player.reset_for_room(Vector2(400,638))
	await frames(20)
	game.player.invincible=10
	await shot_case("right",Vector2.RIGHT,1.0,"fire")
	await shot_case("left",Vector2.LEFT,-1.0,"fire")
	await shot_case("up",Vector2.UP,1.0,"fire")
	# Test airborne down aim in actual physics, not a synthetic projectile.
	game.player.reset_for_room(Vector2(400,300))
	await frames(2)
	await shot_case("airborne down",Vector2.DOWN,-1.0,"fire")
	expect(game.player.fire_pose_time<=0,"firing pose expires back to movement")
	game.player.reset_for_room(Vector2(400,638))
	await frames(18)
	game.run.terminals["missiles"]=true
	await shot_case("heavy",Vector2.RIGHT,1.0,"missile")
	game.run.terminals["charged_plasma"]=true
	game.projectiles.clear()
	game.player.face=-1
	Input.action_press("charge")
	await frames(45)
	expect(game.player.fire_pose_time>0,"charge maintains aimed pose")
	Input.action_release("charge")
	await frames(1)
	var charged: Dictionary={}
	for p: Dictionary in game.projectiles:
		if not p["enemy"]:
			charged=p
			break
	expect(not charged.is_empty() and charged["damage"]==24,"released charge uses actual plasma")
	if not charged.is_empty():
		expect(charged["prev"].distance_to(game.player.position+game.player.cannon_muzzle_offset())<.1,"charged plasma uses visual muzzle")
	game.run.powers["morph"]=true
	Input.action_press("morph")
	await frames(1)
	Input.action_release("morph")
	game.projectiles.clear()
	game.player.fire_timer=0
	Input.action_press("fire")
	await frames(2)
	Input.action_release("fire")
	expect(game.player.morphed and game.projectiles.is_empty(),"morphed player cannot display or fire cannon")
	expect(game.player.fire_pose_time<=0 and game.player.muzzle_flash_time<=0,"morph clears cannon effects")
	# Actual B02 roof and authored 32px corridor, no fake collider.
	game.run.bosses["kerak"]=true
	game.run.terminals["portals"]=true
	game._enter_room("B02","",Vector2(1080,638))
	game.player.invincible=10
	await frames(12)
	expect(game.player.morph_texture!=null,"original graphite/ivory morph atlas loaded")
	Input.action_press("morph")
	await frames(1)
	Input.action_release("morph")
	await frames(2)
	expect(game.player.morphed and game.player.shape.size==Vector2(28,22),"armoured ball retains actual compact collider")
	var starting_spin: float=game.player.morph_spin
	Input.action_press("move_right")
	await frames(13)
	Input.action_release("move_right")
	await frames(2)
	expect(game.player.position.x>1125 and game.player.position.x<1200,"ball enters actual B02 conduit")
	expect(not is_equal_approx(game.player.morph_spin,starting_spin),"sprite rolls according to distance moved")
	Input.action_press("morph")
	await frames(1)
	Input.action_release("morph")
	await frames(2)
	expect(game.player.morphed and "Plafond" in game.toast_text,"roof prevents stand and explains why")
	Input.action_press("move_right")
	await frames(30)
	Input.action_release("move_right")
	await frames(12)
	expect(game.player.position.x>1216,"ball clears B02 roof")
	var settled_spin:float=game.player.morph_spin
	await frames(8)
	expect(is_equal_approx(game.player.morph_spin,settled_spin),"ball stops rolling when stationary")
	Input.action_press("morph")
	await frames(1)
	Input.action_release("morph")
	await frames(2)
	expect(not game.player.morphed and game.player.shape.size==Vector2(30,48),"standing collider restored after exit")
	game.run.powers.erase("morph")
	Input.action_press("morph")
	await frames(1)
	Input.action_release("morph")
	expect(not game.player.morphed and "verrouillée" in game.toast_text,"locked morph gives clear feedback")
	# Integration with the new enemy grounding: a natural horizontal shot
	# from the visible cannon still hits a small ordinary enemy on its floor.
	for entry: Array in [["A01","sentinel"],["B01","mite"]]:
		game._enter_room(entry[0],"",Vector2.ZERO)
		await frames(2)
		var target_enemy: NereideEnemy=null
		for e: NereideEnemy in game.enemies:
			if e.kind==entry[1]:
				target_enemy=e
				break
		expect(target_enemy!=null,"live "+str(entry[1])+" encountered")
		if target_enemy==null:
			continue
		var point:=target_enemy.position
		game.player.reset_for_room(point-Vector2(145,1))
		game.player.invincible=10
		game.player.face=1
		await frames(8)
		var initial_hp:=target_enemy.hp
		game.player.fire_timer=0
		Input.action_press("fire")
		await frames(30)
		Input.action_release("fire")
		expect(target_enemy.hp<initial_hp,"standing cannon can hit actual grounded "+str(entry[1]))
	print("Cannon and morph v2.3: %d checks, %d failures"%[checks,failures])
	quit(1 if failures>0 else 0)
