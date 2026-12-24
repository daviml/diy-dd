import re,sys,time; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[1])); import dd
DUR=float(sys.argv[1]) if len(sys.argv)>1 else 60
o=dd.ODrive(); f=o.le; A='axis0.'
def num(p):
    try: return float(f(p))
    except ValueError: return None
def er(): return [f(p) for p in('error',A+'error',A+'motor.error',A+'encoder.error',A+'controller.error')]
v=num('vbus_voltage'); g=[f(A+'encoder.is_ready'),f(A+'motor.is_calibrated'),f(A+'current_state')]; tq=num(A+'controller.input_torque'); lim=num(A+'motor.config.current_lim')
print('antes',v,er(),g,'torque',tq,'lim',lim)
if not 16<v<20 or er()!=['0']*5 or g!=['1','1','1'] or lim!=5 or abs(tq)>1.2: sys.exit('NAO INICIADO')
log=[]; ab=''; st='?'
try:
    o.manda(f'w {A}requested_state 8',.05); t=time.time(); time.sleep(.1)
    while time.time()-t<DUR:
        st=f(A+'current_state'); w=num(A+'encoder.vel_estimate'); b=num('vbus_voltage')
        if st!='8': ab='saiu da malha'; break
        if w is None or b is None: continue
        if abs(w)>3.0: ab='velocidade %.2f'%w; break
        if b>21.5: ab='tensao %.1f'%b; break
        m=re.search(r'\|(-?[\d.]+)\]',o.manda('axis.pos?',.15)); i=num(A+'motor.current_control.Iq_measured')
        if m and i is not None: log.append((time.time()-t,float(m[1]),w,i,b))
finally:
    o.manda(f'w {A}requested_state 1',.05); time.sleep(.2); st=f(A+'current_state')
print('cortado:',ab or 'nao','| estado final',st,'| erros',er(),'| %d leituras'%len(log),'| placa',f(A+'motor.fet_thermistor.temperature'))
if log:
    print('pos %.0f a %.0f | vel max %.2f | Iq max %.2f A | vbus %.2f a %.2f'%(min(x[1] for x in log),max(x[1] for x in log),max(abs(x[2]) for x in log),max(abs(x[3]) for x in log),min(x[4] for x in log),max(x[4] for x in log)))
    for x in log[:10]+log[10::max(1,len(log)//30)]: print('%.1fs pos %+6.1f vel %+.2f Iq %+.2f %.2fV'%x)
