import json
out={}
rec=op('/project1/zz_rec_gest')
if rec:
    a=rec.numpyArray()
    chs=[c.name for c in rec.chans()]
    peaks={}
    for i,nm in enumerate(chs):
        m=round(float(a[i].max()),3)
        if m>0.05: peaks[nm]=m
    out['gesture_peaks_>0.05']=peaks
    out['samples']=int(a.shape[1])
out['mode_now']=op('/project1/zz_mode')['mode'].eval()
out['mode_value0']=op('/project1/zz_mode').par.value0.eval()
# tambem confirmar que o controle FUNCIONA em DJ: forço DJ e mostro as expressoes ativas
print('RG'+json.dumps(out))
