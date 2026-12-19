const menu=document.querySelector('.menu'),nav=document.querySelector('#nav');
menu.hidden=false;
function expand(open){
  menu.setAttribute('aria-expanded',String(open));
  menu.textContent=open?'Close':'Menu';
  nav.classList.toggle('open',open);
}
menu.onclick=()=>expand(!nav.classList.contains('open'));
document.addEventListener('click',e=>{if(!menu.contains(e.target))expand(false)});
document.addEventListener('keydown',e=>{if(e.key==='Escape' && nav.classList.contains('open')){expand(false);menu.focus()}});
const yaw=document.getElementById('yaw');
function update(){
  const a=+yaw.value, angle=a*Math.PI/180;
  const format=x=>(Math.abs(x)<0.005?0:x).toFixed(2);
  document.querySelector('#rotation').setAttribute('transform','rotate('+(-a)+' 200 135)');
  document.querySelector('#degrees').textContent=a+'°';
  document.querySelector('#offset').textContent='1 m forward → ('+format(Math.cos(angle))+', '+format(Math.sin(angle))+') m in world XY';
}
yaw.oninput=update;
update();
const hero=document.querySelector('#hero');
if(!matchMedia('(prefers-reduced-motion: reduce)').matches && !navigator.connection?.saveData){
  hero.muted=true;
  hero.play().catch(()=>{});
}
const players=[...document.querySelectorAll('video')];
players.forEach(player=>player.addEventListener('play',()=>{
  players.forEach(other=>{if(other!==player)other.pause()});
}));
const sections=[...document.querySelectorAll('section')];
function highlight(){
  const cur=sections.filter(s=>s.getBoundingClientRect().top<150).pop();
  for(const link of nav.querySelectorAll('a')){
    if(link.hash==='#'+cur?.id)link.setAttribute('aria-current','location');
    else link.removeAttribute('aria-current');
  }
}
window.addEventListener('scroll',highlight,{passive:true});
highlight();
