extends RefCounted
## Canonical campaign goals in order; optional rooms never become compulsory.
const ACTS: Array[String] = [
	"I · Le signal impossible",
	"II · Ce qui pousse dans le métal",
	"III · Les ordres contradictoires",
	"IV · La dernière transmission"]
const TRANSMISSIONS: Array[String] = [
	"ARGOS — Opérateur Orpheus, le SOS de Néréide-7 a été reçu avant l'incident. L'équipage ne répond plus. La station vous reconnaît pourtant.",
	"ARCHIVE VENN — Nous n'avons jamais semé ces racines. Elles imitent les souvenirs des sujets. Le laboratoire doit rester connecté.",
	"ARCHIVE VOSS — Ce que nous entendons ne vient pas d'une gorge humaine. J'ai ordonné de couper la liaison. Quelqu'un a verrouillé ma commande.",
	"ARGOS — Deux protocoles incompatibles. Les signatures du réseau sont encore actives. Une dernière décision est nécessaire."]
# The transmission appears when the previous task completes, not before.
const BEATS: Array[String] = [
	"ARGOS · Le centre de confinement est encore alimenté. Une forme a brisé la cuve ; elle bloque le dernier ascenseur.",
	"ARGOS · Le gardien est neutralisé. Votre armure a appris son impulsion. Reprenez la clé laissée par l'équipe de sûreté.",
	"VOSS // ENREGISTREMENT · Si tu trouves cette clé, ne cherche pas à évacuer les cuves. Ferme la liaison.",
	"ARGOS · Des organismes imitent les circuits de contrôle. Ils ont déplacé une clé près de la forêt nacrée.",
	"VENN // ENREGISTREMENT · La matière retient les sensations de ceux qui la touchent. Je peux encore entendre leur voix.",
	"ARGOS · Le nid de Kérak émet une empreinte de mouvement. Approchez avec prudence ; l'armure peut en apprendre.",
	"ARGOS · Compression acquise. Les conduits étroits ne sont plus un obstacle. Une clé de service est restée dans le nid.",
	"VOSS // ENREGISTREMENT · Le passage cryogénique s'est fermé seul. Rétablissez l'armurerie avant de poursuivre.",
	"ARGOS · Cryostase. Le froid provient du réseau, pas des réfrigérateurs. Iskra protège le passage vers la faille.",
	"VOSS // ENREGISTREMENT · Basalte a scellé l'accès profond. Ne laissez pas la station décider pour vous.",
	"ARGOS · Les structures sous la station ne sont pas d'origine humaine. Une clé de puissance subsiste dans les archives.",
	"VENN // ENREGISTREMENT · Ce n'est pas une résurrection. Ce sont des traces. Je refuse pourtant de les laisser s'éteindre.",
	"ARGOS · Le protocole est réactivé. La transmission converge vers le cœur. Le signal attend votre réponse.",
	"ARGOS · Liaison interrompue. Les traces demeurent. Fin de transmission."]
# Each record: room, kind, id, player objective, act index.
const GOALS: Array = [
	["A02","boss","aeralith","Neutraliser le gardien du confinement",0],
	["A02","keys","securityKeyA","Récupérer la clé de sécurité A",0],
	["A02","terminals","elevators","Rétablir l'ascenseur vers le Nacre",0],
	["B01","keys","portalKeyB","Retrouver la clé de portail B",1],
	["B01","terminals","portals","Réalimenter le réseau des portails",1],
	["B02","boss","kerak","Affronter Kérak et analyser sa matrice",1],
	["B02","keys","missileKeyC","Récupérer la clé d'armurerie",1],
	["B02","terminals","missiles","Déverrouiller la console d'armurerie",1],
	["C02","boss","iskra","Récupérer la protection cryostable",2],
	["C03","boss","basalte","Briser le confinement de Basalte",2],
	["D01","keys","plasmaChargeKeyD","Retrouver la clé de puissance D",3],
	["D01","terminals","charged_plasma","Rétablir la console d'ARGOS",3],
	["D02","boss","echo","Interrompre la transmission fantôme",3]]
static func done(goal:Array, state:RunState) -> bool:
	match goal[1]:
		"boss": return state.bosses.has(goal[2])
		"keys": return state.keys.has(goal[2])
		"terminals": return state.has(goal[2])
	return false
static func route(world:Dictionary,state:RunState,from:String,to:String) -> Array[String]:
	if from==to: return [from]
	var pending:Array[String]=[from]
	var seen:Dictionary={from:""}
	while not pending.is_empty():
		var at:String=pending.pop_front()
		for door:Dictionary in world["rooms"].get(at,{}).get("doors",[]):
			var dest:String=door["to"]
			if seen.has(dest) or not state.meets(door.get("need",[])): continue
			if (door.get("secret",false) or world["rooms"][dest].get("secret",false)) and not state.visited.has(dest): continue
			seen[dest]=at
			if dest==to:
				var path:Array[String]=[dest]
				while seen[path[0]]!="":
					path.push_front(seen[path[0]])
				return path
			pending.append(dest)
	return []
static func current(world:Dictionary,state:RunState,here:String) -> Dictionary:
	for i in range(GOALS.size()):
		var g:Array=GOALS[i]
		if done(g,state): continue
		var path:=route(world,state,here,g[0])
		var next:=path[1] if path.size()>1 else ""
		var target:=Vector2(INF,INF)
		var room:Dictionary=world["rooms"][here]
		var label:=""
		if next!="":
			for door:Dictionary in room.get("doors",[]):
				if door["to"]==next:
					target=Vector2(door["x"],door["y"])
					label=door["label"]
					break
		elif here==g[0]:
			if g[1]=="boss":
				var dims:=WorldData.to_vec(room["size"])
				target=Vector2(dims.x*.56,dims.y-60)
			else:
				for obj:Dictionary in room.get(g[1],[]):
					if obj["id"]==g[2]:
						target=Vector2(obj["x"],obj["y"])
						break
		return {"room":g[0],"kind":g[1],"id":g[2],"text":g[3],"act":g[4],"index":i,"next":next,"route":path,"position":target,"label":label}
	return {"room":"","kind":"complete","id":"","text":"Signal apaisé · exploration libre","act":3,"index":GOALS.size(),"next":"","route":[],"position":Vector2(INF,INF),"label":""}
static func description(objective:Dictionary, world:Dictionary) -> String:
	if objective["kind"]=="complete":return objective["text"]
	var title:String=objective["text"]
	if objective["next"]!="":
		return title+"\nVERS "+String(world["rooms"][objective["next"]]["name"])
	if objective["route"].is_empty():return title+"\nAccès à débloquer"
	return title+"\nDANS CETTE SALLE"
