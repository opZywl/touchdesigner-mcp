import json
out={}
zt=op('/project1/zz_audiotest')
# DJ/musical: pinca fechada(0)=0.5x, meio(0.035)=1.0x, aberta(0.07)=2.0x ; exponencial base 4
spd = ("1.0 if op('null2')['h1:hand_active'] < 0.5 "
       "else max(0.5, min(2.0, 0.5 * (4 ** (op('null2')['h1:pinch_midpoint:distance'] / 0.07))))")
zt.par.speed.expr = spd
out['speed_expr']=zt.par.speed.expr
out['speed_mode']=zt.par.speed.mode.name
out['eval_no_hands']=round(zt.par.speed.eval(),3)
# simular alguns valores de pinca pra mostrar a curva
import math
def f(d): return max(0.5, min(2.0, 0.5*(4**(d/0.07))))
out['curva']={'fechada_0.00':round(f(0.0),2),'leve_0.02':round(f(0.02),2),
              'meio_0.035':round(f(0.035),2),'tipico_0.056':round(f(0.056),2),
              'aberta_0.07':round(f(0.07),2),'max_0.10':round(f(0.10),2)}
print('DJ'+json.dumps(out))
