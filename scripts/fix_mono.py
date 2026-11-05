import json
out={}
mono=op('/project1/zz_mono')
out['chanop_menu']=list(mono.par.chanop.menuNames)
# achar a opcao de media
target=None
for cand in ['average','avg','mean']:
    if cand in mono.par.chanop.menuNames: target=cand; break
if target:
    mono.par.chanop=target
out['chanop_set']=mono.par.chanop.eval()
try: mono.cook(force=True)
except Exception: pass
out['mono_chans']=mono.numChans
asp=op('/project1/audiospect1')
try: asp.cook(force=True)
except Exception: pass
out['asp_chans']=asp.numChans
print('FM2'+json.dumps(out))
