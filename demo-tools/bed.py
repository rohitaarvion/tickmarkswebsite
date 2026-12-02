import numpy as np, wave
import sys
SR=44100; D=float(sys.argv[1]); N=int(SR*D)
mus=np.zeros(N); sfx=np.zeros(N); rng=np.random.default_rng(11)
def addto(buf,sig,t,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig))
    if 0<=i<N: buf[i:j]+=sig[:j-i]*g
def M(sig,t,g=1.0): addto(mus,sig,t,g)                 # music: output time

def env(n,a=.005,d=.2):
    t=np.arange(n)/SR; return np.minimum(1,t/max(a,1e-4))*np.exp(-t/d)
def lp(x,c):
    y=np.empty_like(x); acc=0.0
    for k in range(len(x)): acc+=c*(x[k]-acc); y[k]=acc
    return y
def kick(g=1):
    n=int(.4*SR); t=np.arange(n)/SR; f=50+140*np.exp(-t*30)
    return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*8)+0.3*np.sin(2*np.pi*np.cumsum(f)/SR*2)*np.exp(-t*30))*g
NZ=rng.standard_normal(SR)
def hat(open_=False):
    n=int((.18 if open_ else .05)*SR); x=NZ[:n]-lp(NZ[:n],.4); return x*env(n,.001,.06 if open_ else .018)*.22
CLAPN=lp(NZ[:int(.25*SR)],.55)-lp(NZ[:int(.25*SR)],.1)
def clap(): n=len(CLAPN); return CLAPN*env(n,.002,.06)*.8
def saw(f,d,dec=.2,bright=.35):
    n=int(d*SR); t=np.arange(n)/SR; s=sum(((-1)**(h+1))*np.sin(2*np.pi*f*h*t)/h for h in range(1,12))
    return lp(s,bright)*env(n,.003,dec)
def pluck(f,d=.3): n=int(d*SR); t=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*h*t)/h**1.3 for h in range(1,6))*env(n,.002,.12)
def chord_stab(fs,d=.22): return sum(saw(f,d,.09,.25) for f in fs)*.35
def pad(fs,d):
    n=int(d*SR); t=np.arange(n)/SR; s=sum(np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*1.004*t)+.2*np.sin(2*np.pi*f*2*t) for f in fs)
    return s*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.3)
def whoosh(d=.35,up=True,g=.35):
    n=int(d*SR); x=rng.standard_normal(n); tt=np.linspace(0,1,n); c=(.02+.45*tt) if up else (.47-.45*tt)
    y=np.empty(n); acc=0.0
    for k in range(n): acc+=c[k]*(x[k]-acc); y[k]=acc
    return y*np.sin(np.pi*tt)**1.5*g
def click(g=.3): n=int(.03*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*2400*t)*np.exp(-t*160)*g
def pop(g=.35): n=int(.12*SR); t=np.arange(n)/SR; f=600+900*np.exp(-t*40); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*30)*g
def ding(f=1318.5,g=.25): n=int(1.0*SR); t=np.arange(n)/SR; return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*2*t))*env(n,.002,.35)*g
def boom(g=1): n=int(1.2*SR); t=np.arange(n)/SR; f=40+70*np.exp(-t*7); return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.8)+lp(rng.standard_normal(n),.06)*np.exp(-t*5)*.4)*g
def riser(d,g=.5):
    n=int(d*SR); tt=np.linspace(0,1,n); x=rng.standard_normal(n); y=np.empty(n); acc=0.0
    for k in range(n): acc+=(.01+.6*tt[k]**2)*(x[k]-acc); y[k]=acc
    return (y+np.sin(2*np.pi*np.cumsum(220+1500*tt**2)/SR)*.15)*tt**2*g


BPM=126; B=60/BPM; BAR=4*B
C4,D4,E4,F4,G4,A4,B4=261.63,293.66,329.63,349.23,392.0,440.0,493.88
PROG=[(65.41,[C4,E4,G4]),(49.0,[B4,D4*2,G4]),(55.0,[C4,E4,A4]),(43.65,[C4,F4,A4])]
LEAD=[[E4*2,G4*2,C4*4,G4*2],[D4*2,G4*2,B4*2,G4*2],[C4*2,E4*2,A4*2,E4*2],[C4*2,F4*2,A4*2,C4*4]]
END=D-3.0
duck=np.ones(N)
for b in range(int(D/B)+1):
    t=b*B
    if t>=END: break
    bar=int(t/BAR)%4; beat=b%4; root,ch=PROG[bar]
    sec='intro' if t<2*BAR else 'main'
    M(kick(.8 if sec=='main' else .6),t)
    i=int(t*SR); dn=int(.22*SR); j=min(N,i+dn); duck[i:j]=np.minimum(duck[i:j],np.linspace(.5,1,dn)[:j-i])
    if sec=='main' and beat in(1,3): M(clap(),t,.55)
    for h in range(2): M(hat(open_=(h==1 and sec=='main')),t+h*B/2,.7)
    for h in range(2): M(saw(root*2,B/2,.12,.28),t+h*B/2,.36)
    if sec=='main': M(chord_stab(ch),t+B/2,.38)
    if sec=='main' and (int(t/(8*BAR))%2==1):
        for h in range(2): M(pluck(LEAD[bar][(beat*2+h)%4]),t+h*B/2,.12)
for k in range(int(D/BAR)+1):
    t=k*BAR
    if t>=END: break
    d=min(BAR,END-t)
    if d>0.4: M(pad(PROG[k%4][1],d),t,.05)
mus*=duck
M(pad([C4,E4,G4,C4*2],D-END-0.05),END,.08)
fade=np.ones(N); fn=int(2.5*SR); fade[-fn:]=np.linspace(1,0,fn)
x=mus*fade; x=x/np.max(np.abs(x))*0.5
w=wave.open(sys.argv[2],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
print('ok',D)
