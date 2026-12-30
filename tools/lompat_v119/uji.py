import re
src=open('rec.py').read();INIT=re.search(r'INIT="""(.*?)"""',src,re.S).group(1)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-proxy-server','--no-sandbox']);pg=b.new_page(viewport={'width':1280,'height':720});er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.add_init_script(INIT)
    for h in range(6):
        R=[]
        for on in(0,1):
            pg.goto('about:blank');pg.goto('http://localhost:8765/index.html#uji#buka');pg.wait_for_function('window.__g&&__g.loaded',timeout=60000)
            pg.evaluate(f'__g.setS({h})');pg.evaluate('__g.bertahan()')
            for _ in range(30):
                if pg.evaluate('__g.state')=='story':pg.evaluate('__g.stNext()')
                pg.wait_for_timeout(100)
            pg.evaluate('__man=1');pg.wait_for_timeout(300)
            R.append(pg.evaluate("""on=>{__g.LJ.on=on;__man=1;const P=__g.P,o=[],k=(f,a,b,n)=>{if(f===a)__g.setKey(n,true);if(f===b)__g.setKey(n,false)};__g.bersih();P.t=0;P.animT=0;P.x=300;P.vx=0;let m=0,g=0;
             for(let f=0;f<700;f++){__g.bersih();__g.setBreak(999);k(f,10,30,'jump');k(f,90,92,'jump');k(f,150,170,'jump');k(f,152,154,'atk');k(f,240,260,'jump');k(f,242,244,'dash');k(f,330,350,'jump');k(f,334,336,'atk');k(f,346,348,'atk');k(f,400,520,'right');k(f,430,450,'jump');k(f,475,477,'atk');k(f,560,562,'jump');
              const t=Date.now();__step();m+=Date.now()-t;o.push(P.x.toFixed(2)+','+P.y.toFixed(2)+','+P.st)}return [o,m/700]}""",on))
        a,c=R[0][0],R[1][0];d=[i for i in range(700) if a[i]!=c[i]]
        print(h,'gerakan:',sorted({x.split(',')[2] for x in c}),'y min',min(float(x.split(',')[1]) for x in c),'beda:',len(d),d[:3],[(a[i],c[i]) for i in d[:2]],'ms/langkah %.2f -> %.2f'%(R[0][1],R[1][1]))
    print(er);b.close()
