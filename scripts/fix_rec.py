import json
log={}
r1=op('/project1/zz_rec_in'); n2=op('/project1/null2')
r1.inputConnectors[0].connect(n2)
log['in_chans']=[c.name for c in r1.chans()][:25]
log['n2_now']=[(c.name, round(c.eval(),3)) for c in n2.chans() if c.name in ('h1:hand_active','h2:hand_active','h1:pinch_midpoint:distance','h2:pinch_midpoint:distance','hand_distance')]
print('FIX'+json.dumps(log))
