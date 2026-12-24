import sys,time; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[1]))
import dd
o=dd.ODrive(); t=time.time(); u=None
while time.time()-t<900:
    r=[o.le('axis0.encoder.'+p) for p in('shadow_count','count_in_cpr','index_found')]
    if r!=u: print('%.2f'%(time.time()-t),*r,flush=True); u=r
