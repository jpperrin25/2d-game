extends SceneTree

# Encounter rewards are demonstrated by actual movement, collision sizes,
# damage mitigation and charged projectiles, not just renamed labels.
const DT:=1.0/60.0
var checks:=0
var failures:=0
var game:Node2D

func _initialize()->void:
	call_deferred("_run")

func expect(ok:bool,label:String)->void:
	checks+=1
	if ok:
		print("PASS: "+label)
	else:
		failures+=1
		printerr("FAIL: "+label)

func find_boss(id:String)->NereideEnemy:
	for room_id:String in game.world["rooms"]:
		if game.world["rooms"][room_id].get("boss","")==id:
			game._enter_room(room_id,"",Vector2(470,638))
			for e:NereideEnemy in game.enemies:
				if e.id==id:
					game.player.position=Vector2(470,game.floor_y-2)
					game.player.health=100
					game.player.invincible=10
					return e
	return null

func seek(e:NereideEnemy,next:String,limit:=480)->bool:
	for i in range(limit):
		if e.phase==next:
			return true
		e.step(DT,game.player)
	return false

func progress(e:NereideEnemy,t:float)->void:
	while e.phase=="attack" and e.attack_elapsed/e.attack_duration<t:
		e.step(DT,game.player)

func apex(e:NereideEnemy,t:float)->float:
	progress(e,t)
	var actual_t:=clampf(e.attack_elapsed/e.attack_duration,0,1)
	return e.attack_from.lerp(e.attack_to,actual_t).y-e.position.y

func final_tier(e:NereideEnemy)->void:
	e.hp=floori(float(e.max_hp)/3.0)+1
	e.take_hit(3)

func _run()->void:
	game=load("res://scenes/main.tscn").instantiate()
	game.save_path="user://orpheus-v23-boss-powers-test.json"
	root.add_child(game)
	await process_frame
	game._new_run()
	game.set_physics_process(false)
	var a:=find_boss("aeralith")
	expect(a!=null,"Aeralith encounter")
	if a!=null:
		expect(seek(a,"telegraph") and a.pattern=="dive","Aeralith dive announced")
		expect(seek(a,"attack"),"Aeralith begins real movement")
		var first:=apex(a,.22)
		var trough:=apex(a,.47)
		var second:=apex(a,.72)
		expect(first>42,"Aeralith first air impulse visibly lifts the boss")
		expect(trough<20,"Aeralith loses altitude between impulses")
		expect(second>50,"Aeralith re-launches from midair, foreshadowing double jump")
	var k:=find_boss("kerak")
	expect(k!=null,"Kérak encounter")
	if k!=null:
		var full_size:=k.hit_rect().size
		final_tier(k)
		expect(seek(k,"telegraph") and k.pattern=="lunge","Kérak final roll announced")
		expect(k.hit_rect().size.y<full_size.y*.70,"Kérak physically compresses before its rolling attack")
		expect(seek(k,"attack"),"Kérak begins rolling movement")
		var old:=k.position
		progress(k,.45)
		expect(k.position.distance_to(old)>12 and k.hit_rect().size.y<full_size.y*.70,"Kérak rolls in compressed form with a smaller body hitbox")
		expect(k.hit_rect().position.y>=k.position.y-50,"Kérak compact form stays low enough for a jump dodge")
		expect(seek(k,"recovery") and k.hit_rect().size==full_size,"Kérak unfolds in recovery")
	var i:=find_boss("iskra")
	expect(i!=null,"Iskra encounter")
	if i!=null:
		expect(seek(i,"telegraph"),"Iskra announces cryogenic attack")
		var before:=i.hp
		i.take_hit(20)
		var shielded:=before-i.hp
		expect(shielded>=3 and shielded<=8,"active cryogenic shell truly mitigates damage without invulnerability")
		expect(seek(i,"recovery"),"Iskra shell eventually opens")
		before=i.hp
		i.take_hit(20)
		expect(before-i.hp==20,"Iskra shell opening provides full-damage counterplay")
	var b:=find_boss("basalte")
	expect(b!=null,"Basalte encounter")
	if b!=null:
		final_tier(b)
		expect(seek(b,"telegraph") and b.pattern=="crush_run","Basalte magnetic assault announced")
		var anchor_valid:=b.has_method("boss_grapple_point")
		expect(anchor_valid,"Basalte exposes a real locked magnetic anchor for the telegraph")
		if anchor_valid:
			var anchor:Vector2=b.call("boss_grapple_point")
			expect(anchor.y<b.position.y-90 and absf(anchor.x-b.attack_to.x)<80,"Basalte overhead anchor aligns with the landing target")
		expect(seek(b,"attack"),"Basalte starts magnetic pull")
		expect(apex(b,.45)>70,"Basalte is pulled toward an overhead anchor before the slam")
		expect(seek(b,"recovery"),"Basalte lands and recovers")
		expect(b.has_method("boss_impact_visible") and bool(b.call("boss_impact_visible")),"Basalte landing creates a real timed fracture effect")
	var e:=find_boss("echo")
	expect(e!=null,"Echo encounter")
	if e!=null:
		expect(seek(e,"telegraph"),"Echo announces its charge")
		var charge_api:=e.has_method("boss_charge_ratio")
		expect(charge_api,"Echo exposes actual accumulating charge")
		if charge_api:
			var first:float=e.call("boss_charge_ratio")
			for j in range(24):
				e.step(DT,game.player)
			var later:float=e.call("boss_charge_ratio")
			expect(first<.1 and later>first+.20,"Echo charge visibly builds through the warning")
		var before:int=game.projectiles.size()
		expect(seek(e,"attack"),"Echo releases its charged salvo")
		var charged:bool=game.projectiles.size()>before
		for shot:Dictionary in game.projectiles:
			if bool(shot["enemy"]) and float(shot["r"])<8.0:
				charged=false
		expect(charged,"Echo launches real larger-radius charged projectiles")
	print("Boss rewards V2.3: ",checks-failures,"/",checks," passed")
	quit(1 if failures>0 else 0)
