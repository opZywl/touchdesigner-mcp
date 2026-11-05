import json
o={}
eq=op('/project1/zz_eq')
# smile sutil: grave (1-3) e agudo (13-16) +3dB, medios 0
smile={1:3.0,2:2.5,3:1.5,13:1.5,14:2.5,15:3.0,16:3.0}
for i in range(1,17):
    p=getattr(eq.par,'band%d'%i,None)
    if p is not None: p.val = smile.get(i,0.0)
def rms(p):
    x=op(p); a=x.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else -1
o['rms_filter']=rms('/project1/zz_filter')
o['rms_eq']=rms('/project1/zz_eq')
o['bands']=[round(getattr(eq.par,'band%d'%i).eval(),1) for i in [1,2,3,8,14,15,16]]
# se o EQ explodiu/zerou o audio, reverter pra flat
if o['rms_eq']>3*max(o['rms_filter'],0.001) or o['rms_eq']<0.2*max(o['rms_filter'],0.001):
    for i in range(1,17):
        p=getattr(eq.par,'band%d'%i,None)
        if p is not None: p.val=0.0
    o['reverted_flat']=True
else:
    o['reverted_flat']=False
    project.save('C:/Users/lucas/Downloads/AudioMixerNew.toe'); o['save']='ok'
print('EQ2'+json.dumps(o))
