import json
out={}
b=op('/project1/zz_ball')
# teste: grande, centralizado, fraction
def tryset(pn,v):
    try: setattr(b.par,pn,v); return True
    except Exception: return False
tryset('radiusunit','fraction')
tryset('radiusx',0.3); tryset('radiusy',0.3)
tryset('centerx',0.5); tryset('centery',0.5)
tryset('fillalpha',1.0)
# fixar cor verde constante pro teste
for pn in ['fillcolorr','fillcolorg','fillcolorb']:
    try: b.par[pn].mode=b.par[pn].mode.__class__.CONSTANT if False else b.par[pn].mode
    except Exception: pass
try:
    b.par.fillcolorr.expr='0.0'; b.par.fillcolorg.expr='1.0'; b.par.fillcolorb.expr='0.0'
except Exception: pass
b.cook(force=True)
a=b.numpyArray()
out['mean_centered_big']=round(float(a.mean()),4) if a is not None else -1
out['radiusunit']=b.par.radiusunit.eval()
print('TC'+json.dumps(out))
