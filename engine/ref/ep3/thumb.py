import json,base64
from playwright.sync_api import sync_playwright
T=json.load(open('ep3/t.json'));A=json.load(open('ep3/an.json'))
src=open('bible-anime/brand/make.py').read();JS=src[src.index('JS=r"""')+7:src.index('"""\nwith')]
JS+=r"""
window.thumb3=()=>{big(1280,720,2/3);let t=5.2;G(0,1080,'#1a1450','#7a2a6a','#ff7a5a','#ffc07a');glow(1250,480,1000,'#ffd08a',.8);fan(1250,480,22,'rgba(255,235,190,.16)',t);
 snake(u=>[1700+u*420-Math.sin(u*PI)*120,360+ss(u*1.2)*560+Math.sin(u*4)*40],190,{n:70,w:()=>1});sHead(1560,330,1.3,t,{open:.55,glow:.3});
 eve(1050,600,1.3,{t:1.4,open:1,gx:.75,gy:-.1,smile:-.1,brow:1.3,wind:1.1,sun:.7},-.03);bush(1085,90,['#2a1a48','#4a2a5a','#8a4a6a','#e09a7a'],5,-100,2020,['#ffb7cb','#fff3f5'],t);hold(1500,800,.85,-.12,SKF,()=>forb(0,10,.68));
 c.save();c.translate(50,-30);c.rotate(-.035);word('GENESIS',0,310,176,42,'left');c.restore();
 c.save();c.translate(60,440);c.rotate(-.035);c.fillStyle='#14213d';c.beginPath();c.moveTo(0,0);c.lineTo(650,0);c.lineTo(600,160);c.lineTo(0,160);c.fill();c.fillStyle='#ffc93e';c.fillRect(0,0,22,160);c.font='104px Pb';c.textBaseline='middle';c.fillStyle='#fff';c.fillText('CHAPTER 3',52,84,530);c.restore();return out(0)};
"""
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/ep3/page.html');g.evaluate('([d,a])=>init(d,a)',[T,A]);g.add_script_tag(content=JS)
    open('bible-anime/brand/genesis-3-thumbnail.jpg','wb').write(base64.b64decode(g.evaluate('thumb3()').split(',')[1]))
