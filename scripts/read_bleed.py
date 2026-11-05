import json
o={}
r=op('/project1/zz_rec_bleed')
if r:
    a=r.numpyArray(); chs=[c.name for c in r.chans()]
    def mx(nm):
        return round(float(a[chs.index(nm)].max()),4) if nm in chs else None
    for nm in ['h1:hand_active','h2:hand_active','h1:pinch_midpoint:distance','h2:pinch_midpoint:distance','h1:Leftness','h1:Rightness','h2:Leftness','h2:Rightness']:
        o[nm]=mx(nm)
    o['samples']=int(a.shape[1])
print('RB'+json.dumps(o))
