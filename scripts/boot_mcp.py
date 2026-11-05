import json
def m(p):
    o=op(p)
    if not o: return 'MISS'
    a=o.numpyArray(); return round(float(a.mean()),4) if a is not None else -1
def rms(p):
    o=op(p)
    if not o: return 'MISS'
    a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else -1
o={}
# ops presentes
o['ops']={n:bool(op('/project1/'+n)) for n in ['zz_audiotest','zz_vs','zz_src_sw','zz_filter','zz_eq','zz_dist','zz_audioout','zz_hands','zz_ctrl_lag','zz_mode','zz_source','zz_okey','zz_gesture_exec','zz_view']}
# audio: dispositivos OK?
o['in_warn']=op('/project1/zz_spotify_in').warnings()[:30] if op('/project1/zz_spotify_in') else 'MISS'
o['out_warn']=op('/project1/zz_audioout').warnings()[:30] if op('/project1/zz_audioout') else 'MISS'
o['kanye_rms']=rms('/project1/zz_audiotest')
o['filter_rms']=rms('/project1/zz_filter')
# camera
o['video']=m('/project1/MediaPipe/video')
o['source']=op('/project1/zz_source')['source'].eval() if op('/project1/zz_source') else '?'
o['mode']=op('/project1/zz_mode')['mode'].eval() if op('/project1/zz_mode') else '?'
# garantir F1 -> zz_view
w=op('/project1/win_fullscreen')
if w:
    w.par.winop='zz_view'
    for pn in ['setperform','winopen']:
        if hasattr(w.par,pn):
            try: w.par[pn].pulse()
            except Exception: pass
    o['winop']=str(w.par.winop.eval())
print('BOOT'+json.dumps(o))
