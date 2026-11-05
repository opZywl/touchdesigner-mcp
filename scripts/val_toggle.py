import json
o={}
s=op('/project1/zz_source'); asw=op('/project1/zz_src_sw'); vsw=op('/project1/zz_vis_sw')
o['source_exists']=bool(s)
o['okey_keys']=op('/project1/zz_okey').par.keys.eval() if op('/project1/zz_okey') else '?'
o['okey_active']=str(op('/project1/zz_okey').par.active.eval()) if op('/project1/zz_okey') else '?'
o['oexec_active']=str(op('/project1/zz_okey_exec').par.active.eval()) if op('/project1/zz_okey_exec') else '?'
o['oexec_toggles']= ('zz_source' in op('/project1/zz_okey_exec').text) if op('/project1/zz_okey_exec') else False
orig=s.par.value0.eval()
s.par.value0=1
o['spotify_src_idx']=asw.par.index.eval(); o['spotify_vis_idx']=vsw.par.index.eval()
s.par.value0=0
o['local_src_idx']=asw.par.index.eval(); o['local_vis_idx']=vsw.par.index.eval()
s.par.value0=orig
o['restored']=s.par.value0.eval()
print('VAL'+json.dumps(o))
