class_name RunState
extends RefCounted

const SAVE_PATH := "user://orpheus-v2-campaign.json"
var powers: Dictionary = {}
var keys: Dictionary = {}
var terminals: Dictionary = {}
var bosses: Dictionary = {}
var archives: Dictionary = {}
var upgrades: Dictionary = {}
var visited: Dictionary = {}
var checkpoint := "A01"
var checkpoint_pos := Vector2(165, 638)
var max_health := 100
var won := false

func has(flag: String) -> bool:
	return bool(powers.get(flag, false)) or bool(terminals.get(flag, false))

func meets(required: Array) -> bool:
	for flag: String in required:
		if not has(flag):
			return false
	return true

func grant_boss(id: String, data: Dictionary) -> bool:
	if bosses.has(id):
		return false
	bosses[id] = true
	var power: String = data.get("power", "")
	if power != "":
		powers[power] = true
	for bonus: String in data.get("bonus_powers", []):
		powers[bonus] = true
	if id == "echo":
		won = true
	return true

func activate_terminal(id: String, data: Dictionary) -> bool:
	if not keys.has(data.get("key", "")):
		return false
	terminals[data["unlock"]] = true
	return true

func collect_upgrade(id: String, amount: int) -> bool:
	if upgrades.has(id):
		return false
	upgrades[id] = true
	max_health += amount
	return true

func encode() -> Dictionary:
	return {
		"schema": 1, "powers": powers, "keys": keys, "terminals": terminals,
		"bosses": bosses, "archives": archives, "upgrades": upgrades,
		"visited": visited, "checkpoint": checkpoint,
		"checkpoint_pos": [checkpoint_pos.x, checkpoint_pos.y],
		"max_health": max_health, "won": won
	}

func decode(raw: Dictionary, world: Dictionary) -> bool:
	if int(raw.get("schema", -1)) != 1:
		return false
	var room: String = raw.get("checkpoint", "")
	if not world.get("rooms", {}).has(room):
		return false
	var pos: Variant = raw.get("checkpoint_pos")
	if not pos is Array or pos.size() != 2:
		return false
	# Restrict saves to actual checkpoints, never arbitrary coordinates.
	var actual: Variant = world["rooms"][room].get("checkpoint")
	if not actual is Array or actual.size() != 2:
		return false
	for field: String in ["powers","keys","terminals","bosses","archives","upgrades","visited"]:
		if not raw.get(field, {}) is Dictionary:
			return false
	powers = raw.get("powers", {}).duplicate()
	keys = raw.get("keys", {}).duplicate()
	terminals = raw.get("terminals", {}).duplicate()
	bosses = raw.get("bosses", {}).duplicate()
	# Schema 1 older alpha saves remain valid: unlock bonus tools from already defeated bosses.
	for id: String in bosses:
		for bonus: String in world.get("bosses", {}).get(id, {}).get("bonus_powers", []):
			powers[bonus] = true
	archives = raw.get("archives", {}).duplicate()
	upgrades = raw.get("upgrades", {}).duplicate()
	visited = raw.get("visited", {}).duplicate()
	checkpoint = room
	checkpoint_pos = WorldData.to_vec(actual)
	max_health = clampi(int(raw.get("max_health", 100)), 100, 300)
	won = bool(raw.get("won", false)) and bosses.has("echo")
	return true

func save_to_disk(path: String = SAVE_PATH) -> bool:
	var tmp := path + ".tmp"
	var file := FileAccess.open(tmp, FileAccess.WRITE)
	if file == null:
		return false
	file.store_string(JSON.stringify(encode(), "\t"))
	file.close()
	# Temp file in same directory; rename replaces the old save on supported OSes.
	var err := DirAccess.rename_absolute(ProjectSettings.globalize_path(tmp), ProjectSettings.globalize_path(path))
	return err == OK

func load_from_disk(world: Dictionary, path: String = SAVE_PATH) -> bool:
	if not FileAccess.file_exists(path):
		return false
	var file := FileAccess.open(path, FileAccess.READ)
	if file == null:
		return false
	var parsed: Variant = JSON.parse_string(file.get_as_text())
	return parsed is Dictionary and decode(parsed, world)
