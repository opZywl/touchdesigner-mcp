o=op('/project1/zz_spotify_in')
a=o.numpyArray()
import math
print('RMS%.5f'%(float((a**2).mean()**0.5) if a is not None else -1))
