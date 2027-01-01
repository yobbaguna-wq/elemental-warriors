import time,json
from playwright.sync_api import sync_playwright
INIT="window.__s=7;Math.random=()=>{window.__s=(window.__s*16807)%2147483647;return window.__s/2147483647};"
def buka(p,hal='uji_j2.html'):
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox','--mute-audio']);g=b.new_page(viewport={'width':1280,'height':720});g.on('pageerror',lambda e:print('ERR',str(e)[:300]));g.add_init_script(INIT)
    g.goto('http://localhost:8765/'+hal+'#uji#buka');g.wait_for_function('window.__g&&__g.loaded',timeout=90000);g.evaluate("window.__cepat=1;window.requestAnimationFrame=()=>1");return b,g
if __name__=='__main__':
  with sync_playwright() as p:
    b,g=buka(p)
    for h in range(6):
        t=time.time();o=[g.evaluate(f"__uji.lab({h},{n},'{c}',3)") for n in(1,5) for c in(['biasa','jurus']+(['j2'] if h in(1,2) else []))]
        q=[g.evaluate(f"__uji.bos({h},{c},5,{1 if h in(1,2) else 0})") for c in(3,7)];w=g.evaluate(f"__uji.surv({h},5,0)")
        print(h,o,q,w,round(time.time()-t,1))
    b.close()
