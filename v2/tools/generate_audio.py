#!/usr/bin/env python3
"""Original procedural sound design for ORPHEUS. No sampled or third-party music."""
from array import array
from pathlib import Path
import math
import random
import sys
import wave

BASE=Path(__file__).resolve().parents[1]/"assets"/"audio"
SR=22050
TAU=math.tau

def write_wav(name, samples, peak_limit=.48):
    peak=max(abs(i) for i in samples) or 1
    gain=peak_limit/peak
    arr=array('h',(round(max(-1,min(1,s*gain))*32767) for s in samples))
    if sys.byteorder!='little': arr.byteswap()
    path=BASE/(name+'.wav')
    with wave.open(str(path),'wb') as f:
        f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(arr.tobytes())
    rms=math.sqrt(sum((i*gain)**2 for i in samples)/len(samples))
    print(f'{name}: {len(arr)/SR:.2f}s  peak={peak_limit:.2f}  RMS={rms:.3f}')
def environment(name, seed, base, spread, pulse, grit):
    # All oscillator frequencies are integer cycles/length. The signals and slow
    # amplitude modulations therefore join seamlessly; no melody or rhythmic score.
    length=8.0; n=int(length*SR); rng=random.Random(seed)
    osc=[(round((base*i+spread*rng.random())*length),.15/(i**.9),rng.random()*TAU) for i in range(1,7)]
    osc.extend((rng.randint(240,4200),grit/(1+j*.35),rng.random()*TAU) for j in range(11))
    out=[]
    for i in range(n):
        t=i/n; envelope=.70+.15*math.sin(TAU*pulse*t)+.06*math.sin(TAU*(pulse+2)*t+.8)
        out.append(envelope*sum(a*math.sin(TAU*k*t+p) for k,a,p in osc))
    write_wav(name,out,.30)
def effect(name, duration, freq0, freq1, decay, seed, noise, style, peak=.55):
    rng=random.Random(seed); n=int(SR*duration); out=[]; phase=0; last=0
    for i in range(n):
        t=i/n; freq=freq0+(freq1-freq0)*t*t; phase+=TAU*freq/SR
        # tiny attack and short final fade remove clicks and leave headroom
        env=min(1,i/(SR*.008))*math.exp(-t*decay)*min(1,(n-i-1)/(SR*.018))
        last=.76*last+.24*rng.uniform(-1,1)
        if style=='grain': tone=.62*math.sin(phase)+.23*math.sin(phase*1.71)
        elif style=='alarm': tone=.5*math.sin(phase)+.24*math.sin(phase*2.08)
        else: tone=.7*math.sin(phase)+.13*math.sin(phase*2.0)
        out.append(env*(tone+noise*last))
    write_wav(name,out,peak)
if __name__=="__main__":
    BASE.mkdir(parents=True,exist_ok=True)
    environment('arrival',51,52,7,2,.028)
    environment('organic',73,63,18,3,.048)
    environment('cryo',19,43,35,1,.072)
    environment('core',97,37,11,4,.037)
    effect('fire',.15,410,96,5,8,.35,'grain',.47)
    effect('jump',.19,104,225,4,14,.2,'sine',.34)
    effect('hurt',.25,143,45,5,16,.55,'grain',.38)
    effect('unlock',.40,260,412,3,53,.12,'sine',.40)
    effect('archive',.32,330,510,4,66,.08,'sine',.34)
    effect('boss_warn',.54,104,63,1.9,82,.24,'alarm',.40)
