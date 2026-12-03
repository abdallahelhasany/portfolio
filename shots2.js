const pp=require('puppeteer-core');const {spawn}=require('child_process');
const srv=spawn('python3',['-m','http.server','8766','-d','site'],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const [,,page,vn,...ys]=process.argv;
(async()=>{await sleep(800);
const b=await pp.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox'],headless:'new'});
const [w,h,sc]=vn=='m'?[390,844,2]:[1440,900,1];
const pg=await b.newPage();await pg.setViewport({width:w,height:h,deviceScaleFactor:sc});
await pg.goto(`http://localhost:8766/${page}.html`,{waitUntil:'load'});await sleep(4800);
let i=0;for(const y of ys){
 const H=await pg.evaluate(()=>document.documentElement.scrollHeight);
 const target=y.endsWith('%')?H*parseFloat(y)/100:+y;
 const cur=await pg.evaluate(()=>scrollY);const n=12;
 for(let k=1;k<=n;k++){await pg.evaluate(v=>window.scrollTo(0,v),cur+(target-cur)*k/n);await sleep(60)}
 await sleep(1700);await pg.screenshot({path:`out/s-${page.replace("/","_")}-${vn}-${i++}.png`});}
await b.close();srv.kill();})();
