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

const overview=document.querySelector('#project-video');
const playOverview=document.querySelector('.overview-play');
if(overview && playOverview){
  if(overview.textTracks.length)overview.textTracks[0].mode='showing';
  const showControls=()=>{
    playOverview.hidden=true;
    overview.controls=true;
  };
  overview.addEventListener('play',showControls,{once:true});
  overview.addEventListener('error',showControls,{once:true});
  if(overview.paused && !overview.error && !overview.currentTime){
    overview.controls=false;
    playOverview.hidden=false;
  }
  playOverview.addEventListener('click',()=>{
    showControls();
    overview.focus({preventScroll:true});
    overview.play().catch(showControls);
  });
}
const setupLink=document.querySelector('a[data-start][href="#overview"]');
if(overview && setupLink){
  setupLink.addEventListener('click',event=>{
    if(event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    overview.currentTime=Number(setupLink.dataset.start);
    overview.play().catch(()=>{overview.controls=true; if(playOverview) playOverview.hidden=true;});
  });
}
