import re,json,base64
from playwright.sync_api import sync_playwright
T=json.load(open('ep2/t.json'));A=json.load(open('ep2/an.json'))
src=open('bible-anime/brand/make.py').read();JS=src[src.index('JS=r"""')+7:src.index('"""\nwith')]
JS+=r"""
window.thumb2=()=>{big(1280,720,2/3);let t=5;G(0,1080,'#4a7fe0','#a8a0e8','#ffc0b0','#ffe8b0');glow(1200,420,1200,'#fff3c8',.9);rays(1200,360,18,.5,t,'#fffbe0',0,7);img('sun',150,1050,1.3);img('sun',1800,1000,1.2);
 bt('bb',1290,1120,1.0,0);petals(2.2,16,1.4);man(1080,520,1.12,{t:1,open:1,gx:.7,gy:-.05,smile:.9,brow:.8,sun:.8},.03);eve(1590,590,1.08,{t:1.4,open:1,gx:-.7,gy:-.05,smile:1,brow:.8,wind:1.2,sun:.6},-.03);bush(1040,100,GR,5,-100,2020,['#fff3f5','#ffb7cb','#ffd95a','#c79aff'],t);
 c.save();c.translate(60,0);c.rotate(-.035);word('GENESIS',0,310,186,42,'left');c.restore();
 c.save();c.translate(80,480);c.rotate(-.035);c.fillStyle='#14213d';c.beginPath();c.moveTo(0,0);c.lineTo(690,0);c.lineTo(640,170);c.lineTo(0,170);c.fill();c.fillStyle='#ffc93e';c.fillRect(0,0,22,170);c.font='112px Pb';c.textBaseline='middle';c.fillStyle='#fff';c.fillText('CHAPTER 2',52,90,570);c.restore();return out(0)};
"""
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/ep2/page.html');g.evaluate('([d,a])=>init(d,a)',[T,A]);g.add_script_tag(content=JS)
    open('bible-anime/brand/genesis-2-thumbnail.jpg','wb').write(base64.b64decode(g.evaluate('thumb2()').split(',')[1]))
