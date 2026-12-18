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
  +'.mm .mmb{position:absolute;right:150px;top:170px;width:420px;height:840px}'
  +'.mm .mmb svg{width:100%;height:100%;display:block}'
  +'.mm .mmb .sil{fill:rgba(255,255,255,.13);stroke:rgba(255,255,255,.4);stroke-width:2}'
  +'.mm .mmb .mu{fill:rgba(255,255,255,.07);stroke:rgba(255,255,255,.22);stroke-width:1.5}'
  +'.mm .mmb .mu.hi{fill:#ff5a5a;stroke:#fff;stroke-width:3}'
  +'.mm .mmb small{position:absolute;left:0;right:0;bottom:-6px;text-align:center;font-size:26px;letter-spacing:.12em;text-transform:uppercase;opacity:.7}';
  var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);

  /* Schematischer Körper (viewBox 300x600), Vorder- und Rückansicht. Muskeln je Seite gespiegelt. */
  var SIL='<g class="sil"><circle cx="150" cy="52" r="32"/><rect x="136" y="80" width="28" height="26" rx="8"/>'
    +'<path d="M88 108Q150 92 212 108L222 150L204 300L210 336L90 336L96 300L78 150Z"/>'
    +'<path d="M84 112L62 118L48 250L40 360L58 364L72 252L92 160Z"/><path d="M216 112L238 118L252 250L260 360L242 364L228 252L208 160Z"/>'
    +'<path d="M92 334L148 334L146 470L140 580L112 580L108 470Z"/><path d="M208 334L152 334L154 470L160 580L188 580L192 470Z"/></g>';
  function two(f){return f(0)+f(1)}
  function mx(x,i){return i?300-x:x}
  var M={
    deltamuskel:['v',function(i){return '<ellipse cx="'+mx(86,i)+'" cy="128" rx="20" ry="24"/>'}],
    brustmuskel:['v',function(i){return '<path d="M'+mx(150,i)+' 122Q'+mx(118,i)+' 116 '+mx(100,i)+' 130Q'+mx(104,i)+' 172 '+mx(150,i)+' 170Z"/>'}],
    bauchmuskel:['v',function(i){return i?'':'<rect x="130" y="182" width="40" height="112" rx="10"/>'}],
    bizeps:['v',function(i){return '<ellipse cx="'+mx(72,i)+'" cy="186" rx="12" ry="38"/>'}],
    quadrizeps:['v',function(i){return '<ellipse cx="'+mx(124,i)+'" cy="400" rx="20" ry="58"/>'}],
    schienbeinmuskel:['v',function(i){return '<ellipse cx="'+mx(120,i)+'" cy="520" rx="8" ry="42"/>'}],
    trapezmuskel:['r',function(i){return i?'':'<path d="M150 88L196 116L150 210L104 116Z"/>'}],
    latissimus:['r',function(i){return '<path d="M'+mx(102,i)+' 160L'+mx(146,i)+' 214L'+mx(142,i)+' 290L'+mx(108,i)+' 270Z"/>'}],
    trizeps:['r',function(i){return '<ellipse cx="'+mx(70,i)+'" cy="186" rx="12" ry="38"/>'}],
    gesaessmuskel:['r',function(i){return '<ellipse cx="'+mx(124,i)+'" cy="330" rx="26" ry="26"/>'}],
    beinbeuger:['r',function(i){return '<ellipse cx="'+mx(124,i)+'" cy="410" rx="18" ry="52"/>'}],
    wadenmuskel:['r',function(i){return '<ellipse cx="'+mx(124,i)+'" cy="508" rx="15" ry="40"/>'}]
  };
  window.BV_MUSKELN=Object.keys(M);
  function body(id){var side=M[id]?M[id][0]:'v',h='';Object.keys(M).forEach(function(k){if(M[k][0]!==side)return;h+='<g class="mu'+(k===id?' hi':'')+'">'+two(M[k][1])+'</g>'});
    return '<svg viewBox="0 0 300 600" aria-hidden="true">'+SIL+h+'</svg><small>'+(side==='v'?'Vorderseite':'Rückseite')+'</small>'}

  /* s: section, items: Aufgaben des Tages, k/h2/t: Kicker, Titel, Text */
  window.bvMitmachen=function(s,items,k,h2,t){
    if(!items||!items.length)return;
    var TH=10,L='ABC',tos=[],iv=0,anim=null;
    s.classList.add('mm');s.setAttribute('data-nofx','1');s.setAttribute('data-bodenfrei','1');s.dataset.sec=24;
    var o=document.createElement('div');o.className='mmo';var z=document.createElement('div');z.className='mmz';
    var tm=document.createElement('div');tm.className='mmt off';tm.innerHTML='<i><u></u></i><em></em>';
    var bd=document.createElement('div');bd.className='mmb';
    s.insertBefore(o,t);s.insertBefore(z,t);s.insertBefore(tm,t);s.appendChild(bd);
    var bar=tm.querySelector('u'),num=tm.querySelector('em');
    function clr(){tos.forEach(clearTimeout);tos=[];clearInterval(iv);if(anim){try{anim.cancel()}catch(e){}anim=null}}
    function next(){var key='bvmm',n=0;try{n=+(localStorage.getItem(key)||0);localStorage.setItem(key,n+1)}catch(e){n=Math.floor(Date.now()/6e5)}return items[n%items.length]}
    function opts(a){return a.map(function(x,j){return '<span><b>'+L[j]+'</b>'+x+'</span>'}).join('')}
    function show(a){
      z.textContent='';z.style.display='none';bd.innerHTML='';bd.style.display='none';o.className='mmo';t.textContent='';
      if(a.typ==='mythos'){k.textContent='Mitmachen · Mythos oder Fakt?';h2.textContent='„'+a.f+'“';o.className='mmo row';o.innerHTML='<span>Mythos</span><span>Fakt</span>';t.textContent='Was meinen Sie?'}
      else if(a.typ==='schaetzen'){k.textContent='Mitmachen · Schätzfrage';h2.textContent=a.f;o.innerHTML='';z.style.display='';z.textContent='?';t.textContent='Schätzen Sie mit!'}
      else{k.textContent='Mitmachen · Welcher Muskel ist das?';h2.textContent=a.f||'Welcher Muskel ist rot markiert?';o.innerHTML=opts(a.o||[]);bd.style.display='';bd.innerHTML=body(a.m)}
      tm.className='mmt';num.textContent=TH;
      if(bar.animate)anim=bar.animate([{transform:'scaleX(1)'},{transform:'scaleX(0)'}],{duration:TH*1000,easing:'linear',fill:'forwards'});
      var left=TH;iv=setInterval(function(){left--;num.textContent=Math.max(left,0);if(left<=0)clearInterval(iv)},1000);
      tos.push(setTimeout(function(){reveal(a)},TH*1000));
    }
    function reveal(a){clearInterval(iv);num.textContent='0';
      if(a.typ==='mythos'){var r=a.fakt?1:0;[].forEach.call(o.children,function(c,j){c.className=j===r?'ok':'no'})}
      else if(a.typ==='schaetzen'){z.textContent=a.a}
      else{[].forEach.call(o.children,function(c,j){c.className=j===a.r?'ok':'no'})}
      t.textContent=a.e||''}
    var cur=items[0];
    new MutationObserver(function(){if(s.classList.contains('active')){if(!s._ma){s._ma=1;clr();cur=next();show(cur)}}else if(s._ma){s._ma=0;clr()}}).observe(s,{attributes:true,attributeFilter:['class']});
    show(cur);clr();
  };
})();
