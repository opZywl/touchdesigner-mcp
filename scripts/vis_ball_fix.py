import json
out = {}

# 1) audiospect MONO: processar so o 1o canal (visualizer voltou pro normal)
asp = op('/project1/audiospect1')
ch0 = op('/project1/zz_spotify_in').chans()[0].name
try:
    asp.par.scope = ch0
    out['audiospect_scope'] = asp.par.scope.eval()
except Exception as e:
    out['scope_err'] = repr(e)[:50]
out['audiospect_chans_after'] = asp.numChans

# 2) bola PERSISTENTE: sempre visivel, cor = modo atual; pulso na troca; azul/roxo na faixa
ball = op('/project1/zz_ball')
ET = ("(int(op('zz_mode').fetch('flash_type',0)) "
      "if (absTime.frame - op('zz_mode').fetch('flash_frame',-9999.0) < 45 and int(op('zz_mode').fetch('flash_type',0)) >= 2) "
      "else (1 if op('zz_mode')['mode']>0.5 else 0))")
ball.par.fillcolorr.expr = "[1.0,0.1,0.1,0.6][" + ET + "]"
ball.par.fillcolorg.expr = "[0.15,1.0,0.4,0.2][" + ET + "]"
ball.par.fillcolorb.expr = "[0.1,0.2,1.0,1.0][" + ET + "]"

# opacity: base sempre visivel (0.8) + pulso pra 1.0 quando muda
lvl = op('/project1/zz_ball_op')
lvl.par.opacity.expr = "0.8 + 0.2*max(0.0, 1.0 - (absTime.frame - op('zz_mode').fetch('flash_frame',-9999.0))/25.0)"

out['fill_r']=ball.par.fillcolorr.expr[:40]
out['opacity']=lvl.par.opacity.expr[:40]
try: project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
print('VBF'+json.dumps(out))
