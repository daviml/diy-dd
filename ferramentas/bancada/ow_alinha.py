import sys,time; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[1]))
import dd
o=dd.ODrive(); f=o.le; A='axis0.'
def num(p):
    try: return float(f(p))
    except ValueError: return None
def erros(): return [f(p) for p in('error',A+'error',A+'motor.error',A+'encoder.error')]
v=num('vbus_voltage'); lim=[num(A+p) for p in('motor.config.current_lim','motor.config.calibration_current','motor.config.pole_pairs','encoder.config.cpr','encoder.config.use_index')]
print('antes',v,erros(),lim,'indice',f(A+'encoder.index_found'))
if not 16<v<20 or erros()!=['0']*4 or lim!=[5,5,15,4096,1] or f(A+'encoder.index_found')!='1' or f(A+'current_state')!='1': sys.exit('NAO INICIADO')
def roda(est,maxt,maxc=None):
    c0=num(A+'encoder.shadow_count'); o.manda(f'w {A}requested_state {est}',.1)
    if maxc:
        time.sleep(.25); n=num(A+'encoder.shadow_count'); d=n-c0
        if abs(d-4096*round(d/4096))>400: o.manda(f'w {A}requested_state 1',.1); sys.exit('PAREI: salto estranho %s'%d)
        print('reajuste da contagem',d); c0=n
    t=time.time(); log=[]; ab=''; st='?'
    try:
        while time.time()-t<maxt:
            time.sleep(.04); st=f(A+'current_state'); c=num(A+'encoder.shadow_count'); b=num('vbus_voltage')
            if None in(c,b): continue
            log.append((time.time()-t,c-c0,b))
            if maxc and abs(c-c0)>maxc: ab='passou de 0,9 volta'; break
            if b>21.5: ab='tensao alta'; break
            if st=='1' and time.time()-t>1: break
        else: ab='tempo'
    finally:
        if st!='1': o.manda(f'w {A}requested_state 1',.1)
    print('estado',est,'| abortado:',ab or 'nao','| %.1fs | contagem %d a %d fim %d | vbus %.2f a %.2f | erros'%(log[-1][0],min(x[1] for x in log),max(x[1] for x in log),log[-1][1],min(x[2] for x in log),max(x[2] for x in log)),erros())
    return log,ab
R,L=num(A+'motor.config.phase_resistance'),num(A+'motor.config.phase_inductance'); print('R',R,'L',L)
if erros()!=['0']*4 or not .17<R<.30 or not 2e-4<L<8e-4: sys.exit('PAREI apos o bipe')
log,ab=roda(7,25,3700)
for x in log[::max(1,len(log)//14)]: print('  %.1fs %+d %.2fV'%x)
for p in('motor.is_calibrated','encoder.is_ready','encoder.config.offset','encoder.config.phase_offset','encoder.config.direction','motor.fet_thermistor.temperature'): print(p,f(A+p))
print('OK' if not ab and erros()==['0']*4 and f(A+'encoder.is_ready')=='1' else 'FALHOU')
