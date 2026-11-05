import json
out={}
def rms(p):
    o=op(p)
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception: return 'ERR'
# devices
adi=op('/project1/zz_spotify_in'); zo=op('/project1/zz_audioout')
out['in_dev_warn']=adi.warnings()[:50]
out['out_dev_warn']=zo.warnings()[:50]
out['in_format']=adi.par.format.eval()
out['in_rms']=rms('/project1/zz_spotify_in')
out['vs_rms']=rms('/project1/zz_vs'); out['vs_chans']=op('/project1/zz_vs').numChans
# chain
out['chain']={'vs':[c.path.split('/project1/')[-1] for c in op('/project1/zz_vs').inputs],
              'lpf':[c.path.split('/project1/')[-1] for c in op('/project1/zz_filter').inputs],
              'out':[c.path.split('/project1/')[-1] for c in zo.inputs]}
# expressoes (sao por mao + mode?)
out['speed_expr_has_hand']= 'null2' in op('/project1/zz_speed_ctrl').par.value0.expr and 'zz_mode' in op('/project1/zz_speed_ctrl').par.value0.expr
out['freq_expr_has_hand']= 'null2' in op('/project1/zz_filter').par.cutofffrequency.expr
out['vol_expr_has_hand']= 'null2' in zo.par.volume.expr
# gesto
ge=op('/project1/zz_gesture_exec')
out['gesture_active']= str(ge.par.active.eval()) if ge else 'MISSING'
out['gesture_has_track']= 'Pointing_Up' in ge.text if ge else False
out['mode']=op('/project1/zz_mode')['mode'].eval()
# teclado sumiu?
out['keyboard_gone']= all(op('/project1/'+n) is None for n in ['zz_keys','zz_lpf_ctrl','zz_vol_ctrl'])
print('VA'+json.dumps(out))
