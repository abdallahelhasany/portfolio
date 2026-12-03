(function(){
var root=document.documentElement;
if(!root.classList.contains('js')||!window.gsap||!window.ScrollTrigger){root.classList.remove('js');return}
gsap.registerPlugin(ScrollTrigger);
var $=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
var fine=matchMedia('(pointer:fine)').matches;
var curtain=document.querySelector('.curtain');

/* split text nodes into masked words */
function splitWords(el,cls){
  var out=[];
  (function walk(n){
    Array.prototype.slice.call(n.childNodes).forEach(function(c){
      if(c.nodeType===3){
        var parts=c.textContent.split(/(\s+)/),frag=document.createDocumentFragment();
        parts.forEach(function(p){
          if(!p)return;
          if(/^\s+$/.test(p)){frag.appendChild(document.createTextNode(' '));return}
          if(cls==='sw'){var s=document.createElement('span');s.className='sw';s.textContent=p;frag.appendChild(s);out.push(s)}
          else{var w=document.createElement('span');w.className='w';var i=document.createElement('span');i.textContent=p;w.appendChild(i);frag.appendChild(w);out.push(i)}
        });
        n.replaceChild(frag,c);
      }else if(c.nodeType===1&&!c.classList.contains('rule')){walk(c)}
    });
  })(el);
  return out;
}
var splits=$('[data-split]').map(function(el){return{el:el,words:splitWords(el)}});

function revealSplit(s,delay){
  gsap.to(s.words,{y:0,duration:1.15,ease:'power4.out',stagger:.07,delay:delay||0});
}

/* scroll-driven pieces */
function scrollSetup(){
  splits.forEach(function(s){
    if(s.el.closest('.hero')||s.el.closest('.ph'))return;
    ScrollTrigger.create({trigger:s.el,start:'top 88%',once:true,onEnter:function(){revealSplit(s)}});
  });
  $('.fade').forEach(function(el){
    if(el.closest('.hero')||el.closest('.ph'))return;
    ScrollTrigger.create({trigger:el,start:'top 92%',once:true,onEnter:function(){gsap.to(el,{opacity:1,y:0,duration:1.1,ease:'power3.out'})}});
  });
  $('.stmt p:not(.eyebrow)').forEach(function(p){
    var words=splitWords(p,'sw');
    gsap.fromTo(words,{opacity:.16},{opacity:1,ease:'none',stagger:.12,scrollTrigger:{trigger:p,start:'top 78%',end:'bottom 55%',scrub:true}});
  });
  $('.media').forEach(function(m){
    gsap.fromTo(m,{clipPath:'inset(9% 5% 9% 5%)'},{clipPath:'inset(0% 0% 0% 0%)',ease:'none',scrollTrigger:{trigger:m,start:'top 96%',end:'top 45%',scrub:true}});
    var img=m.querySelector('img');
    if(img){gsap.fromTo(img,{scale:1.14,yPercent:-5},{yPercent:5,ease:'none',scrollTrigger:{trigger:m,start:'top bottom',end:'bottom top',scrub:true}})}
  });
  $('.phone').forEach(function(p){
    gsap.fromTo(p,{y:50},{y:-40,ease:'none',scrollTrigger:{trigger:p.parentNode,start:'top bottom',end:'bottom top',scrub:true}});
  });
  $('.marq').forEach(function(m){
    var t=m.querySelector('.t');t.innerHTML=t.innerHTML+t.innerHTML;
    var tw=gsap.to(t,{xPercent:-50,duration:46,ease:'none',repeat:-1});
    ScrollTrigger.create({trigger:m,start:'top bottom',end:'bottom top',onUpdate:function(self){var v=Math.min(Math.abs(self.getVelocity())/300,4);gsap.to(tw,{timeScale:1+v,duration:.2,overwrite:true});gsap.to(tw,{timeScale:1,duration:1.2,delay:.25})}});
  });
  $('[data-count]').forEach(function(c){
    var end=+c.getAttribute('data-count'),o={v:0};
    ScrollTrigger.create({trigger:c,start:'top 85%',once:true,onEnter:function(){gsap.to(o,{v:end,duration:1.8,ease:'power2.out',onUpdate:function(){var v=Math.round(o.v);c.textContent=document.documentElement.lang==='ar'?v.toLocaleString('ar-EG',{useGrouping:false}):v}})}});
  });
}

/* hero / page head entrance */
function start(){
  var delay=0;
  splits.forEach(function(s){if(s.el.closest('.hero')||s.el.closest('.ph')){revealSplit(s,delay);delay+=.15}});
  gsap.to($('.hero .fade, .ph .fade'),{opacity:1,y:0,duration:1.1,ease:'power3.out',stagger:.12,delay:.5});
  scrollSetup();
  ScrollTrigger.refresh();
}

/* intro (home, first visit) */
function runIntro(){
  var intro=document.querySelector('.intro');
  if(!intro||root.classList.contains('noint')){start();return}
  try{sessionStorage.setItem('intro','1')}catch(e){}
  var n=intro.querySelector('.n'),txt=n.textContent;n.textContent='';
  var rtl=document.documentElement.lang==='ar';
  (rtl?txt.split(' '):txt.split('')).forEach(function(ch,k){var i=document.createElement('i');i.textContent=(!rtl&&ch===' ')?'\u00a0':ch;n.appendChild(i);if(rtl)n.appendChild(document.createTextNode(' '))});
  var tl=gsap.timeline();
  tl.to(n.querySelectorAll('i'),{y:0,duration:.9,ease:'power4.out',stagger:.035},.15)
    .to(intro.querySelector('.a'),{opacity:1,duration:.8},.8)
    .to(intro,{yPercent:-100,duration:1.0,ease:'power4.inOut'},2.1)
    .add(function(){intro.style.display='none';start()},2.55);
}

/* page transition in/out */
function boot(){
  if(root.classList.contains('pt-in')){
    gsap.set(curtain,{yPercent:0});
    gsap.to(curtain,{yPercent:-100,duration:.95,ease:'power4.inOut',delay:.08,onComplete:function(){root.classList.remove('pt-in')}});
    gsap.delayedCall(.45,start);
  }else runIntro();
}
function go(href){
  try{sessionStorage.setItem('pt','1')}catch(e){}
  gsap.fromTo(curtain,{yPercent:100},{yPercent:0,duration:.75,ease:'power4.inOut',onComplete:function(){location.href=href}});
}
document.addEventListener('click',function(e){
  var lg=e.target.closest&&e.target.closest('a[data-lang]');
  if(lg){try{localStorage.setItem('lang',lg.getAttribute('data-lang'));sessionStorage.setItem('langset','1')}catch(x){}}
  var a=e.target.closest&&e.target.closest('a[href]');
  if(!a||e.defaultPrevented||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button)return;
  if(a.target||a.hasAttribute('download'))return;
  var u=new URL(a.href,location.href);
  if(u.origin!==location.origin)return;
  if(u.pathname===location.pathname&&u.hash)return;
  if(u.pathname===location.pathname&&!u.hash){e.preventDefault();return}
  e.preventDefault();
  var sh=document.querySelector('.sheet');if(sh)sh.classList.remove('open');
  go(a.href);
});
window.addEventListener('pageshow',function(e){if(e.persisted){gsap.set(curtain,{yPercent:100});root.classList.remove('pt-in')}});

/* menu */
var mb=document.querySelector('.menu'),sheet=document.querySelector('.sheet');
if(mb&&sheet){mb.addEventListener('click',function(){var o=sheet.classList.toggle('open');mb.setAttribute('aria-expanded',o);document.querySelector('.hdr').classList.toggle('open',o);mb.textContent=o?mb.getAttribute('data-close'):mb.getAttribute('data-open')})}

/* cursor, glow, peek */
if(fine){
  var cur=document.querySelector('.cur'),cx=gsap.quickTo(cur,'x',{duration:.25,ease:'power3'}),cy=gsap.quickTo(cur,'y',{duration:.25,ease:'power3'});
  window.addEventListener('mousemove',function(e){cx(e.clientX);cy(e.clientY);cur.classList.add('on')});
  document.addEventListener('mouseleave',function(){cur.classList.remove('on')});
  $('[data-cursor]').forEach(function(el){
    el.addEventListener('mouseenter',function(){cur.textContent=el.getAttribute('data-cursor');cur.classList.add('big')});
    el.addEventListener('mouseleave',function(){cur.textContent='';cur.classList.remove('big')});
  });
  var glow=document.querySelector('.glow');
  if(glow){
    var gx=gsap.quickTo(glow,'x',{duration:1.6,ease:'power3'}),gy=gsap.quickTo(glow,'y',{duration:1.6,ease:'power3'});
    gx(innerWidth*.72);gy(innerHeight*.38);
    document.querySelector('.hero').addEventListener('mousemove',function(e){gx(e.clientX);gy(e.clientY)});
  }
  var peek=document.querySelector('.peek');
  if(peek){
    var img=peek.querySelector('img');
    $('.feat a').forEach(function(a){
      a.addEventListener('mouseenter',function(){var n=a.getAttribute('data-img');if(img.getAttribute('src')===n)return;gsap.to(img,{opacity:0,duration:.18,onComplete:function(){img.src=n;gsap.to(img,{opacity:1,duration:.35})}})});
    });
  }
}else{var g=document.querySelector('.glow');if(g)gsap.set(g,{x:innerWidth*.7,y:innerHeight*.35})}

var hd=document.querySelector('.hdr'),ly=0;function hdUp(){var y=window.pageYOffset||document.documentElement.scrollTop;hd.classList.toggle('solid',y>8);if(y>140&&y>ly+4)hd.classList.add('hide');else if(y<ly-4||y<140)hd.classList.remove('hide');ly=y}window.addEventListener('scroll',hdUp,{passive:true});window.addEventListener('load',hdUp);hdUp();
window.addEventListener('load',function(){ScrollTrigger.refresh()});
window.__ok=1;
boot();
})();

(function(){var box=document.getElementById('rbox');if(!box)return;var fr=box.querySelector('iframe'),last=null;
function emb(u){var m=u.match(/\/(?:reel|p)\/([^\/?]+)/);return 'https://www.instagram.com/reel/'+m[1]+'/embed/'}
function open(b){last=b;box.querySelector('.ropen').href=b.getAttribute('data-reel');fr.src=emb(b.getAttribute('data-reel'));box.hidden=false;document.documentElement.style.overflow='hidden';box.querySelector('.rclose').focus()}
function close(){box.hidden=true;fr.src='about:blank';document.documentElement.style.overflow='';if(last)last.focus()}
document.querySelectorAll('.reel').forEach(function(b){b.addEventListener('click',function(){open(b)})});
box.querySelector('.rclose').addEventListener('click',close);
box.addEventListener('click',function(e){if(e.target===box)close()});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!box.hidden)close()});
})();
