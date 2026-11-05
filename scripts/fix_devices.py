import json
out={}
def setdev(path, match, avoid=None):
    o=op(path)
    if not o: return 'MISSING'
    names=list(o.par.device.menuNames); labels=list(o.par.device.menuLabels)
    chosen=None
    for nm,lb in zip(names,labels):
        if match in lb and (avoid is None or avoid not in lb):
            chosen=nm; break
    res={'labels':labels,'names_sample':names[:6]}
    if chosen is not None:
        o.par.device=chosen
        res['set_to_name']=chosen
        res['warn_after']=o.warnings()[:120]
    else:
        res['set_to_name']='NAO ACHOU match='+match
    return res

out['zz_spotify_in']=setdev('/project1/zz_spotify_in','CABLE Output')
out['zz_audioout']=setdev('/project1/zz_audioout','Realtek')
out['zz_tmp_out']=setdev('/project1/zz_tmp_out','CABLE Input')
print('FX'+json.dumps(out))
