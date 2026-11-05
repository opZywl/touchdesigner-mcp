import json
out={}
cb=op('/project1/zz_vs_callbacks')
CODE = (
"def onCook(scriptOp):\n"
"\tscriptOp.clear()\n"
"\tif not scriptOp.inputs:\n"
"\t\treturn\n"
"\tinp = scriptOp.inputs[0]\n"
"\ta = inp.numpyArray()\n"
"\tif a is None:\n"
"\t\treturn\n"
"\ttry:\n"
"\t\tscriptOp.rate = inp.rate\n"
"\texcept Exception:\n"
"\t\tpass\n"
"\tscriptOp.copyNumpyArray(a)\n"
)
cb.text = CODE
# conectar Spotify -> zz_vs
vs=op('/project1/zz_vs')
vs.inputConnectors[0].connect(op('/project1/zz_spotify_in'))
out['cb_set']=True
# medir
def rms(o):
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception as e: return 'ERR:'+repr(e)[:30]
out['in_rms']=rms(op('/project1/zz_spotify_in'))
out['vs_rms']=rms(vs)
out['vs_rate']=vs.rate
out['vs_chans']=vs.numChans
out['vs_samples']=vs.numSamples
out['vs_errors']=[str(e)[:70] for e in (vs.errors(recurse=False) if hasattr(vs,'errors') else [])][:2]
print('VP'+json.dumps(out))
