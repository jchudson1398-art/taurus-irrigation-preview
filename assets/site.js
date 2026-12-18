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

  // Services page: underline the menu item for the section in view
  (function(){
    var irr=document.getElementById('irrigation'),lit=document.getElementById('lighting'),faq=document.getElementById('faq');
    if(!irr||!lit)return;
    var links={};document.querySelectorAll('nav.main a[data-nav]').forEach(function(a){links[a.getAttribute('data-nav')]=a;});
    function top(el){return el.getBoundingClientRect().top+window.scrollY;}
    function spy(){
      var y=window.scrollY+window.innerHeight*0.4,key='services';
      if(faq&&y>=top(faq))key='services';else if(y>=top(lit))key='lighting';else if(y>=top(irr))key='water';
      for(var k in links){if(k===key)links[k].setAttribute('aria-current','page');else links[k].removeAttribute('aria-current');}
    }
    window.addEventListener('scroll',spy,{passive:true});window.addEventListener('hashchange',function(){setTimeout(spy,60);});window.addEventListener('load',spy);spy();
  })();
  var els=document.querySelectorAll('.reveal');
  if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')});return;}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{threshold:.12});
  els.forEach(function(e){io.observe(e)});
})();
