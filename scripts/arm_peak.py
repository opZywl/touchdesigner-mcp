S = op('/project1')
S.store('hp', {'h1':0.0,'h2':0.0,'p1':0.0,'p2':0.0,'hd':0.0,'spd':0.0,'frq':0.0,'lvl':0.0,'n':0})

TICK = (
"S=op('/project1'); i=S.op('midline/in1'); n8=S.op('null8'); af=S.op('audiofilter2'); d=S.fetch('hp',None)\n"
"if d is not None:\n"
" d['h1']=max(d['h1'],i['h1:hand_active'].eval())\n"
" d['h2']=max(d['h2'],i['h2:hand_active'].eval())\n"
" d['p1']=max(d['p1'],i['h1:pinch_midpoint:distance'].eval())\n"
" d['p2']=max(d['p2'],i['h2:pinch_midpoint:distance'].eval())\n"
" d['hd']=max(d['hd'],i['hand_distance'].eval())\n"
" d['spd']=max(d['spd'],n8['speed'].eval())\n"
" d['frq']=max(d['frq'],n8['freq'].eval())\n"
" import numpy as _np\n"
" try:\n"
"  a=af.numpyArray(); lvl=float((a**2).mean()**0.5) if a is not None else 0.0\n"
" except Exception:\n"
"  lvl=0.0\n"
" d['lvl']=max(d['lvl'],lvl)\n"
" d['n']=d['n']+1\n"
" S.store('hp',d)\n"
)
# ~30s: 120 ticks a cada 15 frames (0.25s @60fps)
for k in range(1, 121):
    run(TICK, delayFrames=15*k, fromOP=S)
print('ARMED n_ticks=120 ~30s')
