import json
def rms(p):
    o=op(p); a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else -1
print('VS'+json.dumps({'spotify_in':rms('/project1/zz_spotify_in'),'vs':rms('/project1/zz_vs'),'vs_chans':op('/project1/zz_vs').numChans,'source':op('/project1/zz_source')['source'].eval()}))
