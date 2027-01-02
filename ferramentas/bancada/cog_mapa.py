# uso: cog_mapa.py saida.txt a.csv [b.csv ...]  -> mapa 3600 (Nm no sentido da posicao); sinal: direction=-1
import csv,sys,math,cmath,random
KT=0.517; DIR=-1; N=3600
def curva(arqs,fase):
    b=[[] for _ in range(N)]
    for a in arqs:
        for x in csv.DictReader(open(a)):
            if x['fase']!=fase or float(x['t'])<1.5: continue
            b[int((float(x['pos'])%1)*N)%N].append(float(x['iq'])*KT*DIR)
    m=[sum(z)/len(z) if z else None for z in b]; vaz=sum(z is None for z in m)
    i0=next(i for i in range(N) if m[i] is not None); k=i0; 
    for j in range(1,N+1):                       # interpola buracos
        i=(i0+j)%N
        if m[i] is not None:
            g=(i-k)%N or N
            for h in range(1,g): m[(k+h)%N]=m[k]+(m[i]-m[k])*h/g
            k=i
    return m,vaz
def harm(m,K):
    c=[]
    for k in range(K+1):
        w=cmath.exp(-2j*math.pi*k/N); z=1; s=0
        for v in m: s+=v*z; z*=w
        c.append(s/N)
    return c
def sint(c): return [c[0].real+2*sum((c[k]*cmath.exp(2j*math.pi*k*i/N)).real for k in range(1,len(c))) for i in range(N)]
def rms(m): a=sum(m)/len(m); return math.sqrt(sum((x-a)**2 for x in m)/len(m))
def corr(a,b):
    ma,mb=sum(a)/N,sum(b)/N; return sum((x-ma)*(y-mb) for x,y in zip(a,b))/N/rms(a)/rms(b)
def mapa(arqs,K=300):
    f,vf=curva(arqs,'ida'); r,vr=curva(arqs,'volta')
    atr=(sum(f)-sum(r))/2/N
    c=harm([(x+y)/2 for x,y in zip(f,r)],K); c[0]=0
    return sint(c),c,atr,f,r,(vf,vr)
if __name__=='__main__':
    out,arqs=sys.argv[1],sys.argv[2:]
    m,c,atr,f,r,v=mapa(arqs)
    print('atrito Nm',round(atr,3),'vazios',v,'mapa rms',round(rms(m),4),'min',round(min(m),3),'max',round(max(m),3))
    print('ida x volta corr',round(corr(f,r),3))
    print('maiores ordens (ordem, Nm pico):',[(k,round(2*abs(c[k]),4)) for k in sorted(range(1,len(c)),key=lambda k:-abs(c[k]))[:12]])
    if len(arqs)>1:
        ms=[mapa([a])[0] for a in arqs]; d=[x-y for x,y in zip(ms[0],ms[1])]
        print('passada 1 x 2: corr',round(corr(ms[0],ms[1]),3),'diferenca rms',round(rms(d),4))
    open(out,'w').write('\n'.join('%.6f'%x for x in m)+'\n')
