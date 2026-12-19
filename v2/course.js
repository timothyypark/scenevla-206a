const nav=document.querySelector('#nav');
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
if(nav){
  window.addEventListener('scroll',highlight,{passive:true});
  highlight();
}
