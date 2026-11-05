import json
o={}
cb=op('/project1/zz_vs_callbacks')
t=cb.text
new=t.replace('PRIME_S = 1.0','PRIME_S = 3.0')
cb.text=new
o['changed']= 'PRIME_S = 3.0' in cb.text
o['old_had_1']= 'PRIME_S = 1.0' in t
# tambem aumentar a folga minima (lo) pra nao chegar perto demais do ao-vivo: 0.2s -> 0.5s
o['lo_present']= 'lo = int(0.2 * rate)' in cb.text
if 'lo = int(0.2 * rate)' in cb.text:
    cb.text=cb.text.replace('lo = int(0.2 * rate)','lo = int(0.5 * rate)')
    o['lo_changed']=True
project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); o['save']='ok'
print('D3'+json.dumps(o))
