const nav=document.querySelector('#nav');
const hero=document.querySelector('#hero');
if(hero && !matchMedia('(prefers-reduced-motion: reduce)').matches && !navigator.connection?.saveData){
  hero.muted=true;
  hero.play().catch(()=>{});
}
const players=[...document.querySelectorAll('video')];
players.forEach(player=>player.addEventListener('play',()=>{
  players.forEach(other=>{if(other!==player)other.pause()});
}));
// Load Drive only when a visitor selects a recording.
for(const link of document.querySelectorAll('.recording .load')){
  link.addEventListener('click',event=>{
    if(event.ctrlKey||event.metaKey||event.shiftKey||event.altKey)return;
    event.preventDefault();
    players.forEach(player=>player.pause());
    const frame=document.createElement('iframe');
    frame.title=link.closest('figure').querySelector('strong').textContent;
    frame.src=link.href;
    frame.allowFullscreen=true;
    link.replaceWith(frame);
    frame.focus();
  });
}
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
