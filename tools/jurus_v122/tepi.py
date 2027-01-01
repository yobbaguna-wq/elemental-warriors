import sys
from playwright.sync_api import sync_playwright
INIT=open('tools/lompat_v119/rec.py').read().split('INIT="""')[1].split('"""')[0]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox']);c=b.new_context(service_workers='block',viewport={'width':1280,'height':720});E=[]
    pg=c.new_page();pg.on('pageerror',lambda e:E.append(str(e)[:400]));pg.on('response',lambda r:E.append((r.status,r.url)) if r.status>=400 else 0);pg.add_init_script(INIT)
    pg.goto('http://localhost:8765/index.html#uji#buka');pg.wait_for_function('window.__g&&__g.loaded',timeout=90000)
    print('versi',pg.evaluate("document.body.innerText.match(/versi \\d+/)||document.documentElement.innerHTML.match(/'versi \\d+'/)[0]"))
    S="()=>{__step();return [__g.state,__g.P.st,__g.P.hp|0,!!__g.FIN,!!__g.SKR,!!__g.RJ,__g.P.y]}"
    def langkah(n,f=None):
        for i in range(n):
            r=pg.evaluate(S)
            if r[0]=='story':pg.evaluate('__g.stNext()')
            if f and f(r):return i,r
        return n,r
    for h in range(6):
        for kasus in('bosmati','kalah','jeda'):
            pg.evaluate('window.__man=0');pg.evaluate(f'__g.setS({h})');pg.evaluate('__g.mulai(0,3)' if kasus=='bosmati' else '__g.bertahan()')
            pg.wait_for_timeout(700)
            for _ in range(20):
                if pg.evaluate('__g.state')=='story':pg.evaluate('__g.stNext()');pg.wait_for_timeout(50)
            pg.evaluate('__man=1');pg.wait_for_timeout(60)
            if kasus=='bosmati':
                pg.evaluate('__g.bersih();__g.spawnBoss()');langkah(260)
                pg.evaluate('()=>{const e=__g.boss;e.skr=0;e.x=__g.P.x+75;e.hp=40;e.cd=999;__g.P.face=1;__g.P.en=60;__g.P.st="idle"}')
                pg.evaluate("__g.setKey('atk',false)")
                # hilangkan pukulan pertama: naikkan darah sampai jurus mulai
                pg.evaluate("__g.setKey('atk',true)")
                i,r=langkah(60,lambda r:(pg.evaluate('__g.boss&&!__g.FIN&&(__g.boss.hp=Math.max(__g.boss.hp,40))'),r[1]=='j2')[1])
                mulai=r[1];pg.evaluate('__g.boss&&(__g.boss.hp=10)');i,r=langkah(900,lambda r:r[4]);pg.evaluate("__g.setKey('atk',false)");j,r2=langkah(700,lambda r:r[0]=='story' and False)
                print(h,kasus,mulai,'->SKR',r[4],'akhir',r2[:3],pg.evaluate('!!__g.goPh||__g.state'))
            else:
                pg.evaluate('()=>{__g.bersih();__g.setBreak(99999);__g.P.en=60;const e=__g.spawn("gen");e.x=__g.P.x-60}');pg.evaluate("__g.setKey('atk',true)");i,r=langkah(60,lambda r:r[1]=='j2');m=r[1];langkah(20)
                if kasus=='kalah':
                    pg.evaluate("()=>{__g.P.hp=1;for(let i=0;i<400&&__g.P.hp>0;i++){__g.P.inv=0;__g.hurtP(500,__g.P.x-60);__step()}}");langkah(60);print(h,kasus,m,pg.evaluate('[__g.state,__g.P.st,__g.P.y]'))
                else:
                    a=pg.evaluate("()=>{const t=__g.P.t;__g.setKey('back',true);__step();__g.setKey('back',false);for(let i=0;i<30;i++)__step();return[t,__g.P.t,__g.state]}");pg.evaluate("()=>{__g.setKey('back',true);__step();__g.setKey('back',false)}");k,r=langkah(300,lambda r:r[1]!='j2');print(h,kasus,m,a,'lanjut',r[:3],r[6])
            pg.evaluate("__g.setKey('atk',false)")
    print('ERR',E[:5]);b.close()
