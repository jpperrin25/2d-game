class_name ExpeditionScreenDecor
extends Control
## Cinematic screen dressing. Never consumes input; actual menus remain native Controls.
var theme_mode:="menu"
var hue:=Color("#7DEDE1")
var clock:=0.0
var f:=ThemeDB.fallback_font
var hero_texture:Texture2D=preload("res://assets/sprites/player.webp")
func _ready() -> void:
	mouse_filter=Control.MOUSE_FILTER_IGNORE
	size=Vector2(1280,720)
func configure(mode:String,accent:Color) -> void:
	theme_mode=mode
	hue=Color("#ECA072") if mode=="dead" else accent
	visible=mode in ["menu","pause","dead"]
	queue_redraw()
func _process(dt:float) -> void:
	if visible:
		clock+=dt
		queue_redraw()
func _draw() -> void:
	if not visible: return
	var w:=size.x
	var h:=size.y
	var c:=Vector2(w*.78,h*.49) if theme_mode=="menu" else Vector2(w*.5,h*.48)
	var signal_color:=hue
	var title:="SURFACE RELAY // NÉRÉIDE-7" if theme_mode=="menu" else ("SYNCHRONISATION EN PAUSE" if theme_mode=="pause" else "TÉLÉMÉTRIE INTERROMPUE")
	# Cinematic bars plus graded, partially transparent aperture.
	draw_rect(Rect2(0,0,w,70),Color("#06121DEA"))
	draw_rect(Rect2(0,h-50,w,50),Color("#06121DEA"))
	draw_line(Vector2(32,69),Vector2(w-32,69),Color(signal_color,.40),1,true)
	draw_line(Vector2(32,h-50),Vector2(w-32,h-50),Color(signal_color,.30),1,true)
	for i in range(11):
		var offset:=float(i)*17
		draw_arc(c,134+offset,0,TAU,72,Color(signal_color,.08+float(i%2)*.034),1,true)
	for i in range(16):
		var theta:=float(i)*TAU/16.0
		var d:=Vector2.from_angle(theta)
		draw_line(c+d*301,c+d*(319 if i%4==0 else 310),Color(signal_color,.30),2,true)
	draw_arc(c,280,clock*.13,clock*.13+PI*.72,64,Color(signal_color,.52),2.2,true)
	draw_arc(c,294,-clock*.17,-clock*.17+PI*.38,32,Color(signal_color,.30),4,true)
	if theme_mode=="menu":
		# Original in-game sprite, expanded as an armor telemetry study.
		var hero_center:=Vector2(w*.815,h*.47)
		for n in range(5):
			draw_circle(hero_center,92+float(n)*14,Color(hue,.024))
		draw_texture_rect(hero_texture,Rect2(hero_center-Vector2(154,154),Vector2(308,308)),false,Color.WHITE)
		draw_string(f,Vector2(w*.62,h*.76),"EXO-07  //  UNITÉ D'EXPLORATION",HORIZONTAL_ALIGNMENT_CENTER,w*.34,14,Color(hue,.94))
		draw_string(f,Vector2(w*.62,h*.805),"ÉTAT : OPÉRATIONNEL",HORIZONTAL_ALIGNMENT_CENTER,w*.34,12,Color("#C7D5D4"))
	for x in [30.0,w-30.0]:
		var d:=1.0 if x<w*.5 else -1.0
		for y in [95.0,h-74.0]:
			var dy:=1.0 if y<h*.5 else -1.0
			draw_line(Vector2(x,y),Vector2(x+d*48,y),Color(signal_color,.65),2,true)
			draw_line(Vector2(x,y),Vector2(x,y+dy*30),Color(signal_color,.65),2,true)
	draw_string(f,Vector2(36,42),"O R P H E U S   /   ARGOS",HORIZONTAL_ALIGNMENT_LEFT,-1,20,Color("#F0EAD8"))
	draw_string(f,Vector2(730,42),title,HORIZONTAL_ALIGNMENT_RIGHT,512,13,Color(signal_color,.92))
	draw_string(f,Vector2(36,h-20),"NÉRÉIDE-7    •    EXPÉDITION 07    •    SIGNAL INCONNU",HORIZONTAL_ALIGNMENT_LEFT,-1,12,Color("#A9C6C9"))
	var code:="SÉQUENCE DE REPRISE" if theme_mode=="pause" else ("LIAISON PERDUE // RECONNEXION" if theme_mode=="dead" else "DOSSIER CLASSÉ // 07")
	draw_string(f,Vector2(730,h-20),code,HORIZONTAL_ALIGNMENT_RIGHT,512,12,Color(signal_color,.90))
