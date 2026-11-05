import json
out={}
# reset trails
for nm in ['zz_rec_in','zz_rec_n8']:
    o=op('/project1/'+nm)
    if o and hasattr(o.par,'reset'):
        try: o.par.reset.pulse(); out[nm+'_reset']='ok'
        except Exception as e: out[nm+'_reset']='ERR:'+repr(e)
# raw hands DAT landmark count
h=op('/project1/MediaPipe/hands')
if h:
    try:
        j=json.loads(h.text)
        gr=j.get('gestureResults',{})
        out['landmarks_count']=len(gr.get('landmarks',[]))
        out['handedness']=gr.get('handedness',[]) or gr.get('handednesses',[])
    except Exception as e: out['hands_parse']='ERR:'+repr(e)
# hand_tracking: where does h2 come from? check select2/handedness DATs
for p in ['/project1/hand_tracking/handedness0','/project1/hand_tracking/handedness2',
          '/project1/hand_tracking/landmarks0','/project1/hand_tracking/landmarks1']:
    d=op(p)
    if d:
        out['DAT:'+p.split('/')[-1]]=('rows='+str(d.numRows)+' len='+str(len(d.text)))
print('RD'+json.dumps(out))
