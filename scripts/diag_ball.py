import json
out={}
b=op('/project1/zz_ball')
a=b.numpyArray()
out['ball_mean']=round(float(a.mean()),4) if a is not None else 'none'
out['ball_std']=round(float(a.std()),4) if a is not None else 'none'
out['ball_res']=[b.width,b.height]
# params relevantes
for pn in ['fillalpha','fillcolorr','fillcolorg','fillcolorb','radiusx','radiusy','radiusunit','centerx','centery','centerunit','bgcolora','antialias']:
    if hasattr(b.par,pn):
        try: out[pn]=round(b.par[pn].eval(),4) if not isinstance(b.par[pn].eval(),str) else b.par[pn].eval()
        except Exception as e: out[pn]='ERR'
print('DB'+json.dumps(out))
