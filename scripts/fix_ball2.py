import json
out={}
b=op('/project1/zz_ball')
def ts(pn,v):
    try: setattr(b.par,pn,v); return True
    except Exception: return False
# canto superior direito, raio visivel, unidade fraction
ts('radiusunit','fraction'); ts('radiusx',0.045); ts('radiusy',0.08)
ts('centerx',0.9); ts('centery',0.85); ts('fillalpha',1.0)
# restaurar cores por modo/acao
ET=("(int(op('zz_mode').fetch('flash_type',0)) "
    "if (absTime.frame - op('zz_mode').fetch('flash_frame',-9999.0) < 45 and int(op('zz_mode').fetch('flash_type',0)) >= 2) "
    "else (1 if op('zz_mode')['mode']>0.5 else 0))")
b.par.fillcolorr.expr="[1.0,0.1,0.1,0.6]["+ET+"]"
b.par.fillcolorg.expr="[0.15,1.0,0.4,0.2]["+ET+"]"
b.par.fillcolorb.expr="[0.1,0.2,1.0,1.0]["+ET+"]"
try: b.cook(force=True)
except Exception: pass
a=b.numpyArray(); out['ball_mean']=round(float(a.mean()),4) if a is not None else -1
# atualizar a janela F1
w=op('/project1/win_fullscreen')
w.par.winop='zz_view'
for pn in ['setperform','winopen']:
    if hasattr(w.par,pn):
        try: w.par[pn].pulse()
        except Exception: pass
def m(p):
    o=op(p); a=o.numpyArray(); return round(float(a.mean()),4) if a is not None else -1
out['zz_view_mean']=m('/project1/zz_view')
try: project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); out['save']='ok'
except Exception as e: out['save']='ERR:'+repr(e)
print('FB2'+json.dumps(out))
