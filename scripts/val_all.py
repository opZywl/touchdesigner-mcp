import json
o={}
def rms(p):
    x=op(p); a=x.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else -1
# Lag
o['zz_ctrl_chans']=[c.name for c in op('/project1/zz_ctrl').chans()]
o['lag_chans']=[c.name for c in op('/project1/zz_ctrl_lag').chans()]
o['speed_reads_lag']= 'zz_ctrl_lag' in op('/project1/zz_audiotest').par.speed.expr
o['freq_reads_lag']= 'zz_ctrl_lag' in op('/project1/zz_filter').par.cutofffrequency.expr
o['vol_reads_lag']= 'zz_ctrl_lag' in op('/project1/zz_audioout').par.volume.expr
o['engine_reads_lag']= 'zz_ctrl_lag' in op('/project1/zz_vs_callbacks').text
# defaults sem maos
o['speed_def']=round(op('/project1/zz_audiotest').par.speed.eval(),3)
o['freq_def']=round(op('/project1/zz_filter').par.cutofffrequency.eval(),0)
o['vol_def']=round(op('/project1/zz_audioout').par.volume.eval(),3)
# visual + keys
o['zz_visual']=op('/project1/zz_visual')['v'].eval()
o['keys']=op('/project1/zz_okey').par.keys.eval()
t=op('/project1/zz_okey_exec').text
o['exec_okbc']=all(x in t for x in ["ko","kk","kb","kc"])
# calib
o['zz_calib_neutral']=round(op('/project1/zz_calib')['neutral'].eval(),3)
o['speed_uses_calib']= 'zz_calib' in op('/project1/zz_ctrl').par.value0.expr
# meters + indicador
o['indicator']=op('/project1/zz_modetext').par.text.eval()[:60]
# audio chain intacto
o['in_warn']=op('/project1/zz_spotify_in').warnings()[:30]
o['out_warn']=op('/project1/zz_audioout').warnings()[:30]
o['filter_in']=[c.path.split('/project1/')[-1] for c in op('/project1/zz_filter').inputs]
o['kanye_rms']=rms('/project1/zz_audiotest')
o['filter_rms']=rms('/project1/zz_filter')
print('ALL'+json.dumps(o))
