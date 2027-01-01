extends SceneTree

# Ordinary enemy gameplay on the real campaign rooms with the real projectile
# queue. The player's personal save is never opened or changed by this test.
const DT := 1.0 / 60.0
const CASES: Dictionary = {
	"sentinel": ["A01", "pulse_burst"],
	"mite": ["B01", "needle_rush"],
	"glasswing": ["A05", "swoop"],
	"trench": ["B03", "split_spit"],
	"weaver": ["B04", "web_leap"],
	"warden": ["C01", "frost_fan_small"],
	"heart": ["D01", "resonance_pulse"]
}
var game: Node2D
var checks := 0
var failures := 0

func _initialize() -> void:
	call_deferred("_run")

func expect(ok: bool, label: String) -> void:
	checks += 1
	if ok:
		print("PASS: "+label)
	else:
		failures += 1
		printerr("FAIL: "+label)

func find_kind(kind: String, last := false) -> NereideEnemy:
	var result: NereideEnemy = null
	for e: NereideEnemy in game.enemies:
		if not e.boss and e.kind == kind:
			result = e
			if not last:
				break
	return result

func tick(e: NereideEnemy, seconds: float) -> void:
	for i in range(ceili(seconds/DT)):
		e.step(DT, game.player)

func seek(e: NereideEnemy, next: String, limit := 480) -> bool:
	for i in range(limit):
		if e.phase == next:
			return true
		e.step(DT, game.player)
	return false

func put_player(pos: Vector2) -> void:
	game.player.position = pos
	game.player.health = 100
	game.player.invincible = 0

func _run() -> void:
	game = load("res://scenes/main.tscn").instantiate()
	game.save_path = "user://orpheus-v23-ordinary-test.json"
	root.add_child(game)
	await process_frame
	game._new_run()
	game.set_physics_process(false)
	for kind: String in CASES:
		game._enter_room(CASES[kind][0], "", Vector2(100, 100))
		await physics_frame
		await process_frame
		var e := find_kind(kind)
		expect(e != null, kind+" exists in actual campaign room")
		if e == null:
			continue
		# Vertical distance matters as well as horizontal distance.
		put_player(Vector2(e.position.x, e.position.y-450))
		tick(e, 1.3)
		expect(e.phase == "patrol" and e.attack_count == 0, kind+" does not attack a distant player on another level")
		# Set a reachable player exactly within its range and allow detection.
		put_player(e.position+Vector2(-55, 24 if kind == "glasswing" else 0))
		expect(seek(e,"telegraph"), kind+" acknowledges nearby player")
		expect(e.pattern == CASES[kind][1], kind+" has its own attack identity")
		expect(e.phase_time >= .52, kind+" fair tell lasts >=520ms")
		var locked: Vector2 = e.target
		var shots: int = game.projectiles.size()
		put_player(e.position+Vector2(0, 24 if kind == "glasswing" else 0))
		tick(e, .18)
		expect(game.player.health == 100 and game.projectiles.size() == shots, kind+" warning does no contact damage or premature shots")
		expect(e.target == locked, kind+" avoids retargeting its announced attack")
		put_player(Vector2(game.world_size.x-45, 80))
		expect(seek(e,"attack"), kind+" real attack follows tell")
		var before: Vector2 = e.position
		tick(e, .22)
		match kind:
			"mite", "weaver", "glasswing":
				expect(e.position.distance_to(before)>10, kind+" makes announced motion")
			"heart":
				expect(e.warning_zones.size()>0, kind+" visible bounded damage region")
			_:
				expect(game.projectiles.size()>shots, kind+" emits real projectiles")
		expect(game.player.health == 100, kind+" a real dodge avoids the attack")
		if kind in ["mite","glasswing","weaver","heart"]:
			put_player(e.position+Vector2(0,24 if kind=="glasswing" else 0))
			tick(e,DT)
			expect(game.player.health<100,kind+" active contact or pulse does real damage")
			var remaining:int=game.player.health
			game.player.invincible=0
			tick(e,DT)
			expect(game.player.health==remaining,kind+" attack cannot damage twice per activation")
		expect(seek(e,"recovery"), kind+" leaves recovery after attack")
		if kind in ["sentinel","trench","warden"]:
			var count:=3 if kind=="warden" else 2
			expect(game.projectiles.size()-shots==count,kind+" correct distinct projectile salvo count")
		put_player(e.position+Vector2(0, 24 if kind == "glasswing" else 0))
		tick(e, .20)
		expect(game.player.health == 100, kind+" recovery is safe despite body overlap")
		var before_hp := e.hp
		e.take_hit(8)
		expect(e.hp == before_hp-8, kind+" ordinary enemies take full damage")
		# An actual hitbox and projectile destroy the entity.
		game.fire_player(e.hit_rect().get_center(), Vector2.RIGHT, e.hp*5, Color.WHITE, 4, 0)
		game._step_projectiles(0)
		expect(e.hp == 0 and not e.visible, kind+" dies and disappears on a real projectile")
		put_player(e.position)
		tick(e,.4)
		expect(game.player.health == 100, kind+" cannot hurt the player after death")
	# A ground patrol actually travels, but never falls through the real gaps.
	game._enter_room("A04","",Vector2(100,100))
	var mite:=find_kind("mite")
	var start: Vector2 = mite.position
	var min_x:=start.x
	var max_x:=start.x
	var grounded:=true
	for i in range(480):
		mite.step(DT,game.player)
		min_x=minf(min_x,mite.position.x)
		max_x=maxf(max_x,mite.position.x)
		if mite.position.x<1330+20 or mite.position.x>1860-20 or absf(mite.position.y-(game.floor_y-1))>2:
			grounded=false
	expect(max_x-min_x>45, "mite actually patrols its floor section")
	expect(grounded, "mite stays supported and avoids A04 floor gaps")
	# The weaver in the vertical shaft must stay on the authored high shelf.
	game._enter_room("B05","",Vector2(100,100))
	var weaver:=find_kind("weaver")
	var supported:=true
	for i in range(360):
		weaver.step(DT,game.player)
		if weaver.position.x<1040+20 or weaver.position.x>1245-20 or absf(weaver.position.y-509)>2:
			supported=false
	expect(supported,"B05 weaver patrols the real high platform rather than floating")
	# The B03 partition is impassable except for morph ball; a monster must
	# neither charge through it nor telegraph/shoot at a player on its other side.
	game._enter_room("B03","",Vector2(1810,game.floor_y-2))
	await physics_frame
	await process_frame
	var trench := find_kind("trench",true)
	put_player(Vector2(1790,game.floor_y-2))
	var in_own_segment:=true
	for i in range(240):
		trench.step(DT,game.player)
		if trench.hit_rect().end.x>1655:
			in_own_segment=false
	expect(trench.attack_count==0, "B03 trench does not fire through the morph partition")
	expect(in_own_segment, "B03 trench cannot penetrate the tunnel roof")
	print("Ordinary enemies V2.3: ",checks-failures,"/",checks," passed")
	quit(1 if failures>0 else 0)
