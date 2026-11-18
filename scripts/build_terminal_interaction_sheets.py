#!/usr/bin/env python3
"""Pack existing player interaction frames into explicit terminal-use sheets."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
STATES={
 'normal':('assets/sprites/player/normal/interact','player_interact_','player_terminal_interact_6f_v001.png'),
 'ice_armor':('assets/sprites/player/ice_armor/interact','ice_armor_interact_','ice_armor_terminal_interact_6f_v001.png'),
}

for state,(source_rel,prefix,out_name) in STATES.items():
 source_dir=ROOT/source_rel
 files=[source_dir/f'{prefix}{i:02d}.png' for i in range(1,7)]
 if any(not p.is_file() for p in files): raise FileNotFoundError(f'{state}: missing one or more interaction frames')
 out=source_dir/out_name
 manifest=out.with_suffix('.json')
 if out.exists() or manifest.exists(): raise FileExistsError(f'Refusing to overwrite {out}')
 sheet=Image.new('RGBA',(64*len(files),64),(0,0,0,0))
 frames=[]
 for i,path in enumerate(files):
  with Image.open(path) as im:
   if im.size!=(64,64) or im.mode!='RGBA': raise ValueError(f'Invalid frame {path}: {im.size}/{im.mode}')
   sheet.alpha_composite(im,(64*i,0))
  frames.append({'frame':i,'source':str(path.relative_to(ROOT)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'rect_px':[64*i,0,64,64]})
 sheet.save(out)
 manifest.write_text(json.dumps({'state':state,'animation':'terminal_interact','reuses_animation':'interact','purpose':'same generic controller-use animation for elevator, portal, missile pickup, and plasma recharge terminal','sheet':str(out.relative_to(ROOT)),'size_px':[sheet.width,sheet.height],'frame_size_px':[64,64],'frame_count':6,'source_frames':frames,'geometry_changed':False},indent=2,ensure_ascii=False)+'\n')
 print(out.relative_to(ROOT))
