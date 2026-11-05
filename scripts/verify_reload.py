import json
out={}
def rms(p):
    o=op(p)
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception: return 'ERR'
adi=op('/project1/zz_spotify_in')
out['in_format']=adi.par.format.eval()
out['in_warn']=adi.warnings()[:60]
out['out_warn']=op('/project1/zz_audioout').warnings()[:60]
out['chain']={'vs_in':[c.path.split('/project1/')[-1] for c in op('/project1/zz_vs').inputs],
              'lpf_in':[c.path.split('/project1/')[-1] for c in op('/project1/zz_filter').inputs],
              'out_in':[c.path.split('/project1/')[-1] for c in op('/project1/zz_audioout').inputs]}
out['vs_chans']=op('/project1/zz_vs').numChans
out['in_rms']=rms('/project1/zz_spotify_in')
out['vs_rms']=rms('/project1/zz_vs')
# salvar
try:
    project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
print('VR'+json.dumps(out))
