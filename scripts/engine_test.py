import json
def rms(p):
    o=op(p)
    try:
        a=o.numpyArray(); return round(float((a**2).mean()**0.5),5) if a is not None else None
    except Exception: return 'ERR'
sc=op('/project1/zz_speed_ctrl')
mode=str(__import__('json'))  # noop
arg=op('/project1/zz_speed_ctrl')
# qual velocidade aplicar vem de fora
import sys
print('ENG'+json.dumps({'vs':rms('/project1/zz_vs'),'speed':round(sc['speed'].eval(),3)}))
