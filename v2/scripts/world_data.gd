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
		for door: Dictionary in r.get("doors",[]):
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
			for flag:String in door.get("need",[]):
				if not valid_flags.has(flag):
					issues.append(rid+": unknown flag "+flag)
	return issues
