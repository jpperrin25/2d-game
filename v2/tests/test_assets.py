"""Release asset contracts; fail CI on a missing runtime asset instead of silently falling back."""
from pathlib import Path
from xml.etree import ElementTree
import unittest
import wave
import hashlib

BASE=Path(__file__).resolve().parents[1]/"assets"
BIOMES=("arrival","organic","cryo","core")
SPRITES=("player","kerak","aeralith","iskra","basalte","echo","nacre_mite","glasswing_drifter","trench_siphon","orpheus_sentinel","nacre_weaver","cryo_warden","resonant_heart")
SFX=("fire","jump","hurt","unlock","archive","boss_warn")

class Assets(unittest.TestCase):
    def assert_webp(self,path):
        self.assertTrue(path.is_file(),str(path))
        data=path.read_bytes()
        self.assertEqual(data[:4],b"RIFF",str(path))
        self.assertEqual(data[8:12],b"WEBP",str(path))
        self.assertEqual(int.from_bytes(data[4:8],"little")+8,len(data),str(path))
        self.assertGreater(len(data),256)
    def test_biome_backgrounds(self):
        for name in BIOMES:
            with self.subTest(name=name):self.assert_webp(BASE/"backgrounds"/(name+".webp"))
    def test_all_canonical_visuals(self):
        for name in SPRITES:
            with self.subTest(name=name):self.assert_webp(BASE/"sprites"/(name+".webp"))
    def test_player_animation_frames(self):
        names=[f"player_run_{n:02}" for n in range(1,7)]+["player_jump","player_land"]
        paths=[BASE/"sprites"/(n+".webp") for n in names]
        for path in paths:self.assert_webp(path)
        self.assertEqual(len({hashlib.sha256(p.read_bytes()).digest() for p in paths}),len(paths))
    def test_terrain_vector_tiles(self):
        for name in BIOMES:
            with self.subTest(name=name):
                root=ElementTree.parse(BASE/"terrain"/(name+".svg")).getroot()
                self.assertEqual(root.attrib["viewBox"],"0 0 128 64")
    def test_original_audio(self):
        for name in BIOMES+SFX:
            with self.subTest(name=name):
                with wave.open(str(BASE/"audio"/(name+".wav"))) as f:
                    self.assertEqual((f.getnchannels(),f.getsampwidth(),f.getframerate()),(1,2,22050))
                    self.assertGreater(f.getnframes(),0)
                    if name in BIOMES:self.assertEqual(f.getnframes(),8*22050)

if __name__=="__main__":unittest.main()
