import json
def rms(p):
    o=op(p)
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception: return 'ERR'
out={}
out['in_rms']=rms('/project1/zz_spotify_in')
out['vs_rms']=rms('/project1/zz_vs')
out['speed_chan']=[c.name for c in op('/project1/zz_speed_ctrl').chans()]
out['chain_ok']= [c.path.split('/project1/')[-1] for c in op('/project1/zz_filter').inputs]==['zz_vs'] and [c.path.split('/project1/')[-1] for c in op('/project1/zz_vs').inputs]==['zz_spotify_in']
try:
    project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
print('SV2'+json.dumps(out))
