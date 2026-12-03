const pp=require('puppeteer-core');const {spawn}=require('child_process');
const srv=spawn('python3',['-m','http.server','8766','-d','site'],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{await sleep(800);
const b=await pp.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox'],headless:'new'});
const only=process.argv[2]||'all';
for(const [vn,w,h,sc] of [['d',1440,900,1],['m',390,844,2]]){
 if(only!='all'&&only!=vn)continue;
 const pg=await b.newPage();await pg.setViewport({width:w,height:h,deviceScaleFactor:sc});
 const errs=[];pg.on('pageerror',e=>errs.push(String(e).slice(0,100)));pg.on('console',m=>{if(m.type()=='error')errs.push(m.text().slice(0,100))});pg.on('requestfailed',r=>errs.push('FAIL '+r.url().slice(-60)));
 await pg.goto('http://localhost:8766/ar/index.html',{waitUntil:'load'});
 await sleep(900);await pg.screenshot({path:`out/ar-${vn}-intro1.png`});
 await sleep(3600);await pg.screenshot({path:`out/ar-${vn}-home0.png`});
 for(const name of ['index','work','systems','about','contact']){
  await pg.goto(`http://localhost:8766/ar/${name}.html`,{waitUntil:'load'});await sleep(2500);
  await pg.screenshot({path:`out/ar-${vn}-${name}-top.png`});
  const H=await pg.evaluate(()=>document.documentElement.scrollHeight);
  const step=Math.round(h*0.6);
  for(let y=0;y<H;y+=step){await pg.evaluate(y=>window.scrollTo(0,y),y);await sleep(180)}
  await sleep(1200);
  const ow=await pg.evaluate(()=>document.documentElement.scrollWidth);
  console.log(vn,name,'H',H,'scrollW',ow,'vw',w);
  await pg.evaluate(()=>window.scrollTo(0,0));await sleep(600);
  await pg.screenshot({path:`out/ar-${vn}-${name}-full.jpg`,fullPage:true,type:'jpeg',quality:55});
 }
 console.log(vn,'errors',[...new Set(errs)].slice(0,8));
 await pg.close();}
await b.close();srv.kill();})();
