"""Fala o protocolo nativo (Fibre antigo) da ODrive pelo USB. 'ver' so le; 'dfu' chama enter_dfu_mode."""
import ctypes, fcntl, glob, json, os, re, struct, sys, time
from pathlib import Path
base=[Path(d).parent for d in glob.glob('/sys/bus/usb/devices/*/idVendor') if Path(d).read_text().strip()=='1209']
if not base: sys.exit('placa nao esta em modo normal')
b=base[0]; no='/dev/bus/usb/%03d/%03d'%(int((b/'busnum').read_text()),int((b/'devnum').read_text()))
itf=None
for i in sorted(b.glob('*:*')):
    n=int((i/'bInterfaceNumber').read_text(),16); c=(i/'bInterfaceClass').read_text().strip()
    eps=sorted(p.name for p in i.glob('ep_*')); print('interface',n,'classe',c,eps)
    if c in('00','ff') and len(eps)>=2: itf=(n,[int(e[3:],16) for e in eps])
if not itf: sys.exit('sem interface nativa')
n,eps=itf; OUT=[e for e in eps if e<128][0]; IN=[e for e in eps if e>127][0]
fd=os.open(no,os.O_RDWR)
class B(ctypes.Structure): _fields_=[('ep',ctypes.c_uint),('len',ctypes.c_uint),('to',ctypes.c_uint),('data',ctypes.c_void_p)]
BULK=0xC0000000|ctypes.sizeof(B)<<16|0x5502; CLAIM=0x8004550F
fcntl.ioctl(fd,CLAIM,struct.pack('I',n))
def bulk(ep,buf,to=1000):
    a=ctypes.create_string_buffer(buf,len(buf)); x=B(ep,len(buf),to,ctypes.addressof(a)); r=fcntl.ioctl(fd,BULK,x); return a.raw[:r]
def crc(r,bs):
    for v in bs:
        r^=v<<8
        for _ in range(8): r=((r<<1)^0x3d65 if r&0x8000 else r<<1)&0xffff
    return r
seq=0
def op(ep,pay,n,tr,resp=True):
    global seq; seq=(seq+1)&0x7fff|0x80
    bulk(OUT,struct.pack('<HHH',seq,ep|(0x8000 if resp else 0),n)+pay+struct.pack('<H',tr))
    if not resp: return
    for _ in range(5):
        r=bulk(IN,b'\0'*64)
        if struct.unpack('<H',r[:2])[0]==seq|0x8000: return r[2:]
    raise IOError('sem resposta')
js=b''
while True:
    c=op(0,struct.pack('<I',len(js)),32,1)
    if not c: break
    js+=c
J=json.loads(js); C=crc(1,js); f=[x for x in J if x['name']=='enter_dfu_mode']
print('descricao',len(js),'bytes, crc',hex(C),'| enter_dfu_mode:',f)
v={x['name']:x for x in J if x['name'] in('hw_version_major','hw_version_minor','hw_version_variant','vbus_voltage')}
for k,x in v.items(): r=op(x['id'],b'',4 if x['type']=='float' else 1,C); print(k,struct.unpack('<f',r)[0] if x['type']=='float' else r[0])
if sys.argv[1:]==['dfu'] and f:
    try: op(f[0]['id'],b'',0,C,False)
    except OSError as e: print('ao chamar:',e)
    print('comando enviado')
