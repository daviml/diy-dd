import sys; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[1]))
import dd
o=dd.ODrive(); f=o.le
v=float(f('vbus_voltage')); e=[f(p) for p in('error','axis0.error','axis0.motor.error','axis0.encoder.error','axis0.current_state')]
print('tensao',v,'erros',e[:4],'estado',e[4],'vbusdiv',o.manda('sys.vbusdiv?',.5),'contagem',f('axis0.encoder.shadow_count'))
if not 16<v<20 or e!=['0','0','0','0','1']: sys.exit('PAREI: fora do esperado')
A='axis0.'
C={'config.brake_resistance':2.0,'config.enable_brake_resistor':1,'config.dc_bus_overvoltage_trip_level':23.0,'config.dc_bus_undervoltage_trip_level':12.0,
'config.dc_max_positive_current':10.0,'config.dc_max_negative_current':-5.0,'config.max_regen_current':0.05,
A+'motor.config.pole_pairs':15,A+'motor.config.torque_constant':0.517,A+'motor.config.current_lim':5.0,A+'motor.config.calibration_current':5.0,
A+'motor.config.resistance_calib_max_voltage':4.0,A+'motor.config.current_control_bandwidth':200.0,A+'motor.config.pre_calibrated':0,
A+'encoder.config.mode':0,A+'encoder.config.cpr':4096,A+'encoder.config.use_index':1,A+'encoder.config.pre_calibrated':0,
A+'config.calibration_lockin.current':5.0,A+'controller.config.control_mode':1,A+'controller.config.input_mode':1,A+'controller.config.vel_limit':3.0,
A+'config.startup_motor_calibration':0,A+'config.startup_encoder_index_search':0,A+'config.startup_encoder_offset_calibration':0,A+'config.startup_closed_loop_control':0}
ruim=0
for p,x in C.items():
    a=f(p); r=o.manda(f'w {p} {x}',.1); l=f(p)
    try: ok=abs(float(l)-x)<1e-3
    except ValueError: ok=False
    ruim+=not ok; print('ok  ' if ok else 'RUIM',p,a,'->',l,r)
print('divergentes',ruim)
for p in('error','axis0.error','axis0.encoder.error','axis0.encoder.index_found','axis0.encoder.shadow_count','axis0.encoder.count_in_cpr','brake_resistor_armed','axis0.motor.fet_thermistor.temperature','axis.maxtorque'): print(p,f(p) if not p.startswith('axis.') else o.manda(p+'?',.5))
