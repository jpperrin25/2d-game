#!/usr/bin/env python3
"""Normalize a generated Zone 1 PNG to an exact, aspect-matched pixel size."""
import argparse
from pathlib import Path
from PIL import Image
import hashlib

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('source',type=Path)
    ap.add_argument('destination',type=Path)
    ap.add_argument('--size',required=True,help='target WIDTHxHEIGHT, e.g. 32x32')
    ap.add_argument('--filter',choices=('nearest','lanczos'),default='nearest')
    a=ap.parse_args()
    if a.destination.exists(): raise SystemExit(f'Refusing to overwrite existing file: {a.destination}')
    try: w,h=(int(v) for v in a.size.lower().split('x',1))
    except Exception: raise SystemExit('--size must be WIDTHxHEIGHT')
    if w<=0 or h<=0: raise SystemExit('Target dimensions must be positive')
    a.destination.parent.mkdir(parents=True,exist_ok=True)
    im=Image.open(a.source).convert('RGBA')
    if im.width*h != im.height*w:
        raise SystemExit(f'Aspect mismatch: source {im.size}, requested {w}x{h}; crop or pad first, do not stretch.')
    filt=Image.Resampling.NEAREST if a.filter=='nearest' else Image.Resampling.LANCZOS
    im=im.resize((w,h),filt)
    im.save(a.destination)
    digest=hashlib.sha256(a.destination.read_bytes()).hexdigest()
    print(f'{a.destination}: {w}x{h} RGBA; filter={a.filter}; sha256={digest}')

if __name__=='__main__': main()
