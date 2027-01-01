#!/usr/bin/env python3
"""Read the actual world contract and render a self-contained designer's atlas."""
import argparse
import html
import json
from pathlib import Path
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
def esc(s):
    return html.escape(str(s), quote=True)

def color(value, fallback):
    s=str(value).removeprefix("#")
    return "#"+s if len(s)==6 and all(c in "0123456789abcdefABCDEF" for c in s) else fallback

def room_svg(room,dark,terrain,accent):
    w,h=map(float,room["size"]); floor=h-60
    svg=[f'<svg viewBox="0 0 {w:g} {h:g}" xmlns="http://www.w3.org/2000/svg" aria-label="Plan de la salle">',
         f'<rect width="{w:g}" height="{h:g}" fill="{dark}"/>']
    # Preserve real floor segments rather than imply continuous ground over pits.
    for x,span in room.get("floor_segments",[[0,w]]):
        svg.append(f'<rect x="{x:g}" y="{floor:g}" width="{span:g}" height="60" fill="{terrain}"/><path d="M{x:g} {floor:g}h{span:g}" stroke="{accent}" stroke-width="4"/>')
    for x,y,a,b in room.get("platforms",[]):
        svg.append(f'<rect x="{x:g}" y="{y:g}" width="{a:g}" height="{b:g}" rx="3" fill="{terrain}" stroke="{accent}" stroke-width="3"/>')
    for x,span,clearance in room.get("morph_tunnels",[]):
        svg.append(f'<rect x="{x:g}" y="0" width="{span:g}" height="{floor-clearance:g}" fill="{terrain}" stroke="{accent}" stroke-width="3"/><rect x="{x:g}" y="{floor-clearance:g}" width="{span:g}" height="{clearance:g}" fill="#07161e" stroke="#f6cb82" stroke-width="3"/><text x="{x+span/2:g}" y="{floor-clearance-10:g}" text-anchor="middle" fill="#f6cb82" font-size="18">M</text>')
    for hazard in room.get("hazards",[]):
        x,y,a,b=hazard["rect"]; svg.append(f'<rect x="{x:g}" y="{y:g}" width="{a:g}" height="{b:g}" fill="#f35a60" fill-opacity=".4" stroke="#fd8692" stroke-width="2"/>')
    for x,top,bottom in room.get("ladders",[]):
        svg.append(f'<path d="M{x-10:g} {top-20:g}V{bottom:g} M{x+10:g} {top-20:g}V{bottom:g}" stroke="#afcbd9" stroke-width="4"/>')
        for yy in range(int(top),int(bottom),22):
            svg.append(f'<path d="M{x-10:g} {yy:g}h20" stroke="#afcbd9" stroke-width="3"/>')
    for x,y in room.get("grapple_anchors",[]):
        svg.append(f'<circle cx="{x:g}" cy="{y:g}" r="12" fill="none" stroke="#f6cb82" stroke-width="5"/><text x="{x:g}" y="{y-18:g}" text-anchor="middle" fill="#f6cb82" font-size="20">G</text>')
    for door in room.get("doors",[]):
        x,y=door["x"],door["y"]
        c="#ffc776" if any(door.get(key) for key in ("need","need_archive","clue","boss_need")) else "#a5e8db"
        svg.append(f'<rect x="{x-13:g}" y="{y-42:g}" width="26" height="42" stroke="{c}" fill="{dark}" stroke-width="4"/><text x="{x:g}" y="{y-49:g}" text-anchor="middle" fill="{c}" font-size="24">{esc(door["to"])}</text>')
    for item in room.get("archives",[]):
        svg.append(f'<circle cx="{item["x"]:g}" cy="{item["y"]-9:g}" r="9" fill="#c6a9ff"/>')
    for enemy in room.get("enemies",[]):
        svg.append(f'<circle cx="{enemy["x"]:g}" cy="{enemy.get("y",floor-15):g}" r="12" fill="#ed8595"/>')
    if room.get("boss"):
        svg.append(f'<text x="{w/2:g}" y="{h*.15:g}" text-anchor="middle" fill="#f9b0c2" font-size="32">BOSS · {esc(room["boss"])}</text>')
    sx,sy=room["spawn"]; svg.append(f'<path d="M{sx-10:g} {sy:g}h20M{sx:g} {sy-10:g}v20" stroke="#fff" stroke-width="4"/><title>Arrivée et sorties : plans techniques uniquement</title></svg>')
    return ''.join(svg)

def render(world):
    rooms=world["rooms"]; biomes=world["biomes"]
    out=['<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>ORPHEUS V2 | Atlas de conception</title><style>body{margin:0;background:#081720;color:#e5f3f5;font:16px system-ui,sans-serif}main{max-width:1180px;margin:auto;padding:28px}h1{font-size:clamp(34px,6vw,66px);margin:0;letter-spacing:.11em}h2{border-bottom:1px solid #335968;padding-bottom:8px}p,small{color:#abc6cf}a{color:#87efe3}nav{display:flex;gap:12px;flex-wrap:wrap;margin:25px 0}nav a{border:1px solid #38707b;padding:9px 14px;border-radius:20px;text-decoration:none}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(345px,100%),1fr));gap:18px}article{border:1px solid #31515e;border-radius:12px;background:#102632;overflow:hidden;padding:15px}article h3{margin:0 0 7px}article svg{width:100%;height:auto;background:#0b1c25;border:1px solid #294651;border-radius:8px}ul{padding-left:22px;line-height:1.55}.tag{display:inline-block;padding:3px 8px;border-radius:5px;background:#213e49;color:#e5f3f5;margin:2px}.lock{color:#ffc776}.legend{line-height:1.7}.muted{color:#91a9b5}</style></head><body><main><small>NÉRÉIDE-7 / LOST SIGNAL / ATLAS DE LEVEL DESIGN</small><h1>ORPHEUS</h1>',
         f'<p>{len(biomes)} biomes · {len(rooms)} salles configurées · {sum(bool(r.get("boss")) for r in rooms.values())} salles de boss. Généré depuis le vrai registre, pas une capture du jeu. Rappel : ce plan contient des spoilers.</p>',
         '<div class="legend"><span style="color:#a5e8db">□ sortie libre</span> · <span class="lock">□ passage conditionnel</span> · <span style="color:#c6a9ff">● archive</span> · <span style="color:#ed8595">● ennemi</span> · <span style="color:#fff">+ spawn</span> · <span style="color:#f35a60">▧ danger</span> · <span style="color:#afcbd9">échelle</span> · <span style="color:#f6cb82">○ anneau magnétique</span></div><nav>']
    counts=Counter(r["biome"] for r in rooms.values())
    for name,b in biomes.items():out.append(f'<a href="#{esc(name)}">{esc(b["name"])} ({counts[name]})</a>')
    out.append('</nav>')
    for zone,b in biomes.items():
        out.append(f'<section id="{esc(zone)}"><h2>{esc(b["name"])}</h2><div class="grid">')
        for rid,r in rooms.items():
            if r["biome"]!=zone:continue
            w,h=r["size"]
            out.append(f'<article id="room-{esc(rid)}"><h3>{esc(rid)} · {esc(r["name"])}</h3><small>{w} × {h} unités · {len(r.get("platforms",[]))} plateformes · {len(r.get("ladders",[]))} échelles · {len(r.get("grapple_anchors",[]))} anneaux</small>')
            if r.get("secret"):out.append('<span class="tag">Secret</span>')
            if r.get("boss"):out.append(f'<span class="tag">Boss : {esc(r["boss"])}</span>')
            out.append(room_svg(r,color(b["dark"],"#122632"),color(b["terrain"],"#45616e"),color(b["accent"],"#82f6e1")))
            out.append('<ul>')
            for door in r.get("doors",[]):
                to=door["to"]; need=list(door.get("need",[])); mode=door.get("mode","")
                for key,label in (("need_archive","Archive"),("clue","Indice"),("boss_need","Gardien")):
                    if door.get(key): need.append(label+" : "+str(door[key]))
                out.append(f'<li><a href="#room-{esc(to)}">{esc(to)}</a> · {esc(door.get("label","Sortie"))}'+(f' <span class="lock">— {esc(", ".join(need))}</span>' if need else '')+(f' ({esc(mode)})' if mode else '')+'</li>')
            out.append('</ul></article>')
        out.append('</div></section>')
    out.append('<p>Les rectangles sont la géométrie de gameplay de la campagne alpha et ne représentent pas les graphismes finaux.</p></main></body></html>')
    return ''.join(out)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--world",type=Path,default=ROOT/"data/world.json")
    parser.add_argument("--output",type=Path,required=True,help="Fichier HTML à créer ou remplacer explicitement.")
    args=parser.parse_args()
    world=json.loads(args.world.read_text(encoding="utf-8"))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(render(world),encoding="utf-8")
    print(f"Atlas : {len(world['rooms'])} salles et {len(world['biomes'])} biomes : {args.output}")

if __name__=="__main__":
    main()
