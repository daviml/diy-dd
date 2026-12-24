import sys,time; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[1])); import dd
o=dd.ODrive(); t=time.time(); u=None
while time.time()-t<900:
    r=(o.manda('axis.pos?',.2),o.le('axis0.encoder.pos_estimate'),o.le('axis0.controller.input_torque'),o.le('axis0.current_state'))
    if r!=u: print('%.2f'%(time.time()-t),*r,flush=True); u=r
