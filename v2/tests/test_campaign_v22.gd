extends SceneTree
var checks:=0
var failures:=0
func _initialize() -> void:
	call_deferred("_run")
func expect(ok:bool, title:String) -> void:
	checks+=1
	if not ok:
		failures+=1
		printerr("FAIL: "+title)
	else: print("PASS: "+title)
func _run() -> void:
	var game=load("res://scenes/main.tscn").instantiate()
	game.save_path="user://orpheus-v22-guide-test.json"
	root.add_child(game)
	await process_frame
	var guide=load("res://scripts/campaign_guide.gd") if ResourceLoader.exists("res://scripts/campaign_guide.gd") else null
	expect(guide!=null,"campaign guide exists")
	if guide==null:
		quit(1)
		return
	game._new_run()
	var w:Dictionary=game.world
	var s:RunState=game.run
	var first:Dictionary=guide.current(w,s,"A01")
	expect(first.get("room")=="A05" and first.get("next")=="A04","first mission follows maintenance passage to antenna before boss")
	s.archives["a05_warning"]=true
	expect(guide.current(w,s,"A05").get("next")=="A02","decoded antenna leads to first guardian")
	s.grant_boss("aeralith",w["bosses"]["aeralith"])
	expect(guide.current(w,s,"A02").get("kind")=="keys","boss defeat directs to key")
	s.keys["securityKeyA"]=true
	expect(guide.current(w,s,"A02").get("kind")=="terminals","key directs to console")
	s.activate_terminal("elevators",w["terminals"]["elevators"])
	expect(guide.current(w,s,"A02").get("next")=="B01","elevator relays toward Nacre")
	expect(guide.current(w,s,"A05").get("next")=="A02","backtrack from optional antenna via unlocked route")
	expect(guide.current(w,s,"A03").get("next")=="A01","guide leads out of an optional secret")
	s.keys["portalKeyB"]=true
	s.activate_terminal("portals",w["terminals"]["portals"])
	expect(guide.current(w,s,"B01").get("next")=="B02","Nacre directs toward Kerak")
	s.grant_boss("kerak",w["bosses"]["kerak"])
	s.keys["missileKeyC"]=true
	s.activate_terminal("missiles",w["terminals"]["missiles"])
	expect(guide.current(w,s,"B02").get("next")=="C01","route to Cryostase opens after morph and portal")
	s.grant_boss("iskra",w["bosses"]["iskra"])
	expect(guide.current(w,s,"C02").get("next")=="C01" and guide.current(w,s,"C02").get("room")=="C04","Iskra opens thermal gallery before Basalte")
	s.archives["c04_voss"]=true
	expect(guide.current(w,s,"C04").get("next")=="C03","thermal proof opens route to Basalte")
	s.grant_boss("basalte",w["bosses"]["basalte"])
	expect(guide.current(w,s,"C03").get("next")=="D01","resonator opens ARGOS")
	s.keys["plasmaChargeKeyD"]=true
	s.activate_terminal("charged_plasma",w["terminals"]["charged_plasma"])
	expect(guide.current(w,s,"D01").get("next")=="D02","console opens cardiac chamber")
	s.grant_boss("echo",w["bosses"]["echo"])
	expect(guide.current(w,s,"D02").get("kind")=="complete","final battle completes route")
	game._show_menu()
	game._show_controls()
	expect(game.mode=="controls","controls from menu")
	expect(game.has_method("_return_from_controls"),"controls have contextual return")
	if game.has_method("_return_from_controls"):
		game._return_from_controls()
		expect(game.mode=="menu","controls return to menu")
		game._show_pause()
		game._show_controls()
		game._return_from_controls()
		expect(game.mode=="pause","controls return to pause")
	expect(game.has_method("_show_journal"),"mission journal available")
	game.run=RunState.new()
	game.player.state=game.run
	game._set_play()
	game._enter_room("B02","",Vector2(1000,658))
	for e in game.enemies:
		if e.id=="kerak":
			expect(e._boss_x(1500)<1125-40,"Kérak stays in the reachable arena before morph reward")
	DirAccess.remove_absolute(ProjectSettings.globalize_path(game.save_path))
	await process_frame
	print("CAMPAIGN_CHECKS ",checks," FAILURES ",failures)
	quit(1 if failures else 0)
