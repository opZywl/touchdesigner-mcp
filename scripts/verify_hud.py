import json
out={}
tt=op('/project1/zz_modetext'); zm=op('/project1/zz_mode'); hud=op('/project1/zz_hud'); ge=op('/project1/zz_gesture_exec')
# texto em cada modo
zm.par.value0=0
out['text_mode0']=tt.par.text.eval()
out['fontcolorr_mode0']=round(tt.par.fontcolorr.eval(),2)
zm.par.value0=1
out['text_mode1']=tt.par.text.eval()
out['fontcolorr_mode1']=round(tt.par.fontcolorr.eval(),2)
zm.par.value0=0
out['hud_res']=[hud.width,hud.height]
out['textTOP_res']=[tt.width,tt.height]
out['ge_active']=str(ge.par.active.eval())
out['ge_errors']=[str(e)[:80] for e in (ge.errors(recurse=False) if hasattr(ge,'errors') else [])][:3]
out['ge_valuechange']=str(ge.par.valuechange.eval())
print('VH'+json.dumps(out))
