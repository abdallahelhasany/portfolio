const pp=require('puppeteer-core');const fs=require('fs');
const P=JSON.parse(fs.readFileSync('../projects.json'));
const only=process.argv.slice(2);
const res=fs.existsSync('../cap.json')?JSON.parse(fs.readFileSync('../cap.json')):{};
(async()=>{
const b=await pp.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--disable-gpu'],headless:'new'});
for(const p of P){ if(only.length&&!only.includes(p.slug))continue;
 const pg=await b.newPage();await pg.setViewport({width:1440,height:900});
 const r={slug:p.slug,ok:false,logged:false};
 try{
  const resp=await pg.goto(p.url+'/login',{waitUntil:'networkidle2',timeout:40000});
  r.status=resp.status();
  if(r.status>=400){ const r2=await pg.goto(p.url,{waitUntil:'networkidle2',timeout:40000}); r.status=r2.status();}
  if(r.status<400){
   const has=await pg.$('input[type=password]');
   if(has&&p.email&&p.pw){
     const u=await pg.$('input[type=email],input[name=email],input[name=username],input[type=text]');
     if(u){await u.click({clickCount:3});await u.type(p.email);}
     await has.type(p.pw);
     await Promise.all([pg.waitForNavigation({waitUntil:'networkidle2',timeout:40000}).catch(()=>{}),has.press('Enter')]);
     r.logged=!(await pg.$('input[type=password]'));
   }
   r.final=pg.url();r.title=await pg.title();
   r.text=(await pg.evaluate(()=>document.body.innerText)).slice(0,300).replace(/\n+/g,' | ');
   await new Promise(s=>setTimeout(s,800));
   await pg.screenshot({path:`../shots/${p.slug}.jpg`,type:'jpeg',quality:82});
   r.ok=true;
  }
 }catch(e){r.err=String(e).slice(0,120)}
 res[p.slug]=r;console.log(JSON.stringify({...r,text:(r.text||'').slice(0,110)}));
 await pg.close();
}
fs.writeFileSync('../cap.json',JSON.stringify(res,null,1));await b.close();})();
