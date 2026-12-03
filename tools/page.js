const pp=require('puppeteer-core');
(async()=>{const b=await pp.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--allow-file-access-from-files'],headless:'new'});
for(const [name,w,h] of [['desktop',1440,900],['mobile',390,844]]){
 const pg=await b.newPage();await pg.setViewport({width:w,height:h,deviceScaleFactor:name=='mobile'?2:1});
 await pg.goto('file:///home/sandbox/work/site/index.html',{waitUntil:'networkidle0'});
 await pg.evaluate(async()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'));await Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>i.onload=i.onerror=r)));await document.fonts.ready});
 await new Promise(r=>setTimeout(r,1500));
 const H=await pg.evaluate(()=>document.documentElement.scrollHeight);
 const ow=await pg.evaluate(()=>document.documentElement.scrollWidth);
 console.log(name,H,'scrollW',ow);
 await pg.screenshot({path:`../out-${name}-top.png`});
 await pg.evaluate(()=>document.getElementById('c2').scrollIntoView());await new Promise(r=>setTimeout(r,500));
 await pg.screenshot({path:`../out-${name}-mid.png`});
 await pg.evaluate(()=>window.scrollTo(0,document.documentElement.scrollHeight));await new Promise(r=>setTimeout(r,500));
 await pg.screenshot({path:`../out-${name}-end.png`});
 await pg.screenshot({path:`../out-${name}-full.jpg`,fullPage:true,type:'jpeg',quality:60});
 await pg.close();}
await b.close()})();
