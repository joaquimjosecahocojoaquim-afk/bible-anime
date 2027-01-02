# Genesis 3: original score. D minor; low strings, harp, flute; bright only in Eden and at the clothing.
src=open('gen/music.py').read();head=src[:src.index("ch(0,st[1]")].replace("gen/","ep3/");exec(head)
rg=np.random.default_rng(33);E=lambda i:L[i]['e'];END=T['dur']
def kick(t0,g):
    t=np.arange(int(1.6*SR))/SR;add(dry,t0,np.sin(2*np.pi*(44*t+60*(1-np.exp(-t*18))/18))*np.exp(-t*3.2),g)
def noise(t0,d,lo,hi,g,shape,p=0):
    n=int(d*SR);x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(0,1,n))*shape(np.linspace(0,1,n));add(dry,t0,x,g,p)
def harp(n,d=2.2):
    t=np.arange(int(d*SR))/SR;f=hz(n);return sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(1.6+h*1.1))/h**1.3 for h in range(1,7) if f*h<9000)*np.minimum(1,t*400)*.6
def flute(n,d):
    t=np.arange(int(d*SR))/SR;f=hz(n);v=1+.006*np.sin(2*np.pi*5.1*t)*np.minimum(1,t/.5);ph=2*np.pi*np.cumsum(f*v)/SR
    x=np.sin(ph)+.28*np.sin(2*ph)+.09*np.sin(3*ph)+.05*sosfilt(butter(2,[f*.9,min(f*2.2,9000)],'band',fs=SR,output='sos'),rg.normal(0,1,len(t)));return x*np.minimum(1,t/.09)*np.minimum(1,(d-t)/.18).clip(0)
F=[41,53,57,60,65];C=[36,52,55,60,64];Dm=[38,53,57,62,65];Bb=[34,53,58,62,65];Gm=[43,50,58,62,67];Am=[45,52,57,60,64];A7=[45,52,55,61,64];Eb=[39,51,55,58,63];Dd=[38,50,56,59,65];Db=[37,53,56,61,65];D=[38,54,57,62,66]
def sect(a,b,sq,g=.06,br=.9,hp=.07,pat=(0,2,3,4,3,2),mel=None,d=4.8,beat=0):
    n=max(1,round((b-a)/d));d=(b-a)/n
    for k in range(n):
        t=a+k*d;c=sq[k%len(sq)];ch(t,d,c,g,br);s=d/len(pat)
        if hp:
            for j,q in enumerate(pat):add(dry,t+j*s+rg.uniform(0,.012),harp(c[q%len(c)]+12),hp*(1.2 if j==0 else .85),-.45+.15*(j%6))
        if beat:kick(t,beat);kick(t+d/2,beat*.55)
        if mel:
            u=t
            for(n0,l) in mel[k%len(mel)]:
                if n0:add(dry,u,flute(n0,l*d*.97),.036,.2)
                u+=l*d

ma=[[(74,.5),(77,.25),(76,.25)],[(74,.34),(70,.66)],[(69,.5),(67,.25),(65,.25)],[(64,.4),(69,.6)]]
mb=[[(65,.4),(64,.2),(62,.4)],[(63,.5),(62,.5)],[(61,.5),(64,.5)],[(62,1)]]
mc=[[(77,.33),(76,.17),(74,.5)],[(72,.34),(74,.16),(77,.5)],[(79,.5),(77,.25),(74,.25)],[(76,.5),(72,.5)]]
md=[[(69,1)],[(70,.6),(69,.4)],[(67,1)],[(64,.5),(65,.5)]]
sect(0,S(1)-.6,[Dm,Bb,A7],.06,.7,.07,mel=ma,d=2.6)
sect(S(1)-.6,st[1],[Dm,Dd],.06,.45,.02,pat=(0,3),mel=mb,d=3.4)
sect(st[1],S(3)-.2,[F],.055,.8,.08,d=2.5)
sect(S(3)-.2,S(4)-.3,[Dd,Eb],.06,.5,.035,pat=(0,4,3),mel=mb,d=2.7)
sect(S(4)-.3,S(6)-.2,[F,Bb],.056,.9,.085,mel=mc,d=3.3)
sect(S(6)-.2,st[2],[Gm,Dm,A7],.056,.7,.05,pat=(0,3,2,4),mel=md,d=3.6)
sect(st[2],S(10)-.3,[Dd,Eb],.07,.45,.02,pat=(0,3),d=2.7,beat=.22)
sect(S(10)-.3,st[3],[Dm,Db,Eb,A7],.066,.75,.05,pat=(0,2,3,4),mel=mb,d=2.5,beat=.14)
sect(st[3],S(14)-.4,[F,Db,Bb,A7],.062,1,.085,pat=(0,2,3,4,3,2),mel=mc,d=3.7)
sect(S(14)-.4,S(15)-.5,[Dm],.06,.6,.06,pat=(0,3,4,3),d=3.5,beat=.2)
sect(S(15)-.5,st[4],[Gm,Dd],.062,.6,.05,pat=(0,3,4),d=2.8,beat=.2)
sect(st[4],S(17)-.4,[Dm,Bb],.055,.5,.03,pat=(0,4),mel=md,d=2.75)
sect(S(17)-.4,st[5],[Gm,Dm],.054,.6,.06,pat=(0,2,3,4,3),mel=ma,d=2.95)
sect(st[5],S(20)-.4,[Dm,Gm,A7],.056,.6,.045,pat=(0,3,2,4),mel=ma,d=3.45)
sect(S(20)-.4,S(22)-.6,[Bb],.06,.8,.05,pat=(0,4),d=3)
sect(S(22)-.6,st[6],[Dm,Gm,Dm,A7],.05,.45,.04,pat=(0,3),mel=md,d=3.2)
sect(st[6],S(27)-.45,[Bb,Gm,A7],.062,.8,.045,pat=(0,3,4,2),d=3.3,beat=.12)
sect(S(27)-.45,st[7],[Dm,Gm,Eb,A7],.052,.55,.045,pat=(0,3,4),mel=md,d=3.1)
sect(st[7],S(35)-.25,[Dm,Db,Dm],.072,.85,.03,pat=(0,3),d=3.35,beat=.3)
sect(S(35)-.25,S(36)-.35,[Dm,Eb],.064,.6,.06,pat=(0,3,2,4,3,2),d=2.85,beat=.2)
sect(S(36)-.35,st[8],[Gm,Bb,A7,Dm],.072,.95,.06,pat=(0,2,3,4),mel=ma,d=3,beat=.28)
sect(st[8],st[9],[Dm,Bb,Gm,A7],.055,.6,.055,pat=(0,3,2,4),mel=ma,d=3.85)
sect(st[9],S(43)-.1,[F],.055,.8,.07,d=3)
sect(S(43)-.1,S(47)-.25,[Dm,Gm,Dm,A7],.064,.65,.05,pat=(0,3,4,2),mel=mb,d=3.1,beat=.2)
sect(S(47)-.25,st[10],[Bb,Dm],.056,.5,.05,pat=(0,4,3),mel=md,d=2.3)
sect(st[10],st[11],[F,C,Dm,Bb],.064,1.05,.09,pat=(0,2,4,2,3,4),mel=mc,d=3.3)
sect(st[11],S(53)-.45,[Bb,C,Gm,A7],.064,.95,.06,pat=(0,3,4,2),mel=md,d=3.7)
sect(S(53)-.45,S(55)-.3,[Dm,Bb,F,C],.062,.8,.075,pat=(0,2,3,4,3,2),mel=ma,d=2.55)
sect(S(55)-.3,st[12],[Dm,Bb,C,Dm],.078,1.15,.085,pat=(0,2,3,4),mel=ma,d=3,beat=.3)
sect(st[12],END-3.4,[Bb,C],.06,.9,.08,mel=mc,d=3.1)
ch(END-3.4,4.5,Dm,.055,.6)
sw=lambda u:np.sin(np.pi*u)**2
def gl(t0,ns,g=.06,s=.08):
    for i,n in enumerate(ns):add(dry,t0+i*s,bell(n,2.8),g,-.5+i/len(ns))
def hiss(t0,d,g=.05):noise(t0,d,3800,10500,g,lambda u:np.sin(np.pi*u)**.6*(.75+.25*np.sin(u*60)))
for x in(S(3)-.25,S(4)-.3,S(6)-.2,st[2],S(10)-.3,S(14)-.4,S(15)-.5,S(17)-.4,st[6],S(27)-.45,S(29)-.45,S(35)-.25,S(36)-.35,S(44)-.25,S(45)-.25,S(46)-.25,S(49)-.4,S(52)-.3,S(53)-.45,S(55)-.3,S(56)-.25):noise(x-.24,.6,400,7000,.085,sw)
hiss(4.0,1.0,.04);hiss(S(1)+.1,1.6,.05);hiss(S(2)+.2,.9,.035);hiss(S(4)-.9,.7,.05);hiss(S(8)-.4,.8,.045);hiss(E(9)-.1,.6,.05);hiss(E(11)+.1,1.1,.05);hiss(S(32)+.3,1.2,.035);hiss(S(33)+.1,1.1,.04);hiss(S(36)+2.6,1.1,.045);hiss(E(37)-.6,1,.04)
kick(S(9)-.05,.5);kick(S(10)+2.5,.4);gl(S(10)+2.5,[74,77,81,86],.05)
gl(S(12)+.3,[77,81,84,88,93],.05,.14);gl(S(13)+1,[74,81,86,89],.045,.2)
noise(S(14)+.5,.22,900,6500,.28,lambda u:np.exp(-u*7));kick(S(14)+.5,.5);noise(S(14)+.55,1.2,1500,7000,.05,sw) # pluck, leaves
for x in(S(14)+3.4,S(15)+3.65):noise(x,.16,1200,7500,.24,lambda u:np.exp(-u*8)*(.6+.4*np.sin(u*90)));kick(x,.3) # bite
kick(S(16)+.15,.7);add(dry,S(16)+.2,bell(50,5),.12);add(dry,S(16)+.2,bell(56,5),.09)
for i in range(6):noise(S(17)+.5+i*.27,.2,2000,8000,.05,sw,-.5+i*.2)
noise(st[5]-.2,S(20)-st[5],250,1600,.05,lambda u:np.sin(np.pi*u)*(.65+.35*np.sin(u*26)))
for i in range(12):kick(S(19)+i*.42,.17 if i%2 else .25)
add(dry,S(21)-.2,bell(50,6),.13);add(dry,S(21)-.2,bell(62,6),.1);noise(S(21)-.5,3.2,120,900,.08,sw)
add(dry,S(25)-.2,bell(50,5),.09);add(dry,S(26)-.2,bell(53,5),.09);add(dry,S(30)-.1,bell(57,5),.09)
def boom(t0,g=.5):kick(t0,g);noise(t0,2.6,45,420,g*.55,lambda u:np.exp(-u*3.4)*(.7+.3*np.sin(u*48)))
boom(S(34)-.15,.7);boom(S(36)-.3,.5);boom(S(37)+.1,.4);boom(S(43)-.1,.8);noise(S(43),2.4,200,1800,.08,lambda u:np.exp(-u*1.6))
noise(S(35)-.2,5.4,900,4200,.045,lambda u:.7+.3*np.sin(u*70))
noise(st[8],S(40)-st[8],2500,9500,.022,lambda u:np.sin(np.pi*u)**.4)
for i in range(3):kick(S(44)+.5+i*1.25,.42);noise(S(44)+.5+i*1.25,.35,200,2500,.15,lambda u:np.exp(-u*7))
for i in range(5):noise(S(45)+.05+i*.17,.28,900,6000,.09,lambda u:np.exp(-u*5),-.6+.3*i)
noise(S(47)-.1,4.6,2200,7800,.05,sw)
gl(S(48)+1.4,[77,81,84,89,93],.055,.12);gl(S(49)+.7,[74,77,81,86,89,93],.06,.1);kick(S(49)+1,.25)
gl(S(51)-.1,[74,81,86],.05,.2);gl(S(52)+3.3,[93,96,98,101],.05,.07);noise(S(52)+3.1,1.6,1500,9000,.05,sw)
noise(S(54)-.5,2.8,300,1800,.06,sw)
for i in range(7):noise(S(55)-.1+i*.62,.55,150,1100,.13,sw,(-.6,.6)[i%2])    # wings
boom(S(56)-.2,.5)
for i in range(8):noise(S(56)+i*.72,.7,350,5200,.085,sw,np.sin(i*2)*.7)
noise(S(56)-.2,st[12]-S(56),90,1400,.05,lambda u:np.sin(np.pi*u)**.4*(.8+.2*np.sin(u*200)))
noise(st[12]+.2,END-st[12]-1.5,120,1500,.016,lambda u:np.sin(np.pi*u)**.4*(.7+.3*np.sin(u*170)))
# ambience
def sea(d,lo,hi,rate):
    n=int(d*SR);x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rg.normal(0,1,n));t=np.arange(n)/SR;return x*(.5+.5*np.sin(2*np.pi*rate*t+rg.uniform(0,6))**2)*env(d,.8,.8)
def am(a,z,lo,hi,rt,g):
    for p in(-.8,.8):add(amb,a,sea(z-a,lo,hi,rt),g,p)
am(0,S(1),250,1300,.1,.014);am(st[1],st[2],250,1300,.1,.011);am(st[3],S(14),250,1300,.1,.010);am(st[5],st[7],200,1000,.1,.014);am(S(54)-.5,S(55),300,1600,.15,.02)
def chirp(f):
    d=rg.uniform(.07,.14);t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f*t+rg.uniform(-2500,2500)*t*t))*np.sin(np.pi*t/d)**2
for lo,hi,cn in((1,S(1)-1,12),(st[1],S(3)-.5,8),(S(4),S(7)-.5,26),(st[3],S(13),14),(st[9],S(43)-.6,14),(S(53),S(54)-1,14),(st[12]+1,END-2,16)):
    for _ in range(cn):
        t0=rg.uniform(lo,hi);f=rg.uniform(2600,4600);p=rg.uniform(-.9,.9)
        for z in range(rg.integers(2,5)):add(dry,t0+z*.15,chirp(f*rg.uniform(.92,1.08)),.013,p)
for lo,hi in((S(20),S(26)),(S(47),st[10]-.5)):
    for _ in range(int((hi-lo)*1.4)):
        t0=rg.uniform(lo,hi);p=rg.uniform(-.9,.9);x=np.concatenate([np.sin(2*np.pi*4300*np.arange(900)/SR)*np.hanning(900)if q%2==0 else np.zeros(900)for q in range(8)]);add(amb,t0,x,.009,p)
g=open('gen/music.py').read();i=g.index("ir=np.stack");end=END;exec(g[i:].replace("gen/","ep3/").replace("mus*.62","mus*.72"))
