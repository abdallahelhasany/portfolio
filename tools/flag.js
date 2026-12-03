const pp=require('puppeteer-core');
const S=[['beam','https://beamstudy.org'],['rox','https://ro-x.vercel.app'],['tabe3','https://tabe3.electroagency.net'],['electro','https://electroagency.net']];
(async()=>{const b=await pp.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox','--use-gl=swiftshader','--enable-unsafe-swiftshader'],headless:'new'});
for(const [n,u] of S){
 for(const [k,w,h,s] of [['d',1440,900,1],['m',390,844,2]]){
  const pg=await b.newPage();await pg.setViewport({width:w,height:h,deviceScaleFactor:s});
  try{await pg.goto(u,{waitUntil:'networkidle2',timeout:45000});}catch(e){console.log(n,'goto',String(e).slice(0,60))}
  await new Promise(r=>setTimeout(r,6000));
  await pg.screenshot({path:`../flag/${n}-${k}.png`});
  if(k=='d'){await pg.evaluate(()=>window.scrollTo(0,900));await new Promise(r=>setTimeout(r,2500));await pg.screenshot({path:`../flag/${n}-d2.png`});}
  await pg.close();}
}
await b.close()})();
