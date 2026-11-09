#!/usr/bin/env python3
"""Build crisp, editable ORPHEUS HUD/minimap SVG sources and RGBA PNG atlases."""
from __future__ import annotations
import json
import subprocess
from pathlib import Path
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
COL={
 'ink':'#101b2a','deep':'#1d2e42','metal':'#405770','steel':'#90a8bd',
 'orange':'#ef9138','amber':'#ffd05a','red':'#e34d3d','cyan':'#51c7e8',
 'ice':'#8cecff','green':'#4be19a','white':'#f1f5df','muted':'#34465b',
 'dark':'#09131f','secret':'#b765dc'
}

def rect(x,y,w,h,color,stroke=None,sw=1):
    a=f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"'
    if stroke: a+=f' stroke="{stroke}" stroke-width="{sw}"'
    return a+'/>' 

def svg(width,height,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" shape-rendering="crispEdges">{body}</svg>'

def bar_cell(kind,state,w,h):
    body=[rect(0,0,w,h,COL['ink'])]
    frame=COL['orange'] if kind=='health' else COL['cyan'] if kind in ('ice','plasma') else COL['steel']
    body.append(rect(1,1,w-2,h-2,COL['dark'],frame,1))
    body.append(rect(3,3,w-6,h-6,COL['deep']))
    if state in ('locked_empty','hidden_locked'):
        body.extend([rect(7,5,2,3,COL['steel']),rect(6,7,4,4,COL['steel']),rect(5,10,6,1,COL['steel'])])
        if kind=='stamina': body.append(rect(14,5,w-19,2,COL['muted']))
        return ''.join(body)
    levels={'empty':0,'depleted':0,'0':0,'low':2,'25_percent':2,'half':4,'50_percent':4,'75_percent':6,'high':6,'ready':8,'full':8,'damage_flash':8,'release_flash':8,'regeneration':4}
    n=levels[state]
    colors={'health':COL['red'],'stamina':COL['orange'],'ice':COL['cyan'],'plasma':COL['cyan']}
    fill=colors[kind]
    if kind=='health' and state in ('high','full','damage_flash'): fill=COL['amber'] if state=='full' else COL['orange']
    if state=='damage_flash': fill=COL['white']
    if state=='release_flash': fill=COL['ice']
    segw=13; gap=2; x0=5; y0=5; segh=h-10
    for i in range(n):
        sx=x0+i*(segw+gap)
        body.append(rect(sx,y0,segw,segh,fill))
        body.append(rect(sx,y0,segw,1,COL['white']))
    if state=='regeneration':
        body.extend([rect(w-11,4,2,3,COL['green']),rect(w-9,6,2,3,COL['green']),rect(w-7,8,2,3,COL['green'])])
    if state in ('damage_flash','release_flash'):
        body.append(rect(2,2,w-4,h-4,'none',COL['white'],1))
    return ''.join(body)

def bar_sheet(kind,states,w,h):
    body=''
    for row,state in enumerate(states):
        body+=f'<g transform="translate(0 {row*h})">'+bar_cell(kind,state,w,h)+'</g>'
    return svg(w,h*len(states),body)

def minimap_tile(kind):
    c=COL
    b=[rect(0,0,16,16,c['dark'])]
    if kind=='room_discovered':
        b += [rect(1,1,14,14,c['deep'],c['cyan'],1),rect(3,3,10,10,c['metal'])]
    elif kind=='room_undiscovered':
        b += [rect(1,1,14,14,c['dark'],c['muted'],1),rect(3,3,2,2,c['muted']),rect(8,3,2,2,c['muted']),rect(3,8,2,2,c['muted']),rect(8,8,2,2,c['muted'])]
    elif kind=='current_room':
        b += [rect(1,1,14,14,c['deep'],c['green'],2),rect(4,4,8,8,c['metal'])]
    elif kind=='player_marker':
        b += ['<path d="M8 2 L14 13 L8 10 L2 13 Z" fill="'+c['white']+'" stroke="'+c['cyan']+'" stroke-width="1"/>']
    elif kind=='door_locked':
        b += [rect(2,2,12,12,c['deep'],c['orange'],1),rect(6,5,4,6,c['orange']),rect(7,3,2,3,c['amber'])]
    elif kind=='door_open':
        b += [rect(2,2,12,12,c['deep'],c['cyan'],1),rect(6,4,4,8,c['dark']),rect(6,4,1,8,c['steel'])]
    elif kind=='elevator':
        b += [rect(3,1,10,14,c['deep'],c['steel'],1),rect(5,4,6,8,c['metal']),rect(7,5,2,2,c['cyan']),rect(7,9,2,2,c['cyan'])]
    elif kind=='save_point':
        b += [rect(3,3,10,10,c['deep'],c['green'],1),rect(6,6,4,4,c['green']),rect(7,1,2,2,c['white'])]
    elif kind=='secret_hint':
        b += ['<path d="M8 1 L15 8 L8 15 L1 8 Z" fill="'+c['deep']+'" stroke="'+c['secret']+'" stroke-width="1"/>',rect(7,7,2,2,c['secret'])]
    elif kind=='boss_room':
        b += [rect(1,1,14,14,c['deep'],c['red'],2),rect(4,4,8,8,c['ink']),rect(6,6,4,4,c['red'])]
    return ''.join(b)

def weapon_tile(kind):
    c=COL
    b=[rect(0,0,16,16,c['dark'])]
    if kind=='plasma_cannon_icon':
        b += [rect(1,6,5,4,c['orange']),rect(5,4,7,8,c['metal'],c['steel'],1),rect(11,6,4,4,c['cyan']),rect(7,12,3,2,c['steel'])]
    elif kind=='missile_icon':
        b += ['<path d="M2 8 L10 3 L14 8 L10 13 Z" fill="'+c['steel']+'" stroke="'+c['white']+'" stroke-width="1"/>',rect(3,7,7,2,c['cyan'])]
    elif kind=='ammo_pickup_icon':
        b += [rect(4,3,8,10,c['orange'],c['amber'],1),rect(6,5,4,6,c['amber']),rect(7,1,2,2,c['white'])]
    else:
        digit=int(kind[-1])
        segments={
         0:'ab cdef'.replace(' ',''),1:'bc',2:'abdeg',3:'abcdg',4:'bcfg',
         5:'acdfg',6:'acdefg',7:'abc',8:'abcdefg',9:'abcdfg'
        }[digit]
        coords={'a':(5,3,6,1),'b':(11,4,1,4),'c':(11,9,1,4),'d':(5,13,6,1),'e':(4,9,1,4),'f':(4,4,1,4),'g':(5,8,6,1)}
        for seg in segments:
            x,y,w,h=coords[seg]; b.append(rect(x,y,w,h,c['white']))
    return ''.join(b)

def build_atlas(source_rel,runtime_rel,stem,body,width,height,metadata):
    src=ROOT/source_rel; outdir=ROOT/runtime_rel
    src.mkdir(parents=True,exist_ok=True); outdir.mkdir(parents=True,exist_ok=True)
    svg_path=src/f'{stem}.svg'; png_path=outdir/f'{stem}.png'; json_path=outdir/f'{stem}.json'
    existing=[p.exists() for p in (svg_path,png_path,json_path)]
    if all(existing):
        print('already generated; keeping:',png_path.relative_to(ROOT))
        return
    if any(existing):
        raise FileExistsError(f'Incomplete existing UI asset; inspect before replacing: {stem}')
    svg_path.write_text(svg(width,height,body))
    subprocess.run(['convert','-background','none',str(svg_path),f'PNG32:{png_path}'],check=True)
    with Image.open(png_path) as im:
        rgba=im.convert('RGBA')
    rgba.save(png_path)
    metadata.update({'source_svg':str(svg_path.relative_to(ROOT)),'spritesheet':str(png_path.relative_to(ROOT)),'sheet_size_px':[width,height]})
    json_path.write_text(json.dumps(metadata,indent=2,ensure_ascii=False)+'\n')
    print(png_path.relative_to(ROOT),width,height)

def main():
    bars=[
      ('health','health_bar_v001',['empty','low','half','high','full','damage_flash'],128,16,'hud/health'),
      ('stamina','stamina_bar_v001',['locked_empty','ready','75_percent','50_percent','25_percent','empty','regeneration'],128,12,'hud/stamina'),
      ('ice','ice_armor_bar_v001',['hidden_locked','full','75_percent','50_percent','25_percent','depleted','damage_flash'],128,12,'hud/ice_armor'),
      ('plasma','plasma_charge_bar_v001',['hidden_locked','0','25_percent','50_percent','75_percent','full','release_flash'],128,12,'hud/plasma_charge')]
    for kind,stem,states,w,h,sub in bars:
        build_atlas(f'assets/character-pipeline/sources/ui/{sub}',f'assets/sprites/ui/{sub}',stem,bar_sheet(kind,states,w,h),w,h*len(states),{'asset_id':stem,'cell_size_px':[w,h],'states':states,'row_order':'top_to_bottom','state_count':len(states),'notes':'Transparent, crisp-edge sprite atlas; no gameplay code or timing values embedded.'})
    minimap=['room_discovered','room_undiscovered','current_room','player_marker','door_locked','door_open','elevator','save_point','secret_hint','boss_room']
    body=''.join(f'<g transform="translate({(i%5)*16} {(i//5)*16})">{minimap_tile(k)}</g>' for i,k in enumerate(minimap))
    build_atlas('assets/character-pipeline/sources/ui/minimap','assets/sprites/ui/minimap','minimap_tiles_v001',body,80,32,{'asset_id':'minimap_tiles','tile_size_px':[16,16],'modules':minimap,'columns':5,'rows':2,'notes':'Room map must hide undiscovered rooms; icons are visual keys, not a final map layout.'})
    weapons=['plasma_cannon_icon','missile_icon','ammo_pickup_icon','digit_0','digit_1','digit_2','digit_3','digit_4']
    body=''.join(f'<g transform="translate({i*16} 0)">{weapon_tile(k)}</g>' for i,k in enumerate(weapons))
    build_atlas('assets/character-pipeline/sources/ui/hud/weapons','assets/sprites/ui/hud/weapons','weapon_missile_atlas_v001',body,16*len(weapons),16,{'asset_id':'weapon_missile_panel','cell_size_px':[16,16],'modules':weapons,'columns':len(weapons),'rows':1,'missile_capacity':4,'ammo_count_separate_from_unlock':True})
    (ROOT/'assets/sprites/ui/README.md').write_text('# ORPHEUS UI sprite atlases v1\n\nHUD and minimap sheets are crisp-edge RGBA atlases with editable SVG source files and JSON manifests. The assets define states and symbols only; gameplay values, HUD anchor, life segments, endurance capacity/rate, and final map layout remain code/design parameters.\n')

if __name__=='__main__': main()
