# original score for the Short: marimba-like, playful garden groove; thins out at "not found", lullaby for the sleep, bright last chord
src=open('an/music.py').read();i=src.index("ch(0,b,[38,50,57,64]")
exec(src[:i].replace("an/","s2/"))
END=T['dur'];stt=T['st']
F=[41,53,57,60,65];C_=[36,52,55,60,64];Dm=[38,50,57,62,65];Bb=[34,53,58,62,65];Gm=[43,50,58,62,67];C7=[36,52,58,60,67]
def mar(n,d=.9):
    t=np.arange(int(d*SR))/SR;f=hz(n);return(np.sin(2*np.pi*f*t)*np.exp(-t*6)+.35*np.sin(2*np.pi*4*f*t)*np.exp(-t*17)+.1*np.sin(2*np.pi*9.2*f*t)*np.exp(-t*35))*np.minimum(1,t*600)
def shk(t0,g):noise(t0,.09,5000,12000,g,lambda u:np.exp(-u*5))
bt_=60/104.;seq=[F,C_,Dm,Bb,F,C_,Bb,C7];t=.05;k=0;stop=stt[5]-.15
pat=[0,2,1,3,2,4,3,1]
while t<stop:
    q=seq[k%8];d=4*bt_
    if t>stt[1]-.5:ch(t,min(d,stop-t),q,.045,.8)
    for j in range(8):
        x=t+j*bt_/2
        if x>=stop:break
        add(dry,x,mar(q[1:][pat[j]%4]+12+(12 if j in(3,6) else 0)),.15 if j%2==0 else .10,-.5+.14*j)
        shk(x+bt_/4,.05)
        if j in(0,4):kick(x,.30);add(dry,x,mar(q[0]+12,1.4),.17)
        if j in(3,):add(dry,x+bt_/4,mar(q[0]+19,1.),.1)
    t+=d;k+=1
for a in(stt[1],stt[2],stt[3],stt[4],S(7)-.12,S(8)-.12):noise(a-.3,.6,500,8000,.14,lambda u:np.sin(np.pi*u)**2)
w=(stt[4]-stt[3])/4
for i in range(4):                       # name stamps
    x=stt[3]+i*w+.3;kick(x,.45);add(dry,x,bell([77,81,84,89][i],2),.10,-.4+.27*i);noise(x,.14,1500,7000,.14,lambda u:np.exp(-u*6))
n0=stt[1]+.1
for i in range(3):noise(n0+i*.55,1.1,150,1400,.15,lambda u:np.sin(np.pi*u)**2);kick(n0+.5+i*.55,.3)   # earth rumble
ch(stt[5],stt[6]-stt[5]+.3,Gm,.075,.5)
for i,q in enumerate([74,70,67,65,62]):add(dry,stt[5]+.25+i*.72,bell(q,4),.075,-.3+.15*i)
m=(stt[7]-stt[6])
ch(stt[6],m/2,Bb,.07,.5);ch(stt[6]+m/2,m/2,C7,.065,.6)
for i,q in enumerate([65,70,74,77,74,70,72,76]):add(dry,stt[6]+.15+i*m/8,bell(q,3),.06,-.4+.1*i)
noise(stt[7]-1.1,1.1,400,8000,.15,lambda u:u**3)
ch(stt[7],END-stt[7]+1,[41,53,57,60,65,69],.085,1.0);kick(stt[7],.5)
for i,q in enumerate([77,81,84,89,93]):add(dry,stt[7]+.05+i*.1,bell(q,4),.075,-.5+.25*i)
for i,q in enumerate([72,77,81,84]):add(dry,S(12)+.1+i*.28,bell(q,3.5),.06,-.4+.25*i)
def chirp(f):
    d=rg.uniform(.07,.14);t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+rg.uniform(-2500,2500)*t*t))*np.sin(np.pi*t/d)**2
for lo,hi,c in((S(2)-.3,S(3),9),(stt[2],stt[3],6),(S(7)-.1,S(8),12),(S(8),stt[5]-.6,4)):
    for _ in range(c):
        t0=rg.uniform(lo,hi);f=rg.uniform(2600,4600);p=rg.uniform(-.9,.9)
        for z in range(rg.integers(2,5)):add(dry,t0+z*.15,chirp(f*rg.uniform(.92,1.08)),.022,p)
def air(d,lo,hi):
    m=int(d*SR);x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(0,1,m));u=np.arange(m)/SR;return x*(.5+.5*np.sin(2*np.pi*.12*u+rg.uniform(0,6))**2)*env(d,.6,.6)
for p in(-.8,.8):add(amb,stt[1],air(stt[5]-stt[1],400,2500),.016,p);add(amb,stt[5],air(END-stt[5],150,900),.03,p)
g=open('gen/music.py').read();i=g.index("ir=np.stack");end=END;exec(g[i:].replace("gen/","s2/").replace("mus*.62","mus*.74").replace("/2.5).clip","/.9).clip"))
