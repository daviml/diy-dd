import sys,time; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[1]))
import dd
dd.exige('odrive'); o=dd.ODrive(); f=o.le
A='axis0.'
def w(p,v): o.manda(f'w {p} {v}',.02)
def ali(): o.manda('u 0',.01)
def num(p):
    try: return float(f(p))
    except ValueError: return None
w(A+'config.enable_watchdog',0); w(A+'error',0); time.sleep(.2)
v=num('vbus_voltage'); pre=[f(A+p) for p in('motor.is_calibrated','encoder.is_ready','current_state','motor.error','encoder.error','error')]
lim=[num(A+p) for p in('motor.config.current_lim','controller.config.vel_limit','controller.config.control_mode','controller.config.input_mode')]
print('antes',v,pre,lim)
if not(15<v<21) or pre[:5]!=['1','1','1','0','0'] or pre[5].rstrip('d')!='0' or lim!=[5,1,2,2]: sys.exit('NAO INICIADO')
w(A+'config.watchdog_timeout',1.0); ali(); w(A+'config.enable_watchdog',1); ali()
log=[]; ab=''; st='?'
try:
    if f(A+'config.enable_watchdog')!='1' or f(A+'error').rstrip('d')!='0': raise RuntimeError('watchdog/erro')
    w(A+'controller.input_vel',0); ali(); w(A+'requested_state',8); ali(); time.sleep(.2); ali()
    if f(A+'current_state')!='8': raise RuntimeError('nao entrou em malha fechada')
    t0=time.time()
    for alvo,dur in((.3,7),(0,1.8),(-.3,7),(0,1.8)):
        w(A+'controller.input_vel',alvo); t=time.time()
        while time.time()-t<dur:
            ali(); r=[num(A+'encoder.vel_estimate'),num(A+'motor.current_control.Iq_measured')]; ali(); r+=[num(A+'encoder.shadow_count'),num('vbus_voltage')]
            if None in r: continue
            log.append((time.time()-t0,alvo,*r))
            if abs(r[0])>.8: raise RuntimeError('velocidade %.2f'%r[0])
            if r[3]>22: raise RuntimeError('tensao alta')
            if f(A+'current_state')!='8': raise RuntimeError('saiu da malha')
except Exception as e: ab=repr(e)
finally:
    w(A+'controller.input_vel',0); w(A+'requested_state',1); time.sleep(.2); st=f(A+'current_state')
print('abortado:',ab or 'nao','estado final',st)
for x in log[::max(1,len(log)//24)]: print('%.1fs alvo %+.1f vel %+.3f Iq %+.2fA cont %d %.2fV'%x)
for a in(.3,-.3):
    s=[x for x in log if x[1]==a]
    s=[x for x in s if x[0]>s[0][0]+1.8]
    if s:
        q=[x[2] for x in s]; i=[abs(x[3]) for x in s]
        print('alvo',a,'vel media %.3f min %.3f max %.3f | Iq medio %.2f max %.2f'%(sum(q)/len(q),min(q),max(q),sum(i)/len(i),max(i)))
if log: print('vbus',min(x[5] for x in log),max(x[5] for x in log))
for p in('error','motor.error','encoder.error','controller.error','fet_thermistor.temperature'): print(p,f(A+p))
w(A+'config.enable_watchdog',0)
