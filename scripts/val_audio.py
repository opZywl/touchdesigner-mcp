import json
def rms(p):
    o=op(p)
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else -1
    except Exception: return -2
o={}
o['in_warn']=op('/project1/zz_spotify_in').warnings()[:60]
o['out_warn']=op('/project1/zz_audioout').warnings()[:60]
o['out_device']=op('/project1/zz_audioout').par.device.eval()
o['out_active']=str(op('/project1/zz_audioout').par.active.eval())
o['spotify_in_rms']=rms('/project1/zz_spotify_in')
o['vs_rms']=rms('/project1/zz_vs')
o['vs_chans']=op('/project1/zz_vs').numChans
o['kanye_rms']=rms('/project1/zz_audiotest')
o['kanye_play']=str(op('/project1/zz_audiotest').par.play.eval())
o['filter_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_filter').inputs]
o['audioout_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_audioout').inputs]
o['filter_out_rms']=rms('/project1/zz_filter')
print('VAL'+json.dumps(o))
