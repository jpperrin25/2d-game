#!/usr/bin/env python3
"""Build non-destructive 64x64 wall-breaker variants from approved player frames."""
from __future__ import annotations
import json
from pathlib import Path
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[1]
SETS={
 'normal':{
  'source':'assets/sprites/player/normal','out':'assets/sprites/player/normal/abilities/wall_breaker',
  'preview':'assets/character-pipeline/previews/player_variants/wall_breaker_v1/normal',
  'colors':{'outline':'#261626','plate':'#50586d','edge':'#a6adba','shade':'#333546','mid':'#70788d','accent':'#4ce89a','glint':'#d3f8cf','wall':'#788493','wall_hi':'#c1c9cf'}
 },
 'ice_armor':{
  'source':'assets/sprites/player/ice_armor','out':'assets/sprites/player/ice_armor/abilities/wall_breaker',
  'preview':'assets/character-pipeline/previews/player_variants/wall_breaker_v1/ice_armor',
  'colors':{'outline':'#101d42','plate':'#244d8d','edge':'#8ae5ff','shade':'#17345f','mid':'#3973be','accent':'#48ddff','glint':'#e2fbff','wall':'#527ba7','wall_hi':'#a6e5fa'}
 }
}
ANIMS=('charge_stance','morph_ram','impact','recoil_recovery','wall_break_effect')


def load_frames(path):
    frames=[]
    for p in sorted(Path(path).glob('*.png')):
        if '_sheet' in p.name: continue
        im=Image.open(p).convert('RGBA')
        if im.size != (64,64): raise ValueError(f'Expected 64x64: {p} is {im.size}')
        frames.append((p,im))
    if not frames: raise FileNotFoundError(f'No player frames at {path}')
    return frames


def ram(im,c):
    """Add an angular, forward-pointing impact wedge to the front of a Morph Ball."""
    layer=Image.new('RGBA',(64,64),(0,0,0,0)); d=ImageDraw.Draw(layer)
    d.polygon([(34,31),(43,27),(50,30),(59,36),(61,38),(54,44),(44,42),(35,38)],fill=c['outline'])
    d.polygon([(37,32),(44,29),(50,32),(57,36),(59,38),(51,39),(43,38),(37,36)],fill=c['mid'])
    d.polygon([(36,36),(44,39),(53,40),(59,38),(54,43),(44,41),(37,38)],fill=c['plate'])
    d.line([(38,32),(44,30),(49,32),(55,36)],fill=c['edge'],width=1)
    d.line([(42,37),(49,38),(58,38)],fill=c['accent'],width=1)
    d.point((58,37),fill=c['glint'])
    # two inset fasteners make the plate read as a bolted armor module
    d.point((42,35),fill=c['outline']); d.point((47,40),fill=c['outline'])
    return Image.alpha_composite(im,layer)

def charge_guard(im,c,stage):
    """Small reinforced forearm module plus a restrained, growing charge spark."""
    layer=Image.new('RGBA',(64,64),(0,0,0,0)); d=ImageDraw.Draw(layer)
    d.polygon([(40,29),(49,29),(54,32),(54,38),(49,40),(42,38),(39,35)],fill=c['outline'])
    d.polygon([(41,30),(48,30),(52,33),(52,35),(43,35),(40,33)],fill=c['edge'])
    d.polygon([(40,34),(52,35),(52,38),(48,39),(42,37)],fill=c['plate'])
    d.line([(44,36),(49,37),(52,37)],fill=c['accent'],width=1)
    if stage:
        x=54
        for i in range(min(stage,4)):
            d.point((x+i%2,34-i),fill=c['accent'])
        if stage>=4: d.point((59,33),fill=c['glint'])
        if stage>=5: d.line([(56,30),(59,29)],fill=c['accent'],width=1)
    return Image.alpha_composite(im,layer)


def wall_tile(c,crack_stage):
    im=Image.new('RGBA',(64,64),(0,0,0,0)); d=ImageDraw.Draw(im)
    # A marked breakable wall segment, kept separate from player animation.
    d.rectangle((51,20,63,61),fill=c['outline'])
    d.rectangle((53,22,61,59),fill=c['wall'])
    d.line([(54,24),(60,24)],fill=c['wall_hi'],width=1)
    d.line([(54,36),(60,36)],fill=c['outline'],width=1)
    d.line([(54,48),(60,48)],fill=c['outline'],width=1)
    if crack_stage:
        # Crack grows from contact point toward the upper/lower wall edge.
        d.line([(54,40),(57,38),(55,35),(59,32)],fill=c['glint'] if crack_stage>=5 else c['edge'],width=1)
        if crack_stage>=2: d.line([(55,41),(58,43),(56,47),(60,50)],fill=c['edge'],width=1)
        if crack_stage>=4: d.point((52,40),fill=c['accent'])
        if crack_stage>=3: d.point((58,30),fill=c['wall_hi'])
        if crack_stage>=5: d.point((50,46),fill=c['wall_hi'])
        if crack_stage>=6:
            d.line([(55,37),(61,34)],fill=c['glint'],width=1)
            d.line([(55,44),(61,47)],fill=c['glint'],width=1)
        if crack_stage>=7: d.point((48,28),fill=c['accent'])
    return im


def impact_fx(stage,c):
    im=Image.new('RGBA',(64,64),(0,0,0,0)); d=ImageDraw.Draw(im)
    if stage==0: return im
    if stage<=3:
        # Short, readable forward collision burst attached to the ram tip.
        d.point((54,39),fill=c['glint'])
        d.line([(55,37),(59,35)],fill=c['accent'],width=1)
        d.line([(55,41),(59,43)],fill=c['accent'],width=1)
        if stage>=2:
            d.line([(53,35),(56,32)],fill=c['glint'],width=1)
            d.line([(53,44),(56,47)],fill=c['glint'],width=1)
        if stage>=3:
            d.line([(56,39),(61,39)],fill=c['glint'],width=1)
    else:
        # Fragments move away from impact on the recovery frames.
        n=stage-3
        for j in range(n):
            d.rectangle((55+j%2,35-j*2,56+j%2,36-j*2),fill=c['wall_hi'])
            d.rectangle((55+j%2,43+j*2,56+j%2,44+j*2),fill=c['wall'])
    return im

def compose_wall_break(base,c,stage):
    # The destructible wall and its crack sequence are separate effect assets.
    return Image.alpha_composite(base,impact_fx(stage,c))


def save_sheet(frames,path):
    sheet=Image.new('RGBA',(64*len(frames),64),(0,0,0,0))
    for i,im in enumerate(frames): sheet.alpha_composite(im,(i*64,0))
    sheet.save(path)


def create_set(name,cfg):
    out=ROOT/cfg['out']; preview=ROOT/cfg['preview']; source=cfg['source']; c=cfg['colors']
    # Never overwrite existing ability output. A deliberate later revision must be versioned/backed up.
    if out.exists() and any(out.rglob('*.png')):
        raise FileExistsError(f'Wall-breaker outputs already exist; inspect before replacement: {out}')
    base={a:load_frames(source+'/'+a) for a in ('crouch','morph','morph_roll')}
    animations={}
    # Use existing crouch poses with a small progressive forearm charge.
    crouch=[im for _,im in base['crouch']]
    charge_src=[crouch[min(i,len(crouch)-1)] for i in (0,1,2,3,4,4)]
    animations['charge_stance']=[charge_guard(im,c,i) for i,im in enumerate(charge_src)]
    # Five existing roll poses plus an accented held final pose.
    roll=[im for _,im in base['morph_roll']]
    ram_frames=[ram(im,c) for im in roll[:5]]
    last=ram(roll[-1],c); ll=Image.new('RGBA',(64,64),(0,0,0,0)); d=ImageDraw.Draw(ll)
    d.line([(54,35),(60,33)],fill=c['accent'],width=1); d.line([(54,45),(60,47)],fill=c['accent'],width=1)
    ram_frames.append(Image.alpha_composite(last,ll)); animations['morph_ram']=ram_frames
    # Impact sequence: advance through the existing spin, then show wall fracture and fragments.
    impact_src=[ram(roll[min(i,len(roll)-1)],c) for i in (0,1,2,3,4,4)]
    animations['impact']=[compose_wall_break(im,c,i) for i,im in enumerate(impact_src)]
    # Reverse the existing morph transition, then settle into the original crouch recovery poses.
    morph=[im for _,im in base['morph']]
    rec=[ram(morph[3],c),ram(morph[2],c),morph[1],morph[0],crouch[-2],crouch[-1]]
    animations['recoil_recovery']=rec
    animations['wall_break_effect']=[wall_tile(c,i) for i in range(8)]
    out.mkdir(parents=True,exist_ok=True); preview.mkdir(parents=True,exist_ok=True)
    manifest={'schema_version':1,'character_state':name,'ability':'wall_breaker','frame_size_px':[64,64],
      'status':'candidate_v1_review_required','facing':'right','pivot':'inherited from approved source frames; effect layer has no player pivot',
      'source_frames':{'crouch':f"{cfg['source']}/crouch/",'morph':'{0}/morph/'.format(cfg['source']),'morph_roll':f"{cfg['source']}/morph_roll/"},
      'derivation':'approved player frames are copied through in-memory compositing; original normal/ice armor frames are never modified. Ram plate and wall effects are new pixel layers.',
      'animations':{},'gameplay':{'stamina_cost_event':'valid_wall_breaker_impact','stamina_regeneration':'passive via staminaRegenPerSecond','terminal_refill':False}}
    contact=Image.new('RGBA',(8*64,5*86),(13,20,32,255)); draw=ImageDraw.Draw(contact)
    for row,anim in enumerate(ANIMS):
        frames=animations[anim]; sub=out/anim; sub.mkdir(parents=True,exist_ok=True)
        names=[]
        for i,im in enumerate(frames,1):
            fn=f'wall_breaker_{anim}_{i:02d}.png'; im.save(sub/fn); names.append(f'{cfg["out"]}/{anim}/{fn}')
            contact.alpha_composite(im,(i*64-64,row*86+18))
        sheetpath=sub/f'wall_breaker_{anim}_sheet.png'; save_sheet(frames,sheetpath)
        # Palette-correct pixel GIF for review only.
        gifpath=preview/f'wall_breaker_{anim}.gif'
        bg=Image.new('RGBA',(64,64),(13,20,32,255))
        rgb_frames=[Image.alpha_composite(bg,im).convert('RGB') for im in frames]
        palette_src=Image.new('RGB',(64*len(rgb_frames),64),(13,20,32))
        for pi,pf in enumerate(rgb_frames): palette_src.paste(pf,(64*pi,0))
        palette=palette_src.quantize(colors=128,method=Image.Quantize.FASTOCTREE)
        gif_frames=[pf.quantize(palette=palette,dither=Image.Dither.NONE) for pf in rgb_frames]
        gif_frames[0].save(gifpath,save_all=True,append_images=gif_frames[1:],duration=120,loop=0,disposal=2,optimize=False)
        draw.text((3,row*86+2),f'{name} / {anim}',fill=(238,244,232,255))
        manifest['animations'][anim]={'frame_count':len(frames),'frames':names,'spritesheet':str(sheetpath.relative_to(ROOT)),'preview_gif':str(gifpath.relative_to(ROOT)),'is_separate_effect':anim=='wall_break_effect'}
    contactpath=preview/f'wall_breaker_{name}_contact_v001.png'; contact.save(contactpath)
    manifest['contact_sheet']=str(contactpath.relative_to(ROOT))
    (out/'wall_breaker_manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
    (out/'README.md').write_text(f'''# Wall-breaker — {name}\n\n32 frames 64×64 RGBA : charge (6), Morph Ball avec bélier (6), impact (6), récupération (6) et effet fissure/débris (8).\n\nLe manifest `wall_breaker_manifest.json` décrit les frames, planches et aperçus GIF. Les frames sources du joueur restent intactes.\n''')
    print(f'{name}: {sum(x["frame_count"] for x in manifest["animations"].values())} frames -> {out}')


def main():
    for name,cfg in SETS.items(): create_set(name,cfg)

if __name__=='__main__': main()
