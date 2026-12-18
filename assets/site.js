(function(){
  var v=document.getElementById('heroVideo'),cap=document.getElementById('heroCaption'),d=document.getElementById('btnDay'),n=document.getElementById('btnNight'),p=document.getElementById('btnPlay'),ico=document.getElementById('icoPlay');
  if(v){
  var NIGHT_AT=6.0, NIGHT_SEEK=7.6, PAUSE='<path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z"/>', PLAY='<path d="M8 5v14l11-7z"/>';
  function sync(){var night=v.currentTime>=NIGHT_AT&&v.currentTime<(v.duration||11)-0.5;d.setAttribute('aria-pressed',!night);n.setAttribute('aria-pressed',night);var t=night?'Brilliant by night.':'Beautiful by day.';if(cap.textContent!==t)cap.textContent=t;}
  function icon(){ico.innerHTML=v.paused?PLAY:PAUSE;p.setAttribute('aria-label',v.paused?'Play video':'Pause video');}
  v.addEventListener('timeupdate',sync);v.addEventListener('seeked',sync);v.addEventListener('play',icon);v.addEventListener('pause',icon);
  d.addEventListener('click',function(){v.currentTime=0;});
  n.addEventListener('click',function(){v.currentTime=NIGHT_SEEK;});
  p.addEventListener('click',function(){v.paused?v.play():v.pause();});
  ['seeNight'].forEach(function(id){var el=document.getElementById(id);if(el)el.addEventListener('click',function(){v.currentTime=NIGHT_SEEK;v.play();});});
  if(window.matchMedia('(prefers-reduced-motion: reduce)').matches){v.removeAttribute('autoplay');v.pause();}
  icon();
  }

  // mobile menu
  (function(){
    var btn=document.querySelector('.menubtn'),panel=document.getElementById('mobnav');
    if(!btn||!panel)return;
    function set(open){panel.hidden=!open;btn.setAttribute('aria-expanded',open);btn.setAttribute('aria-label',open?'Close menu':'Open menu');}
    btn.addEventListener('click',function(){set(panel.hidden);});
    panel.addEventListener('click',function(e){if(e.target.closest('a'))set(false);});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!panel.hidden){set(false);btn.focus();}});
    window.addEventListener('resize',function(){if(window.innerWidth>900&&!panel.hidden)set(false);});
  })();
  var els=document.querySelectorAll('.reveal');
  if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')});return;}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{threshold:.12});
  els.forEach(function(e){io.observe(e)});
})();
