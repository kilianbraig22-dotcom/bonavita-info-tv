/* Mitmach-Folie für beide TVs (training und physio): „Mythos oder Fakt?“, „Schätzfrage“ und „Welcher Muskel ist das?“.
   Inhalte: training/content.json, Eintrag mit Feld "mitmachen" (pflegt der Quiz-Agent täglich, siehe agents/quiz.md).
   Jede Runde der Schleife zeigt die nächste Aufgabe des Tages (Zähler im Browser), so ist jede Runde anders.
   Nur Code hier; Texte nie hier eintragen. */
(function(){
  var css=''
  +'.slide.mm{justify-content:flex-start;padding-top:200px;padding-bottom:110px}'
  +'.slide.mm h2{font-size:72px;line-height:1.08;max-width:1150px;min-height:156px}'
  +'.slide.mm .kicker{font-size:34px}'
  +'.slide.mm .lead{max-width:1150px;font-size:36px;line-height:1.3;margin-top:8px;min-height:96px}'
  +'.mm .mmo{display:flex;flex-direction:column;gap:14px;margin:22px 0 18px;align-items:flex-start}'
  +'.mm .mmo.row{flex-direction:row;gap:28px}'
  +'.mm .mmo span{display:flex;align-items:center;gap:20px;padding:14px 38px 14px 16px;border-radius:999px;border:3px solid rgba(255,255,255,.45);font-size:38px;font-weight:700;line-height:1.1}'
  +'.mm .mmo.row span{padding:18px 54px;font-size:48px}'
  +'.mm .mmo b{display:inline-flex;width:48px;height:48px;border-radius:50%;background:rgba(255,255,255,.2);align-items:center;justify-content:center;font-size:28px}'
  +'.mm .mmo span.ok{background:var(--lime);color:#10203a;border-color:transparent}'
  +'.mm .mmo span.no{opacity:.3}'
  +'.mm .mmt{display:flex;align-items:center;gap:22px;margin-bottom:10px}'
  +'.mm .mmt i{display:block;width:620px;height:10px;border-radius:5px;background:rgba(255,255,255,.18);overflow:hidden;position:relative}'
  +'.mm .mmt i u{position:absolute;left:0;top:0;height:100%;width:100%;background:var(--lime);transform-origin:0 50%}'
  +'.mm .mmt em{font-style:normal;font-size:44px;font-weight:800;min-width:70px}'
  +'.mm .mmt.off{visibility:hidden}'
  +'.mm .mmz{font-size:120px;line-height:1;font-weight:800;color:var(--lime);margin:26px 0 22px;min-height:120px}'
  +'.mm .mmb{position:absolute;right:170px;top:160px;width:430px;height:860px}'
  +'.mm .mmb svg{width:100%;height:100%;display:block}'
  +'.mm .mmb .mu{fill:rgba(225,235,245,.30);stroke:none}'
  +'.mm .mmb .mu.nb{fill:rgba(225,235,245,.18)}'
  +'.mm .mmb .mu.hi{fill:#ff4d4d;filter:drop-shadow(0 0 1.6px rgba(255,90,90,.9))}'
  +'.mm .mmf{font-size:34px;line-height:1.25;margin:0 0 14px;max-width:1150px;color:var(--lime)}'
  +'.mm .mmf i{font-weight:700}'
  +'.mm .mmb small{position:absolute;left:0;right:0;bottom:-6px;text-align:center;font-size:26px;letter-spacing:.12em;text-transform:uppercase;opacity:.7}';
  var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);

  /* Muskelkarte (viewBox 0 0 100 200), Vorder- (v) und Rückseite (r).
     Umrisse aus react-body-highlighter 2.0.5 (MIT-Lizenz, (c) Giavinh Lam), Namen angepasst. Ids mit _ am Anfang (v_, r_) sind nur Körperfläche. */
  var M={"brustmuskel":["v",["51.8 41.6 51.0 55.1 57.9 57.9 67.7 55.5 70.6 47.3 62.0 41.6","29.7 46.5 31.4 55.5 40.8 57.9 48.1 55.1 47.7 42.0 37.5 42.0"]],"schraege_bauchmuskeln":["v",["68.5 63.2 67.3 57.1 58.7 59.5 60 64.0 60.4 83.2 65.7 78.7 66.5 69.7","33.8 78.3 33.0 71.8 31.0 63.2 32.2 57.1 40.8 59.1 39.1 63.2 39.1 83.6"]],"bauchmuskel":["v",["56.3 59.1 57.9 64.0 58.3 77.9 58.3 92.6 56.3 98.3 55.1 104.0 51.4 107.7 51.0 84.4 50.6 67.3 51.0 57.1","43.6 58.7 48.5 57.1 48.9 67.3 48.5 84.4 48.1 107.3 44.4 103.6 40.8 91.4 40.8 78.3 41.2 64.4"]],"bizeps":["v",["16.7 68.1 17.9 71.4 22.8 66.1 28.9 53.8 27.7 49.3 20.4 55.9","71.4 49.3 70.2 54.6 76.3 66.1 81.6 71.8 82.8 68.9 78.7 55.5"]],"deltamuskel":["v",["78.3 53.0 79.5 47.7 79.1 41.2 75.9 37.9 71.0 36.3 72.2 42.8 71.4 47.3","28.1 47.3 21.2 53.0 20 47.7 20.4 40.8 24.4 37.1 28.5 37.1 26.9 43.2"]],"adduktoren":["v",["52.6 110.2 54.2 124.8 60 110.2 62.0 100 64.8 94.2 60 92.6 56.7 104.4","47.7 110.6 44.8 125.3 42.0 115.9 40.4 113.0 39.5 107.3 37.9 102.4 34.6 93.8 39.5 92.2 41.6 99.1 43.6 105.3"]],"quadrizeps":["v",["34.6 98.7 37.1 108.1 37.1 127.7 34.2 137.1 31.0 132.6 29.3 120 28.1 111.4 29.3 100.8 32.2 94.6","63.2 105.7 64.4 100 66.9 94.6 70.2 101.2 71.0 111.8 68.1 133.0 65.3 137.5 62.4 128.5 62.0 111.4","38.7 129.3 38.3 112.2 41.2 118.3 44.4 129.3 42.8 135.1 40 146.1 36.3 146.5 35.5 140","59.5 145.7 55.5 128.9 60.8 113.8 61.2 130.2 64.0 139.5 62.8 146.5","32.6 138.3 26.5 145.7 25.7 136.7 25.7 127.3 26.9 114.2 29.3 133.4","71.8 113.0 73.8 124.0 73.8 140.4 72.6 145.7 66.5 138.3 70.2 133.4"]],"schienbeinmuskel":["v",["71.4 160.4 73.4 153.4 76.7 161.2 79.5 167.7 78.3 187.7 79.5 195.5 74.6 195.5","24.8 194.6 27.7 164.8 28.1 160.4 26.1 154.2 24.8 157.5 22.4 161.6 20.8 167.7 22.0 188.1 20.8 195.5","72.6 195.1 69.7 159.1 65.3 158.3 64.0 162.4 64.0 165.3 65.7 177.1","35.5 158.3 35.9 162.4 35.9 166.9 35.1 172.2 35.1 176.7 32.2 182.0 30.6 187.3 26.9 194.6 27.3 187.7 28.1 180.4 28.5 175.5 28.9 169.7 29.7 164.0 30.2 158.7"]],"v_":["v",["69.3 55.5 69.3 61.6 75.9 72.6 77.5 70.2 75.5 67.3","22.4 69.3 29.7 55.5 29.7 60.8 22.8 73.0","55.5 23.6 50.6 33.4 50.6 39.1 61.6 40 70.6 44.8 69.3 36.7 63.2 35.1 58.3 30.6","28.9 44.8 30.2 37.1 36.3 35.1 41.2 30.2 44.4 24.4 48.9 33.8 48.5 39.1 37.9 39.5","42.4 2.8 40 11.8 42.0 19.5 46.1 23.2 49.7 25.3 54.6 22.4 57.5 19.1 59.1 10.2 57.1 2.4 49.7 0","33.8 140 34.6 143.2 35.5 147.3 36.3 151.0 35.1 156.7 29.7 156.7 27.3 152.6 27.3 147.3 30.2 144.0","65.7 140 72.2 147.7 72.2 152.2 69.7 157.1 64.8 156.7 62.8 151.0","6.1 88.5 10.2 75.1 14.6 70.2 16.3 74.2 19.1 73.4 4.4 97.5 0 100","84.4 69.7 83.2 73.4 80 73.0 95.1 98.3 100 100.4 93.4 89.3 89.7 76.3","77.5 72.2 77.5 77.5 80.4 84.0 85.3 89.7 92.2 101.2 94.6 99.5","6.9 101.2 13.4 90.6 18.7 84.0 21.6 77.1 21.2 71.8 4.8 98.7"]],"trapezmuskel":["r",["44.6 21.7 47.6 21.7 47.2 38.2 47.6 64.6 38.2 53.1 35.3 40.8 31.0 36.5 39.1 33.1 43.8 27.2","52.3 21.7 55.7 21.7 56.5 27.2 60.8 32.7 68.9 36.5 64.6 40.4 61.7 53.1 52.3 64.6 53.1 38.2"]],"hinterer_deltamuskel":["r",["29.3 37.0 22.9 39.1 17.4 44.2 18.2 53.6 24.2 49.3 27.2 46.3","71.0 37.0 78.2 39.5 82.5 44.6 81.7 53.6 74.8 48.9 72.3 45.1"]],"latissimus":["r",["31.0 38.7 28.0 48.9 28.5 55.3 34.0 75.3 47.2 71.0 47.2 66.3 36.5 54.0 33.6 41.2","68.9 38.7 71.9 49.3 71.4 56.1 65.9 75.3 52.7 71.0 52.7 66.3 63.4 54.4 66.3 41.7"]],"trizeps":["r",["26.8 49.7 17.8 55.7 14.4 72.3 16.5 81.7 21.7 63.8 26.8 55.7","73.6 50.2 82.1 55.7 85.9 73.1 83.4 82.1 77.8 62.9 73.1 55.7","26.8 58.2 26.8 68.5 22.9 75.3 19.1 77.4 22.5 65.5","72.7 58.2 77.0 64.6 80.4 77.4 76.5 75.3 72.7 68.9"]],"rueckenstrecker":["r",["47.6 72.7 34.4 77.0 35.3 83.4 49.3 102.1 46.8 82.9","52.3 72.7 65.5 77.0 64.6 83.4 50.6 102.1 53.1 83.8"]],"gesaessmuskel":["r",["44.6 99.5 30.2 108.5 29.7 118.7 31.4 125.9 47.2 121.2 49.3 114.8","55.3 99.1 51.0 114.4 52.3 120.8 68.0 125.9 69.7 119.1 69.3 108.5"]],"beinbeuger":["r",["28.9 122.1 31.0 129.3 36.5 125.9 35.3 135.3 34.4 150.2 29.3 158.2 28.9 146.8 27.6 141.2 27.2 131.4","71.4 121.7 69.3 128.9 63.8 125.9 65.5 136.5 66.3 150.2 71.0 158.2 71.4 147.6 72.7 142.1 73.6 131.9","38.7 125.5 44.2 145.9 40.4 166.8 36.1 152.7 37.0 135.3","61.7 125.5 63.4 136.1 64.2 153.1 60 166.8 56.1 146.3"]],"wadenmuskel":["r",["29.3 160.4 28.5 167.2 24.6 179.5 23.8 192.7 25.5 197.0 28.5 193.1 29.7 180 31.9 171.0 31.9 166.8","37.4 165.1 35.3 167.6 33.1 171.9 31.0 180.4 30.2 191.9 34.0 200 38.7 190.6 39.1 168.9","62.9 165.1 61.2 168.5 61.7 190.6 66.3 199.5 70.6 191.9 68.9 179.5 66.8 170.2","70.6 160.4 72.3 168.5 75.7 179.1 76.5 192.7 74.4 196.5 72.3 193.6 70.6 179.5 68.0 168.0","28.5 195.7 30.2 195.7 33.6 201.7 30.6 220 28.5 213.6 26.8 198.2","69.7 195.7 71.9 195.7 73.6 198.2 71.9 213.1 70.2 219.5 67.2 202.1"]],"r_":["r",["50.6 0 45.9 0.8 40.8 5.5 40.4 12.7 45.1 20 55.7 20 59.1 13.6 59.5 4.6 55.7 1.2","86.3 75.7 91.0 83.4 93.1 94.0 100 106.3 96.1 104.2 88.0 89.3 84.2 83.8","13.6 75.7 8.9 83.8 6.8 93.6 0 106.3 3.8 104.2 12.3 88.5 15.7 82.9","81.2 79.5 77.4 77.8 79.1 84.6 91.0 103.8 93.1 108.9 94.4 104.6","18.7 79.5 22.1 77.8 20.8 84.2 9.3 102.9 6.8 108.5 5.1 104.6","48.0 122.9 44.6 122.9 41.2 125.5 45.1 144.2 48.5 135.7 48.9 129.3","51.9 122.5 55.7 123.4 59.1 125.9 54.8 144.2 51.9 136.1 51.0 129.3","34.4 153.1 31.0 159.1 33.6 166.3 37.4 162.5","66.3 153.6 62.9 162.9 66.8 166.3 69.3 159.1"]]};
  /* Fachnamen für die Auflösung (im Eintrag kann "lat" das überschreiben) */
  var LAT={deltamuskel:'Musculus deltoideus',hinterer_deltamuskel:'Musculus deltoideus (hinterer Teil)',brustmuskel:'Musculus pectoralis major',bauchmuskel:'Musculus rectus abdominis',schraege_bauchmuskeln:'Musculus obliquus externus abdominis',bizeps:'Musculus biceps brachii',quadrizeps:'Musculus quadriceps femoris',adduktoren:'Musculi adductores',schienbeinmuskel:'Musculus tibialis anterior',trapezmuskel:'Musculus trapezius',latissimus:'Musculus latissimus dorsi',trizeps:'Musculus triceps brachii',rueckenstrecker:'Musculus erector spinae',gesaessmuskel:'Musculus gluteus maximus',beinbeuger:'Ischiokrurale Muskulatur (Musculus biceps femoris, semitendinosus, semimembranosus)',wadenmuskel:'Musculus triceps surae (Gastrocnemius und Soleus)'};
  window.BV_MUSKELN=Object.keys(M).filter(function(k){return k.indexOf('_')!==1});
  window.BV_MUSKEL_LAT=LAT;
  function body(id){var side=M[id]?M[id][0]:'v',h='';Object.keys(M).forEach(function(k){if(M[k][0]!==side)return;var c=k===id?'mu hi':(k.charAt(1)==='_'?'mu nb':'mu');M[k][1].forEach(function(p){h+='<polygon class="'+c+'" points="'+p+'"/>'})});
    return '<svg viewBox="-2 -2 104 204" aria-hidden="true">'+h+'</svg><small>'+(side==='v'?'Vorderseite':'Rückseite')+'</small>'}

  /* s: section, items: Aufgaben des Tages, k/h2/t: Kicker, Titel, Text */
  window.bvMitmachen=function(s,items,k,h2,t){
    if(!items||!items.length)return;
    var TH=10,L='ABC',tos=[],iv=0,anim=null;
    s.classList.add('mm');s.setAttribute('data-nofx','1');s.setAttribute('data-bodenfrei','1');s.dataset.sec=24;
    var o=document.createElement('div');o.className='mmo';var z=document.createElement('div');z.className='mmz';
    var tm=document.createElement('div');tm.className='mmt off';tm.innerHTML='<i><u></u></i><em></em>';
    var bd=document.createElement('div');bd.className='mmb';var fn=document.createElement('div');fn.className='mmf';
    s.insertBefore(o,t);s.insertBefore(fn,t);s.insertBefore(z,t);s.insertBefore(tm,t);s.appendChild(bd);
    var bar=tm.querySelector('u'),num=tm.querySelector('em');
    function clr(){tos.forEach(clearTimeout);tos=[];clearInterval(iv);if(anim){try{anim.cancel()}catch(e){}anim=null}}
    function next(){var key='bvmm',n=0;try{n=+(localStorage.getItem(key)||0);localStorage.setItem(key,n+1)}catch(e){n=Math.floor(Date.now()/6e5)}return items[n%items.length]}
    function opts(a){return a.map(function(x,j){return '<span><b>'+L[j]+'</b>'+x+'</span>'}).join('')}
    var VS=/[?&]vorschau=1/.test(location.search);
    function show(a,still){
      fn.innerHTML='';fn.style.display='none';z.textContent='';z.style.display='none';bd.innerHTML='';bd.style.display='none';o.className='mmo';t.textContent='';
      if(a.typ==='mythos'){k.textContent='Mitmachen · Mythos oder Fakt?';h2.textContent='„'+a.f+'“';o.className='mmo row';o.innerHTML='<span>Mythos</span><span>Fakt</span>';t.textContent='Was meinen Sie?'}
      else if(a.typ==='schaetzen'){k.textContent='Mitmachen · Schätzfrage';h2.textContent=a.f;o.innerHTML='';z.style.display='';z.textContent='?';t.textContent='Schätzen Sie mit!'}
      else{k.textContent='Mitmachen · Welcher Muskel ist das?';h2.textContent=a.f||'Welcher Muskel ist rot markiert?';o.innerHTML=opts(a.o||[]);bd.style.display='';bd.innerHTML=body(a.m)}
      if(still){tm.className='mmt off';return}
      tm.className='mmt';num.textContent=TH;
      if(bar.animate)anim=bar.animate([{transform:'scaleX(1)'},{transform:'scaleX(0)'}],{duration:TH*1000,easing:'linear',fill:'forwards'});
      var left=TH;iv=setInterval(function(){left--;num.textContent=Math.max(left,0);if(left<=0)clearInterval(iv)},1000);
      tos.push(setTimeout(function(){reveal(a)},TH*1000));
    }
    function reveal(a){clearInterval(iv);num.textContent='0';
      if(a.typ==='mythos'){var r=a.fakt?1:0;[].forEach.call(o.children,function(c,j){c.className=j===r?'ok':'no'})}
      else if(a.typ==='schaetzen'){z.textContent=a.a}
      else{[].forEach.call(o.children,function(c,j){c.className=j===a.r?'ok':'no'});var la=a.lat||LAT[a.m];if(la){fn.style.display='';fn.innerHTML='Fachname: <i></i>';fn.firstElementChild.textContent=la}}
      t.textContent=a.e||''}
    /* Vorschau-Seite (?vorschau=1): ohne Zeit, Klick = Lösung, nächster Klick = nächste Aufgabe, alle Aufgaben des Tages */
    if(VS){var p=0,steps=[];items.forEach(function(a,i){var nr=function(){k.textContent+=' · '+(i+1)+' von '+items.length};steps.push(function(){show(a,1);nr();t.textContent='Klicken Sie für die Lösung.'});steps.push(function(){show(a,1);nr();reveal(a)})});
      s._step=function(d){var n=p+d;if(n<0||n>=steps.length)return false;p=n;clr();steps[p]();return true};
      new MutationObserver(function(){if(s.classList.contains('active')&&!s._ma){s._ma=1;p=0;clr();steps[0]()}else if(!s.classList.contains('active'))s._ma=0}).observe(s,{attributes:true,attributeFilter:['class']});
      steps[0]();return}
    var cur=items[0];
    new MutationObserver(function(){if(s.classList.contains('active')){if(!s._ma){s._ma=1;clr();cur=next();show(cur)}}else if(s._ma){s._ma=0;clr()}}).observe(s,{attributes:true,attributeFilter:['class']});
    show(cur);clr();
  };
})();
