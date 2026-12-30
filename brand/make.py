import json,base64
from playwright.sync_api import sync_playwright
T=json.load(open('ep1/t.json'));A=json.load(open('ep1/an.json'))
JS=r"""
window.big=(w,h,k)=>{const cv=M.canvas;cv.width=w;cv.height=h;c=M;c.setTransform(k,0,0,k,0,0);c.globalAlpha=1};
window.out=(png)=>M.canvas.toDataURL(png?'image/png':'image/jpeg',.94);
window.mark=(x,y,s)=>{c.save();c.translate(x,y);c.scale(s,s);
 // rays
 for(let i=0;i<9;i++){let a=-PI+ (i+.5)*PI/9;c.save();c.translate(0,70);c.rotate(a+PI/2);c.beginPath();c.moveTo(-15,-150);c.lineTo(0,i%2?-335:-385);c.lineTo(15,-150);c.closePath();c.lineJoin='round';c.strokeStyle='#14213d';c.lineWidth=16;c.stroke();c.fillStyle=i%2?'#ffb02e':'#ffd23f';c.fill();c.restore()}
 el(0,70,172,172,'#14213d');el(0,70,158,158,'#ffb02e');el(0,70,146,146,'#ffd95a');el(-16,52,112,110,'#fff3a8');
 star4(0,-8,96,'#ffffff');
 // book
 let L='M0 120 C-70 58 -190 50 -292 84 L-292 262 C-190 230 -70 240 0 296Z',Rr='M0 120 C70 58 190 50 292 84 L292 262 C190 230 70 240 0 296Z';
 P('M-318 112 L-318 300 C-200 268 -80 278 0 334 C80 278 200 268 318 300 L318 112Z','#2f6fbe','#14213d',20);
 P(L,'#ffffff','#14213d',16);P(Rr,'#dbe9fb','#14213d',16);
 P('M-250 136 C-180 118 -105 124 -48 158 M-250 182 C-180 164 -105 170 -48 204 M250 136 C180 118 105 124 48 158 M250 182 C180 164 105 170 48 204',null,'#7fa9d8',13);c.restore()};
window.word=(s,x,y,f,lw,al='center')=>{c.save();c.font=f+'px Pb';c.textAlign=al;c.textBaseline='middle';c.lineJoin='round';c.lineWidth=lw;c.strokeStyle='#14213d';c.strokeText(s,x,y);let g=c.createLinearGradient(0,y-f*.4,0,y+f*.4);g.addColorStop(0,'#ffffff');g.addColorStop(.55,'#ffeaa0');g.addColorStop(1,'#ffc23d');c.fillStyle=g;c.fillText(s,x,y);c.restore()};
window.logo=()=>{big(1600,1600,2);let g=c.createRadialGradient(400,360,40,400,400,560);g.addColorStop(0,'#3f9dff');g.addColorStop(.6,'#1f5fd0');g.addColorStop(1,'#12307e');c.fillStyle=g;c.fillRect(0,0,800,800);c.save();c.globalAlpha=.16;for(let i=0;i<14;i++){let a=i/7*PI+.1;c.beginPath();c.moveTo(400,430);c.lineTo(400+Math.cos(a)*900,430+Math.sin(a)*900);c.lineTo(400+Math.cos(a+.2)*900,430+Math.sin(a+.2)*900);c.fillStyle='#fff';c.fill()}c.restore();mark(400,408,.86);return out(1)};
window.water=()=>{big(300,300,1);c.clearRect(0,0,300,300);mark(150,158,.42);return out(1)};
window.banner=()=>{big(2560,1440,4/3);let t=5;sky();img('c4',960,760,1.35);img('c1',260,790,1.25);img('c2',1690,790,1.25);img('c3',560,800,.8);img('c3',1330,800,.8);flare(960,250,.9);sea(700,t,960);
 for(let i=0;i<9;i++){let r=Math.ceil(i/2),e=i%2?1:-1;bird(1240+r*50,300+e*r*22-20,.7,t+i*.2)}
 c.save();c.translate(1725,560);c.rotate(-.34);whale(.5,t);c.restore();for(let i=0;i<46;i++)el(1520+R(i,1)*280,650+R(i,2)*110,3+6*R(i,3),4+8*R(i,3),i%2?'#fff':'#a9e2f7');splash(1590,730,.28,.62);
 hillc(1000,170,12,'#7ed06a','#2c9a55',.003);petals(8,22,.9);
 c.save();c.translate(112,545);c.scale(.48,.48);c.save();c.beginPath();c.rect(-600,-700,1500,1250);c.clip();person('m',{t:1,open:1,gx:.6,gy:.05,smile:1,brow:.4,wind:1});c.translate(345,50);c.scale(.94,.94);person('f',{t:1.4,open:1,gx:.6,gy:0,smile:1,brow:.7,wind:1.2});c.restore();c.restore();
 for(let i=0;i<34;i++){let x=-60+i*15,h=205+60*R(i,2),a=(R(i,3)-.5)*.45;c.save();c.translate(x,960);c.rotate(a);P(`M0 0 C-42 ${-h*.4} -28 ${-h*.8} 0 ${-h} C30 ${-h*.8} 42 ${-h*.4} 0 0Z`,['#1f7a4a','#2f9d55','#57c06a'][i%3],'#0f4a34',4);P(`M0 -10 L0 ${-h*.86}`,null,'#a9e69a',3);c.restore()}
 hillc(1090,150,22,'#8edb6b','#2c9a55',.003);grassA(960,1100,420,t);sheep(820,1010,.95,1);sheep(1010,1030,1.15,2);lion(1330,930,.5,t);
 mark(618,528,.27);word('AniScripture',745,503,100,20,'left');
 c.save();c.font='33px Pb';c.textAlign='left';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=11;c.strokeStyle='#14213d';let s='The Bible in anime, chapter by chapter';c.strokeText(s,750,588);c.fillStyle='#fff';c.fillText(s,750,588);c.restore();return out(0)};
window.thumb=()=>{big(1280,720,2/3);let t=5;sky();img('c4',960,1000,1.6);img('c1',250,1000,1.4);img('c2',1750,1000,1.3);c.save();c.globalAlpha=.9;burstLines(1330,520,.55,t,'#fff',60,620);c.restore();
 c.save();petals(8,18,1.4);c.translate(1185,555);c.scale(1.25,1.25);person('m',{t:1,open:1,gx:-.2,gy:-.1,smile:.6,brow:.8,wind:1,sun:.8});c.restore();c.save();c.translate(1660,680);c.scale(1.12,1.12);person('f',{t:1.4,open:1,gx:-.6,gy:-.1,smile:1,brow:.8,wind:1.2});c.restore();
 c.save();c.translate(560,215);leaves(t);c.restore();
 c.save();c.translate(60,0);c.rotate(-.035);word('GENESIS',10,330,205,42,'left');c.restore();
 c.save();c.translate(90,520);c.rotate(-.035);c.fillStyle='#14213d';c.beginPath();c.moveTo(0,0);c.lineTo(690,0);c.lineTo(640,170);c.lineTo(0,170);c.fill();c.fillStyle='#ffc93e';c.fillRect(0,0,22,170);c.font='112px Pb';c.textBaseline='middle';c.fillStyle='#fff';c.fillText('CHAPTER 1',52,90,570);c.restore();return out(0)};
"""
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/ep1/page.html');g.evaluate('([d,a])=>init(d,a)',[T,A]);g.add_script_tag(content=JS)
    for f,n in(('logo','logo-1600.png'),('water','aniscripture-watermark.png'),('banner','aniscripture-banner.jpg'),('thumb','genesis-1-thumbnail.jpg')):
        open('brand/'+n,'wb').write(base64.b64decode(g.evaluate(f+'()').split(',')[1]))
