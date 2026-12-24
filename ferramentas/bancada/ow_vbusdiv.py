import sys,time; sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parents[1]))
import dd
P='vbus_voltage error axis0.current_state axis0.error axis0.motor.error axis0.encoder.error config.dc_bus_overvoltage_trip_level config.brake_resistance axis0.config.startup_motor_calibration axis0.config.startup_encoder_offset_calibration axis0.config.startup_closed_loop_control axis0.motor.config.pre_calibrated axis0.encoder.config.pre_calibrated'.split()
def le(o,t):
    print('--',t); [print('  %-52s %s'%(p,o.le(p))) for p in P]; print('   vbusdiv',o.manda('sys.vbusdiv?',.5))
o=dd.ODrive(); le(o,'como veio')
r=o.manda('sys.vbusdiv=11',.5); print('ajuste',r); time.sleep(.5); le(o,'com 11, antes de salvar')
v=float(o.le('vbus_voltage'))
if not 16<v<20: sys.exit('TENSAO INESPERADA %.2f, nao salvei'%v)
print('salvar',o.manda('sys.save!',4)); print('estado do salvamento',o.manda('sys.savestat?',.5))
