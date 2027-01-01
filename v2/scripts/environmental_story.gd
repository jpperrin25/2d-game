class_name EnvironmentalStory
extends RefCounted
## Short experiential clues. Archives provide evidence; surroundings suggest without explaining.
const NOTES:Dictionary={
"A01":["ARGOS // Le sas a enregistré votre arrivée avant l'ouverture de la capsule.","SAS 07 · Heures incompatibles"],
"A02":["CAPTEUR // Une respiration se poursuit derrière le vitrage vide.","CONFINEMENT · Ne pas répondre"],
"A03":["SIGNAL // La réserve est scellée depuis 46 jours. Une lampe pulse encore.","RÉSERVE · Aucun occupant"],
"A04":["ARGOS // Les passerelles vibrent sans vent. Le signal remonte du vide.","PASSERELLES · Balise manquante"],
"A05":["CAPTEUR // L'antenne reçoit sa propre fréquence avant de l'émettre.","ANTENNE · Boucle RX/TX"],
"B01":["BIO-SCAN // Le feuillage se tourne vers vos pas, pas vers la lumière.","NACRE · Photosynthèse inconnue"],
"B02":["ARGOS // Les parois reproduisent le rythme cardiaque du dernier technicien.","NID · Pulsation non humaine"],
"B03":["HYDROPHONE // Un signal traverse l'eau. La source n'est pas à proximité.","CONDUITS · Fréquence 07"],
"B04":["BIO-SCAN // Les motifs reproduisent la silhouette d'un jardin terrestre.","MÉMOIRE · Formes importées"],
"B05":["CAPTEUR // Des racines émergent de conduits hors tension. Elles montent vers un ciel absent.","CANOPÉE · Croissance inversée"],
"C01":["THERMIE // Le givre recouvre le métal de l'intérieur. Les horloges reculent.","CRYO · Température aberrante"],
"C02":["ARGOS // Des voix filtrent du compartiment gelé. Aucun microphone actif.","CRYPTE · Résonance interne"],
"C03":["CAPTEUR // Les empreintes dans la glace s'arrêtent au milieu d'un pas.","FAILLE · Traces incomplètes"],
"C04":["THERMIE // Des formes chaudes apparaissent dans la glace et s'évanouissent.","GLACE · Échos thermiques"],
"C05":["ARGOS // Les ordres archivés se contredisent. L'un d'eux refuse de disparaître.","DISCONTINUITÉ · Deux horloges"],
"D01":["SIGNAL // Sous le réseau humain, une structure beaucoup plus ancienne répond.","ARGOS · Origine indéterminée"],
"D02":["ARGOS // Le cœur attend un choix. Pas une nouvelle commande.","CŒUR · État final absent"],
"D03":["BIO-SCAN // Les marques gravées précèdent la station. Leur géométrie n'est pas humaine.","SANCTUAIRE · Avant nous"],
"D04":["SIGNAL // Toutes les signatures convergent vers la même transmission.","SOUTERRAIN · Signature 07"],
"D05":["ARGOS // Le relais est calme pour la première fois. Il reste à écouter.","RELAIS · Protocole ouvert"]}
static func hint(id:String) -> String:
	return String(NOTES[id][0]) if NOTES.has(id) else ""
static func mark(id:String) -> String:
	return String(NOTES[id][1]) if NOTES.has(id) else ""

# Local dossier: mechanically distinct sector instructions, its unanswered
# mystery, and discovery state. Never name unrevealed locations or loot.
static func zone_report(world:Dictionary,state:RunState,bid:String) -> String:
	var zone:Dictionary=world["biomes"].get(bid,{})
	var discovered:=0
	var secrets:=0
	var fragments:=0
	var total_fragments:=0
	for rid:String in world["rooms"]:
		var room:Dictionary=world["rooms"][rid]
		if room["biome"]!=bid: continue
		if room.get("secret",false):
			secrets+=1
			if state.visited.has(rid): discovered+=1
		for item:Dictionary in room.get("archives",[]):
			total_fragments+=1
			if state.archives.has(item["id"]): fragments+=1
	var guardian:String=zone.get("guardian","")
	var gname:String=world["bosses"].get(guardian,{}).get("name","Gardien inconnu")
	return "%s\n%s\nENQUÊTE : %s\nArchives %d/%d · Secrets %d/%d\nGardien : %s — %s" % [zone.get("name",bid),zone.get("mechanic",""),zone.get("question",""),fragments,total_fragments,discovered,secrets,gname,"NEUTRALISÉ" if state.bosses.has(guardian) else "À découvrir"]
