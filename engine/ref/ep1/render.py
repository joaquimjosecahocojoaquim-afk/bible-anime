import sys,json,base64,subprocess,os,time
from playwright.sync_api import sync_playwright
T=json.load(open('ep1/t.json'));A=json.load(open('ep1/an.json'))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto('file:///home/claude/ep1/page.html')
    r=g.evaluate('([d,a])=>init(d,a)',[T,A]);sh=lambda t:base64.b64decode(g.evaluate('t=>shot(t)',t).split(',')[1])
    if sys.argv[1]=='still':
        print(r);t0=time.time();ts=[float(x) for x in sys.argv[2:]]
        for i,t in enumerate(ts):open(f'ep1/s{i:02}.jpg','wb').write(sh(t))
        print((time.time()-t0)/len(ts))
    else:
        for seg in sys.argv[1:]:
            a=int(seg)*300;z=min(T['frames'],a+300);o=f'ep1/seg{int(seg):02}.mp4'
            if a>=z or os.path.exists(o):continue
            f=subprocess.Popen(f'ffmpeg -y -v error -f mjpeg -framerate 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 19 -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -r 30 {o}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
            for i in range(a,z):f.stdin.write(sh(i/30))
            f.stdin.close();assert f.wait()==0;os.rename(o+'.tmp.mp4',o)
