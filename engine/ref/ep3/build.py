import re,subprocess
subprocess.run("cat ep3/helpers.js ep3/shots.js ep3/tail.js > ep3/scenes.js",shell=True)
p=open('ep1/page.html').read();p=p[:p.index('// ---------- new shots')]
a="null,ra(sk[3],.7),4);";assert p.count(a)==1
p=p.replace(a,a+"\n if(o.wear)o.wear(g,body,sk);")
e=open('ep2/scenes.js').read();h=e[:e.index('// ================= shots')]
open('ep3/page.html','w').write(p+h+open('ep3/scenes.js').read())
open('ep3/render.py','w').write(open('ep1/render.py').read().replace('ep1/','ep3/'))
import shutil;shutil.copy('ep1/an.json','ep3/an.json')
