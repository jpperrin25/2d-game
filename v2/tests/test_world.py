"""Static campaign contract: independent of the installed Godot version."""
import json
import itertools
import math
import pathlib
import unittest

WORLD = json.loads((pathlib.Path(__file__).parents[1] / "data/world.json").read_text())
ROOMS = WORLD["rooms"]

class WorldContract(unittest.TestCase):
    def test_graph(self):
        for room_id, room in ROOMS.items():
            self.assertIn(room["biome"], WORLD["biomes"])
            for door in room["doors"]:
                self.assertIn(door["to"], ROOMS)
                self.assertTrue(any(d["to"] == room_id for d in ROOMS[door["to"]]["doors"]), (room_id, door))
            for first,second in itertools.combinations(room["doors"],2):
                self.assertGreaterEqual(math.dist((first["x"],first["y"]),(second["x"],second["y"])),208,(room_id,first["to"],second["to"]))
            width,height=room["size"]
            for x,y,w,h in room["platforms"]:
                self.assertTrue(0 <= x < x+w <= width and 0 <= y < y+h <= height-60)
            for door in room["doors"]:
                self.assertTrue(0 < door["x"] < width and 0 < door["y"] < height)
            for x,w in room.get("floor_segments",[]):
                self.assertTrue(0<=x<x+w<=width)
            for h in room.get("hazards",[]):
                x,y,w,hg=h["rect"]
                self.assertTrue(0<=x<x+w<=width and 0<=y<y+hg<=height)
        self.assertEqual(len(WORLD["biomes"]), 4)
        self.assertGreaterEqual(len({tuple(room["size"]) for room in ROOMS.values()}), 6)
    def test_no_softlock_progression(self):
        powers, keys, defeated, unlocked, reached, archives = set(),set(),set(),set(),{WORLD["start"]},set()
        for _ in range(50):
            old = (len(powers),len(keys),len(defeated),len(unlocked),len(reached),len(archives))
            for rid in list(reached):
                room=ROOMS[rid]
                boss=room.get("boss")
                if boss:
                    defeated.add(boss)
                    powers.update(WORLD["bosses"][boss].get("bonus_powers", []))
                    if WORLD["bosses"][boss]["power"]:
                        powers.add(WORLD["bosses"][boss]["power"])
                for key in room.get("keys", []):
                    if not key.get("boss") or key["boss"] in defeated:
                        keys.add(key["id"])
                for terminal in room.get("terminals", []):
                    item=WORLD["terminals"][terminal["id"]]
                    if item["key"] in keys:
                        unlocked.add(item["unlock"])
                archives.update(a["id"] for a in room.get("archives",[]))
                for door in room["doors"]:
                    if (set(door.get("need",[])) <= powers | unlocked
                        and (not door.get("clue") or door["clue"] in archives)
                        and (not door.get("need_archive") or door["need_archive"] in archives)
                        and (not door.get("boss_need") or door["boss_need"] in defeated)):
                        reached.add(door["to"])
            if old == (len(powers),len(keys),len(defeated),len(unlocked),len(reached),len(archives)):
                break
        self.assertEqual(reached,set(ROOMS))
        self.assertEqual(defeated,set(WORLD["bosses"]))
        self.assertEqual(unlocked, {t["unlock"] for t in WORLD["terminals"].values()})
        self.assertEqual(powers,{"double_jump","morph","ice_armor","wall_break","grapple"})
        self.assertFalse(powers & unlocked)
    def test_clear_navigation_and_return_routes(self):
        exits = {rid: {d["to"] for d in room["doors"]} for rid,room in ROOMS.items()}
        self.assertEqual(exits["D01"], {"C03","D02","D04"})
        self.assertEqual(exits["D04"], {"D01","D03","D05"})
        self.assertEqual(exits["D03"], {"D04"})
        self.assertEqual(exits["C03"], {"C04","C05","D01"})
        self.assertEqual(exits["C02"], {"C01"})
        self.assertEqual(exits["C05"], {"C03"})
        self.assertTrue(all(len(v) <= 3 for rid,v in exits.items() if rid != "C01"))
        # Every side room retains a return path after all powers are unlocked.
        for start in ROOMS:
            reached={start}
            pending=[start]
            while pending:
                for target in exits[pending.pop()]-reached:
                    reached.add(target)
                    pending.append(target)
            self.assertEqual(reached,set(ROOMS),start)
    def test_large_room_platforming_contract(self):
        horizontal=ROOMS["A04"]; vertical=ROOMS["B05"]
        self.assertGreaterEqual(horizontal["size"][0],3*1280)
        self.assertGreaterEqual(vertical["size"][1],2*720)
        segments=horizontal["floor_segments"]
        self.assertTrue(all(0 <= nxt[0]-(prev[0]+prev[1]) <= 165 for prev,nxt in zip(segments,segments[1:])))
        ordered=sorted(vertical["platforms"],key=lambda p:-p[1])
        for low,high in zip(ordered,ordered[1:]):
            self.assertLessEqual(low[1]-high[1],125)
            gap=max(high[0]-(low[0]+low[2]),low[0]-(high[0]+high[2]),0)
            self.assertLessEqual(gap,100)
    def test_traversal_contract(self):
        self.assertIn("grapple", WORLD["bosses"]["basalte"].get("bonus_powers",[]))
        self.assertTrue(all(any(r.get("ladders") for r in ROOMS.values() if r["biome"]==b) for b in WORLD["biomes"]))
        self.assertTrue(all(any(r.get("grapple_anchors") for r in ROOMS.values() if r["biome"]==b) for b in WORLD["biomes"]))
        for rid,room in ROOMS.items():
            width,height=room["size"]
            for x,top,bottom in room.get("ladders",[]):
                self.assertTrue(24<x<width-24 and 50<=top<bottom<=height-60, rid)
                self.assertTrue(all(not(px-16<x<px+pw+16 and top<py+ph and bottom-48>py) for px,py,pw,ph in room["platforms"]),rid)
            for x,y in room.get("grapple_anchors",[]):
                self.assertTrue(24<x<width-24 and 30<=y<height-150,rid)
                self.assertTrue(all(not(px<=x<=px+pw and py<=y<=py+ph) for px,py,pw,ph in room["platforms"]),rid)
        self.assertTrue(any("grapple" in d.get("need",[]) for d in ROOMS["D04"]["doors"]))

    def test_unique_ids(self):
        for kind in ("archives","keys","upgrades"):
            ids=[item["id"] for r in ROOMS.values() for item in r.get(kind,[])]
            self.assertEqual(len(ids),len(set(ids)))
        self.assertEqual(len({t["key"] for t in WORLD["terminals"].values()}),4)
    def test_named_canon_bosses(self):
        self.assertEqual(WORLD["bosses"]["aeralith"]["power"],"double_jump")
        self.assertEqual(WORLD["bosses"]["kerak"]["power"],"morph")
        self.assertEqual(WORLD["bosses"]["echo"]["power"],"")
        self.assertGreaterEqual(len([r for r in ROOMS.values() if r.get("secret")]),2)
        self.assertTrue(all(sum(r["biome"]==b for r in ROOMS.values())>=4 for b in WORLD["biomes"]))

if __name__ == "__main__":
    unittest.main()
