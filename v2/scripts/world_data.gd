class_name WorldData
extends RefCounted

static func load_world() -> Dictionary:
	var file := FileAccess.open("res://data/world.json", FileAccess.READ)
	if file == null:
		push_error("Missing campaign data")
		return {}
	var parsed: Variant = JSON.parse_string(file.get_as_text())
	if parsed is Dictionary:
		var problems := validate(parsed)
		if problems.is_empty():
			return parsed
		for issue: String in problems:
			push_error("Campaign: "+issue)
		return {}
	push_error("Invalid campaign data")
	return {}

static func to_vec(raw: Array) -> Vector2:
	return Vector2(float(raw[0]), float(raw[1]))

static func color_hex(raw: String) -> Color:
	return Color("#" + raw)

# Morph tunnel data is [x, width, clearance] measured from the real room floor.
# The tunnel is the open-space profile, roof is a solid floor-to-ceiling partition.
static func tunnel_rects(room: Dictionary) -> Array[Rect2]:
	var result: Array[Rect2]=[]
	var floor_y:=float(room.get("size",[1280,720])[1])-60.0
	for raw: Array in room.get("morph_tunnels",[]):
		if raw.size()==3:
			result.append(Rect2(float(raw[0]),floor_y-float(raw[2]),float(raw[1]),float(raw[2])))
	return result

static func tunnel_roofs(room: Dictionary) -> Array[Rect2]:
	var result: Array[Rect2]=[]
	for passage: Rect2 in tunnel_rects(room):
		result.append(Rect2(passage.position.x,0,passage.size.x,passage.position.y))
	return result

# An archive decodes an optional concealed entrance. A visited room is proof of
# discovery as well: old schema-1 saves must not lose a previously found path.
static func door_clue_known(door: Dictionary, state: RunState) -> bool:
	var clue:String=door.get("clue","")
	return clue=="" or state.archives.has(clue) or state.visited.has(door.get("to",""))

static func door_archive_known(door: Dictionary, state: RunState) -> bool:
	var archive:String=door.get("need_archive","")
	var legacy_boss:String=door.get("legacy_boss","")
	return archive=="" or state.archives.has(archive) or state.visited.has(door.get("to","")) or (legacy_boss!="" and state.bosses.has(legacy_boss))

static func door_is_unlocked(door: Dictionary, state: RunState) -> bool:
	var guardian:String=door.get("boss_need","")
	return state.meets(door.get("need",[])) and door_clue_known(door,state) and door_archive_known(door,state) and (guardian=="" or state.bosses.has(guardian))

# Data contract, used before any scene or asset loading. Additional valid biomes
# and rooms are allowed without editing the runtime.
static func validate(data: Dictionary) -> PackedStringArray:
	var issues:=PackedStringArray()
	for field: String in ["biomes","rooms","bosses","terminals"]:
		if not data.get(field) is Dictionary:
			issues.append("Missing dictionary "+field)
	if not issues.is_empty():
		return issues
	var rooms: Dictionary=data["rooms"]
	var biomes: Dictionary=data["biomes"]
	if not rooms.has(data.get("start","")):
		issues.append("Start room not found")
	var valid_flags: Dictionary={}
	var archive_ids:Dictionary={}
	for r:Dictionary in rooms.values():
		for archive:Dictionary in r.get("archives",[]): archive_ids[archive["id"]]=true
	for spec: Dictionary in data["bosses"].values():
		var power:String=spec.get("power","")
		if power!="":
			valid_flags[power]=true
		for bonus: String in spec.get("bonus_powers",[]):
			valid_flags[bonus]=true
	for spec: Dictionary in data["terminals"].values():
		valid_flags[spec.get("unlock","")]=true
	for rid: String in rooms:
		var r: Dictionary=rooms[rid]
		if not biomes.has(r.get("biome","")):
			issues.append(rid+": unknown biome")
		var dims: Array=r.get("size",[1280,720])
		if dims.size()!=2 or float(dims[0])<640 or float(dims[1])<480:
			issues.append(rid+": invalid room size")
			continue
		for rect: Array in r.get("platforms",[]):
			if rect.size()!=4 or float(rect[0])<0 or float(rect[1])<0 or float(rect[0])+float(rect[2])>float(dims[0]) or float(rect[1])+float(rect[3])>float(dims[1])-60:
				issues.append(rid+": platform outside room")
		for tunnel: Array in r.get("morph_tunnels",[]):
			if tunnel.size()!=3 or float(tunnel[0])<45 or float(tunnel[1])<40 or float(tunnel[0])+float(tunnel[1])>float(dims[0])-45 or float(tunnel[2])<27 or float(tunnel[2])>39:
				issues.append(rid+": invalid morph tunnel (standing must not fit)")
				continue
			var tunnel_floor:=float(dims[1])-60.0
			var roof:=Rect2(float(tunnel[0]),0,float(tunnel[1]),tunnel_floor-float(tunnel[2]))
			var supported:=false
			for floor: Array in r.get("floor_segments",[[0,dims[0]]]):
				if floor.size()==2 and float(floor[0])<=roof.position.x-18 and float(floor[0])+float(floor[1])>=roof.end.x+18:
					supported=true
			if not supported:
				issues.append(rid+": morph tunnel lacks floor at mouths")
			for platform: Array in r.get("platforms",[]):
				if platform.size()==4 and roof.intersects(Rect2(float(platform[0]),float(platform[1]),float(platform[2]),float(platform[3]))):
					issues.append(rid+": morph partition intersects normal platform")
			for other: Array in r.get("morph_tunnels",[]):
				if other!=tunnel and other.size()==3 and roof.intersects(Rect2(float(other[0]),0,float(other[1]),tunnel_floor-float(other[2]))):
					issues.append(rid+": overlapping morph partitions")
			for key: String in ["spawn","checkpoint"]:
				var pos: Array=r.get(key,[])
				if pos.size()==2 and float(pos[0])>roof.position.x-16 and float(pos[0])<roof.end.x+16:
					issues.append(rid+": spawn/checkpoint intersects morph partition")

		for ladder: Array in r.get("ladders",[]):
			if ladder.size()!=3 or float(ladder[0])<24 or float(ladder[0])>float(dims[0])-24 or float(ladder[1])<50 or float(ladder[1])>=float(ladder[2]) or float(ladder[2])>float(dims[1])-60:
				issues.append(rid+": invalid ladder")
				continue
			for platform: Array in r.get("platforms",[]):
				if platform.size()==4 and float(ladder[0])>float(platform[0])-16 and float(ladder[0])<float(platform[0])+float(platform[2])+16 and float(ladder[1])<float(platform[1])+float(platform[3]) and float(ladder[2])-48>float(platform[1]):
					issues.append(rid+": ladder intersects platform")
		for anchor: Array in r.get("grapple_anchors",[]):
			if anchor.size()!=2 or float(anchor[0])<24 or float(anchor[0])>float(dims[0])-24 or float(anchor[1])<30 or float(anchor[1])>=float(dims[1])-150:
				issues.append(rid+": invalid grapple anchor")
				continue
			for platform: Array in r.get("platforms",[]):
				if platform.size()==4 and Rect2(float(platform[0]),float(platform[1]),float(platform[2]),float(platform[3])).has_point(to_vec(anchor)):
					issues.append(rid+": grapple anchor inside platform")
		for segment: Array in r.get("floor_segments",[]):
			if segment.size()!=2 or float(segment[0])<0 or float(segment[0])+float(segment[1])>float(dims[0]):
				issues.append(rid+": invalid floor segment")
		for hazard: Dictionary in r.get("hazards",[]):
			var box:Array=hazard.get("rect",[])
			if box.size()!=4 or float(box[0])<0 or float(box[1])<0 or float(box[0])+float(box[2])>float(dims[0]) or float(box[1])+float(box[3])>float(dims[1]):
				issues.append(rid+": hazard outside room")
		var exits:Array=r.get("doors",[])
		for i in range(exits.size()):
			for j in range(i+1,exits.size()):
				var a:Dictionary=exits[i]; var b:Dictionary=exits[j]
				if Vector2(a["x"],a["y"]).distance_to(Vector2(b["x"],b["y"]))<208.0:
					issues.append(rid+": overlapping exits "+String(a["to"])+" / "+String(b["to"]))
		for door: Dictionary in exits:
			var dest:String=door.get("to","")
			if not rooms.has(dest):
				issues.append(rid+": unknown exit "+dest)
			else:
				var reciprocal:=false
				for reverse: Dictionary in rooms[dest].get("doors",[]):
					if reverse.get("to","")==rid:
						reciprocal=true
				if not reciprocal:
					issues.append(rid+": missing return exit "+dest)
			var clue:String=door.get("clue","")
			if clue!="" and (not archive_ids.has(clue) or not door.get("secret",false) or String(door.get("trace","")).is_empty()):
				issues.append(rid+": invalid secret clue "+clue)
			var required_archive:String=door.get("need_archive","")
			if required_archive!="" and not archive_ids.has(required_archive): issues.append(rid+": unknown archive gate "+required_archive)
			var legacy_boss:String=door.get("legacy_boss","")
			if legacy_boss!="" and not data["bosses"].has(legacy_boss): issues.append(rid+": unknown legacy gate "+legacy_boss)
			var guardian:String=door.get("boss_need","")
			if guardian!="" and not data["bosses"].has(guardian):
				issues.append(rid+": unknown door guardian "+guardian)
			for flag:String in door.get("need",[]):
				if not valid_flags.has(flag):
					issues.append(rid+": unknown flag "+flag)
	return issues
