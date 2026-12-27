(function(){
  // přihláška na turnaj: tlačítko „+ Přidat hráče“ ukáže 4. a 5. hráče
  document.querySelectorAll('[data-pridat-hrace]').forEach(btn=>{
    const form=btn.closest('form'),pocet=form.querySelector('[data-hraci-pocet]');
    const obnov=()=>{const vid=form.querySelectorAll('.hrac:not([hidden])').length,zbyva=form.querySelectorAll('.hrac[hidden]').length;
      pocet.textContent=vid+' z 5 hráčů';btn.hidden=!zbyva};
    btn.addEventListener('click',()=>{const dalsi=form.querySelector('.hrac[hidden]');if(!dalsi)return;dalsi.hidden=false;dalsi.querySelector('input').focus();obnov()});
    form.addEventListener('reset',()=>setTimeout(()=>{form.querySelectorAll('.hrac[data-navic]').forEach(h=>h.hidden=true);obnov()}));
    obnov();
  });
  // sezónní bloky (např. vánoční přání) se po datu v data-do samy skryjí
  document.querySelectorAll('[data-do]').forEach(el=>{
    if(new Date()>new Date(el.dataset.do+'T23:59:59')) el.remove();
  });
  // ---------- hlavička ----------
  const header=document.querySelector('header');
  const onScrollHeader=()=>header.classList.toggle('scrolled',scrollY>30);

  // mobilní menu
  const menu=document.getElementById('menu'),burger=document.querySelector('.burger');
  burger.addEventListener('click',()=>{const o=menu.classList.toggle('open');burger.setAttribute('aria-expanded',o)});
  menu.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>menu.classList.remove('open')));

  // aktivní stránka v menu
  const page=document.body.dataset.page;
  menu.querySelectorAll('a[data-page]').forEach(a=>{if(a.dataset.page===page)a.classList.add('active')});

  // ---------- objevování při scrollu ----------
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -40px 0px'});
  document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
  // pojistka: co je vidět hned na první obrazovce (nebo když prohlížeč observer nespustí), se ukáže vždy
  const showVisible=()=>document.querySelectorAll('.reveal:not(.in)').forEach(el=>{const r=el.getBoundingClientRect();if(r.top<innerHeight&&r.bottom>0){el.classList.add('in');io.unobserve(el)}});
  requestAnimationFrame(showVisible);setTimeout(showVisible,600);addEventListener('load',showVisible);
  addEventListener('scroll',()=>{clearTimeout(showVisible.t);showVisible.t=setTimeout(showVisible,200)},{passive:true});

  // ---------- kostelík v úvodu: nakreslí se linkou, pak se vybarví; kliknutím se rozsvítí okna ----------
  const hc=document.querySelector('.hero-church');
  if(hc){
    hc.querySelectorAll('.hc-line').forEach(p=>p.style.setProperty('--len',Math.ceil(p.getTotalLength()+2)));
    requestAnimationFrame(()=>requestAnimationFrame(()=>hc.classList.add('in')));
    const b=document.getElementById('light');
    if(b)b.addEventListener('click',()=>{const lit=hc.classList.toggle('lit');document.body.classList.toggle('lit',lit);b.setAttribute('aria-pressed',lit);b.textContent=lit?'Zhasnout':'Rozsvítit kostel'});
  }

  // ---------- kutálející se tvary, které se dole složí do kostelíka z loga ----------
  // Díly jsou během stránky skryté. V poslední sekci (data-line="end") se jeden po druhém
  // přikutálí z okrajů (střídavě zleva a zprava) a složí se do kostelíka.
  // ?kostel=hotovo ukáže rovnou složený kostelík (pro kontrolu).
  const layer=document.getElementById('shapes');
  const DONE=/kostel=hotovo|line=full/.test(location.search)||matchMedia('(prefers-reduced-motion: reduce)').matches;
  // b = výřez dílu v souřadnicích loga, d = tvar, side = odkud se přikutálí, o = pořadí skládání
  const PARTS=[
    {b:[92,548,492,1101],d:'M92,1101V817L287,676V630H249V606H287V548H312V606H349V630H312V670L492,817V1101Z M241,879a59,59 0 1,0 118,0a59,59 0 1,0 -118,0Z',side:'L',f:.36,o:0},
    {b:[523,733,623,1101],d:'M523,817L623,733V1101H523Z',side:'R',f:.66,o:1},
    {b:[937,733,1038,1101],d:'M937,733L1038,817V1101H937Z',side:'L',f:.8,o:2},
    {b:[648,45,912,1101],d:'M648,1101V466L767,179V127H730V103H767V45H792V103H829V127H792V179L912,466V1101Z M717,587V524.5a14.5,14.5 0 0 1 29,0V587ZM766,587V524.5a14.5,14.5 0 0 1 29,0V587ZM815,587V524.5a14.5,14.5 0 0 1 29,0V587ZM741,679V617.5a14.5,14.5 0 0 1 29,0V679ZM790,679V617.5a14.5,14.5 0 0 1 29,0V679ZM746,729a34,34 0 1,0 68,0a34,34 0 1,0 -68,0Z',side:'R',f:.3,o:3},
    {b:[344,670,623,798],d:'M344,670H623V701L504,798Z',side:'L',f:.6,o:4},
  ];
  let G=null; // geometrie přepočítaná při změně velikosti
  if(layer){
    PARTS.forEach(p=>{
      const [x1,y1,x2,y2]=p.b;
      p.el=document.createElement('div');p.el.className='shape';
      p.el.innerHTML=`<svg viewBox="${x1} ${y1} ${x2-x1} ${y2-y1}"><path fill-rule="evenodd" d="${p.d}"/></svg>`;
      layer.appendChild(p.el);
    });
  }
  // ---------- modrý farář z geometrických tvarů, který po složení vběhne do kostela ----------
  const REDUCED=matchMedia('(prefers-reduced-motion: reduce)').matches;
  let priest=null,door=null,priestPlayed=false,anims=[];
  if(layer){
    door=document.createElement('div');door.className='church-door';layer.appendChild(door);
    priest=document.createElement('div');priest.className='farar zprava';
    priest.innerHTML=`<svg viewBox="0 0 40 60" aria-hidden="true"><g class="pr-bob">
      <rect class="pr-leg pr-l" x="13.5" y="44" width="5.5" height="15" rx="2.5"/>
      <rect class="pr-leg pr-r" x="21" y="44" width="5.5" height="15" rx="2.5"/>
      <rect class="pr-arm pr-arm-b" x="11" y="21" width="5" height="17" rx="2.5"/>
      <polygon class="pr-body" points="13,19 27,19 32,48 8,48"/>
      <rect class="pr-collar" x="17" y="19" width="6" height="4" rx="1"/>
      <rect class="pr-arm" x="24" y="21" width="5" height="17" rx="2.5"/>
      <circle class="pr-head" cx="20" cy="10.5" r="8"/>
      <rect class="pr-cross" x="19" y="27" width="2" height="9"/><rect class="pr-cross" x="16.5" y="29.5" width="7" height="2"/>
    </g></svg>`;
    layer.appendChild(priest);
  }
  function resetPriest(){
    anims.forEach(a=>a.cancel());anims=[];priestPlayed=false;
    if(!priest||!G)return;
    priest.classList.remove('running');priest.style.opacity=0;door.style.opacity=0;
    priest.style.width=G.pw+'px';priest.style.height=G.ph+'px';
    door.style.width=G.door.w+'px';door.style.height=G.door.h+'px';
    door.style.transform=`translate(${G.door.x-G.door.w/2}px,${G.door.y-G.door.h}px)`;
  }
  function playPriest(){
    if(!priest||!G||REDUCED)return;
    priestPlayed=true;
    // pomalejší běh: ~2,5–4 s k dveřím, pak ještě chvíli vchází dovnitř
    const y=G.door.y-G.ph, x0=G.px0-G.pw/2, x1=G.door.x-G.pw/2, run=Math.max(2600,Math.abs(x1-x0)*11), enter=1100, total=run+enter;
    const T=(x,k)=>`translate(${x}px,${y}px) scale(${k})`;
    priest.style.opacity=1;priest.classList.add('running');
    anims.push(door.animate([{opacity:0},{opacity:1,offset:.2},{opacity:1,offset:.85},{opacity:0}],{duration:total+1600,delay:300,fill:'forwards'}));
    const a=priest.animate([
      {transform:T(x0,1),opacity:0},
      {transform:T(x0+(x1-x0)*.05,1),opacity:1,offset:.06},
      {transform:T(x1,1),opacity:1,offset:run/total},
      {transform:T(x1,.92),opacity:.9,offset:(run+enter*.4)/total},
      {transform:T(x1,.72),opacity:0}
    ],{duration:total,delay:600,easing:'ease-in-out',fill:'forwards'});
    a.onfinish=()=>priest.classList.remove('running');
    anims.push(a);
  }
  const ease=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
  const clamp=v=>Math.max(0,Math.min(1,v));
  function buildShapes(){
    if(!layer)return;
    const spot=document.querySelector('.church-spot');
    if(!spot){layer.style.display='none';G=null;return}
    layer.style.height='0px';
    const W=document.documentElement.clientWidth, H=document.documentElement.scrollHeight;
    layer.style.height=H+'px';
    const mobile=W<860;
    let top=0,n=spot;while(n){top+=n.offsetTop;n=n.offsetParent}
    const sh=spot.offsetHeight, sc=Math.min((sh-40)/1056,(W-40)/946);   // kostelík se vždy vejde do vyhrazeného místa
    const cx=W/2, base=top+sh-20;
    const gutter=mobile?14:Math.max(70,(W-1180)/2*0.6);
    const rs=mobile?.5:.62;                                // díly jsou při kutálení menší
    PARTS.forEach(p=>{
      const [x1,y1,x2,y2]=p.b, w=(x2-x1)*sc, h=(y2-y1)*sc;
      p.w=w;p.h=h;p.el.style.width=w+'px';p.el.style.height=h+'px';
      p.tx=cx+((x1+x2)/2-565)*sc; p.ty=base+((y1+y2)/2-1101)*sc;
      p.r=Math.max(w,h)*rs/2;                              // „poloměr“ pro výpočet otáčení
      p.ex=p.side==='L'?gutter:W-gutter;
    });
    const maxS=H-innerHeight;
    // složeno, když je spodek kostelíka v ~80 % výšky okna (nebo na konci stránky, pokud tam nejde dojet)
    const S1=Math.max(0,Math.min(maxS-6,base-innerHeight*0.8)), S0=Math.max(0,S1-innerHeight*0.7);
    G={W,H,mobile,rs,S0,S1,startY:document.querySelector('[data-line]').offsetHeight*0.35};
    // dveře ve věži kostelíka (pod kulatým okénkem) a farář, který k nim přiběhne
    G.door={x:cx+(780-565)*sc,y:base,w:74*sc,h:128*sc};          // dveře ve věži
    G.ph=Math.max(36,G.door.h*1.3);G.pw=G.ph*40/60;
    G.px0=Math.min(W-G.pw,cx+(1038-565)*sc+(mobile?110:260));  // farář přibíhá zprava
    resetPriest();
    drawShapes();
  }
  function drawShapes(){
    if(!G)return;
    // díly jsou skryté; až v poslední sekci se přikutálí z okrajů a složí do kostelíka
    const s=scrollY, span=G.S1-G.S0, step=span*0.1, dur=Math.max(1,span-step*4);
    let all=true;
    PARTS.forEach(p=>{
      let t=DONE?1:(span>0?clamp((s-G.S0-p.o*step)/dur):(s>=G.S1?1:0));
      const e=ease(t), dir=p.side==='L'?1:-1;
      const sx=p.ex, dist=Math.abs(p.tx-sx);
      const x=sx+(p.tx-sx)*e;
      const y=p.ty-Math.sin(Math.PI*e)*(G.mobile?30:60);          // malý oblouk při doskoku
      const rot=-dir*(1-e)*(dist/p.r)*57.2958;                    // kutálení, na místě skončí rovně
      const k=G.rs+(1-G.rs)*e;
      if(t<1)all=false;
      p.el.style.transform=`translate(${(x-p.w/2).toFixed(1)}px,${(y-p.h/2).toFixed(1)}px) rotate(${rot.toFixed(1)}deg) scale(${k.toFixed(3)})`;
      p.el.style.opacity=clamp(t*5);
    });
    layer.classList.toggle('done',all);
    if(all&&!priestPlayed)playPriest();
    else if(!all&&priestPlayed&&!DONE)resetPriest();
  }
  let raf=0,rt;
  addEventListener('scroll',()=>{onScrollHeader();if(!raf)raf=requestAnimationFrame(()=>{raf=0;drawShapes()})},{passive:true});
  const relayout=()=>{clearTimeout(rt);rt=setTimeout(buildShapes,150)};
  addEventListener('resize',relayout);
  addEventListener('load',buildShapes);
  if(document.fonts)document.fonts.ready.then(buildShapes);
  document.querySelectorAll('img').forEach(i=>i.addEventListener('load',relayout));
  // obsah může změnit výšku i později (načtení plakátu, rozbalení textu, přihláška) – kostelík se vždy přepočítá
  const obsah=document.querySelector('main');
  if(obsah&&window.ResizeObserver){let vyska=0;
    new ResizeObserver(()=>{const v=obsah.offsetHeight;if(Math.abs(v-vyska)>1){vyska=v;relayout()}}).observe(obsah)}
  buildShapes();onScrollHeader();

  // ---------- Historie: svitky kroniky se po kliknutí rozbalí ----------
  document.querySelectorAll('[data-svitek]').forEach(sv=>{
    const b=sv.querySelector('.svitek-btn');
    const set=o=>{sv.classList.toggle('open',o);b.setAttribute('aria-expanded',o);setTimeout(()=>typeof relayout==='function'&&relayout(),1700)};
    b.addEventListener('click',()=>set(!sv.classList.contains('open')));
    sv.querySelector('.svitek-zavrit').addEventListener('click',()=>{set(false);sv.scrollIntoView({behavior:'smooth',block:'center'})});
  });

  // ---------- Historie: zvětšení historické fotografie, šipkami další fotky téhož kostela ----------
  // ---------- galerie: záložky Historie / Akce (adresa galerie.html#akce otevře rovnou Akce) ----------
  const galT=[...document.querySelectorAll('[data-galerie]')];
  if(galT.length){
    const otevri=k=>galT.forEach(b=>{const on=b.dataset.galerie===k;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;document.getElementById('panel-'+b.dataset.galerie).hidden=!on});
    const zAdresy=()=>{const k=location.hash.slice(1);if(galT.some(b=>b.dataset.galerie===k))otevri(k)};
    galT.forEach((b,n)=>{
      b.addEventListener('click',()=>{otevri(b.dataset.galerie);history.replaceState(null,'','#'+b.dataset.galerie)});
      b.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){const d=galT[(n+1)%galT.length];d.focus();d.click()}});
    });
    addEventListener('hashchange',zAdresy);zAdresy();
  }
  const okno=document.querySelector('.hf-okno');
  if(okno&&okno.showModal){
    let rada=[],i=0;
    const ukaz=n=>{i=(n+rada.length)%rada.length;const a=rada[i],im=okno.querySelector('img');
      im.src=a.href;im.alt=a.querySelector('img').alt;okno.querySelector('figcaption').textContent=a.dataset.popis;
      okno.querySelectorAll('.hf-sipka').forEach(b=>b.hidden=rada.length<2)};
    document.addEventListener('click',e=>{const a=e.target.closest('[data-foto]');
      if(!a||e.metaKey||e.ctrlKey||e.shiftKey)return;
      e.preventDefault();rada=[...a.closest('.hf-fotky').querySelectorAll('[data-foto]')];ukaz(rada.indexOf(a));okno.showModal()});
    okno.querySelector('.hf-sipka.l').addEventListener('click',()=>ukaz(i-1));
    okno.querySelector('.hf-sipka.r').addEventListener('click',()=>ukaz(i+1));
    okno.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')ukaz(i-1);if(e.key==='ArrowRight')ukaz(i+1)});
    okno.addEventListener('click',e=>{if(!e.target.closest('img,.hf-sipka'))okno.close()});
  }

  // ---------- data z administrace: nejdřív uložená verze (/api/data/…), jinak výchozí soubor v content/ ----------
  const loadData=k=>fetch('/api/data/'+k,{cache:'no-cache'}).then(r=>r.ok?r.json():Promise.reject()).catch(()=>fetch('/content/'+k+'.json',{cache:'no-cache'}).then(r=>r.ok?r.json():Promise.reject(r.status)));

  // ---------- galerie: seznam akcí, fotky se ukážou až po kliknutí na akci (mění administrace) ----------
  const gaL=document.querySelector('[data-galerie-akce]');
  if(gaL){
    const es=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
    const pocet=n=>n+(n===1?' fotografie':n<5?' fotografie':' fotografií');
    loadData('galerie').then(d=>{
      const g=(d.galerie||[]).filter(a=>a&&a.nazev&&a.fotky&&a.fotky.length).sort((x,y)=>String(y.datum).localeCompare(String(x.datum)));
      if(!g.length){gaL.innerHTML='<p class="empty">Fotografie z akcí připravujeme.</p>';return}
      gaL.innerHTML=g.map((a,n)=>`<article class="ga"><h2><button type="button" class="ga-btn" aria-expanded="false" aria-controls="ga-${n}" data-ga="${n}">
        <img src="${es(a.fotky[0].mala||a.fotky[0].url)}" alt="">
        <span class="ga-txt"><span class="ga-nazev">${es(a.nazev)}</span><span class="ga-meta">${[a.datum&&new Date(a.datum+'T00:00').toLocaleDateString('cs-CZ',{day:'numeric',month:'long',year:'numeric'}),es(a.misto)].filter(Boolean).join(' · ')}</span><span class="ga-meta">${pocet(a.fotky.length)}</span></span>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button></h2><div class="ga-obsah" id="ga-${n}" hidden></div></article>`).join('');
      gaL.addEventListener('click',e=>{
        const b=e.target.closest('.ga-btn');if(!b)return;
        const a=g[+b.dataset.ga],o=document.getElementById('ga-'+b.dataset.ga),on=o.hidden;
        if(on&&!o.innerHTML)o.innerHTML=(a.popis?`<p class="ga-popis">${es(a.popis)}</p>`:'')+'<div class="hf-fotky">'+a.fotky.map(f=>{const w=f.w||4,h=f.h||3;
          return `<figure style="--r:${(w/h).toFixed(3)}"><a href="${es(f.url)}" data-foto data-popis="${es(f.popis)}"><img src="${es(f.mala||f.url)}" width="${w}" height="${h}" loading="lazy" alt="${es((f.popis||'Fotografie z akce')+' – '+a.nazev)}"></a>${f.popis?`<figcaption>${es(f.popis)}</figcaption>`:''}</figure>`}).join('')+'</div>';
        o.hidden=!on;b.setAttribute('aria-expanded',on);
      });
    }).catch(()=>{gaL.innerHTML='<p class="empty">Galerii se nepodařilo načíst. Zkuste stránku obnovit.</p>'});
  }

  // ---------- akce (content/akce.json) – proběhlé se skryjí samy ----------
  const esc=t=>String(t??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  // místo + adresa (adresa je odkaz do Google map; když je adresa jen název obce, neopakuje se)
  const mapaUrl=a=>'https://www.google.com/maps/search/?api=1&query='+encodeURIComponent([a.misto,a.adresa].filter(Boolean).join(', '));
  const adresaNavic=a=>a.adresa&&String(a.adresa).trim().toLocaleLowerCase('cs')!==String(a.misto||'').split(',')[0].trim().toLocaleLowerCase('cs')?a.adresa:'';
  const kde=a=>(a.misto||a.adresa)?`<p class="where">${esc(a.misto||'')}${adresaNavic(a)?`${a.misto?' · ':''}<a class="adr" href="${esc(mapaUrl(a))}" target="_blank" rel="noopener">${esc(a.adresa)}</a>`:` <a class="adr" href="${esc(mapaUrl(a))}" target="_blank" rel="noopener" aria-label="Ukázat na mapě">mapa ↗</a>`}</p>`:'';
  const lists=document.querySelectorAll('[data-akce]');
  if(lists.length){
    loadData('akce').then(data=>{
      const today=new Date();today.setHours(0,0,0,0);
      const items=(data.akce||[]).filter(a=>a.nazev&&a.datum&&new Date(a.datum+'T00:00')>=today).sort((a,b)=>a.datum.localeCompare(b.datum));
      const card=a=>{
        const d=new Date(a.datum+'T00:00');
        const mon=d.toLocaleDateString('cs-CZ',{month:'short'}).replace('.','');
        const wd=d.toLocaleDateString('cs-CZ',{weekday:'long',day:'numeric',month:'long',year:'numeric'});
        const popis=(a.popis||'').split(/\n\s*\n/).map(p=>`<p>${esc(p).replace(/\n/g,'<br>')}</p>`).join('');
        const img=a.plakat?String(a.plakat).replace(/^(?!\/|https?:)/,'/'):'';
        return `<article class="akce reveal in${img?' has-plakat':''}">
          ${img?`<a class="akce-plakat" href="${esc(img)}" target="_blank" rel="noopener" aria-label="Plakát: ${esc(a.nazev)} (otevřít ve velkém)"><img src="${esc(img)}" alt="Plakát – ${esc(a.nazev)}" loading="lazy"></a>`:''}
          <div class="akce-date"><strong>${d.getDate()}</strong><span>${esc(mon)}</span></div>
          <p class="when">${esc(wd)}${a.cas?' · '+esc(a.cas):''}</p>
          <h3>${esc(a.nazev)}</h3>
          ${kde(a)}
          ${a.perex?`<div class="desc"><p>${esc(a.perex)}</p></div>`:''}
          ${popis?`<details><summary>Více informací</summary><div class="desc">${popis}</div></details>`:''}
        </article>`};
      lists.forEach(list=>{
        const n=+list.dataset.akce||0;
        if(n){ // úvod: jen nejbližší akce, krátká karta s termínem
          const its=items.slice(0,n);
          list.innerHTML=its.length?its.map(a=>{const d=new Date(a.datum+'T00:00');
            const mon=d.toLocaleDateString('cs-CZ',{month:'short'}).replace('.','');
            const den=d.toLocaleDateString('cs-CZ',{weekday:'long'});
            const meta=[den.charAt(0).toUpperCase()+den.slice(1),a.cas].filter(Boolean).map(esc).join(' · ');
            return `<a class="ha-item" href="aktuality.html"><div class="ha-date"><strong>${d.getDate()}</strong><span>${esc(mon)}</span></div>
              <div class="ha-txt"><h3>${esc(a.nazev)}</h3><p>${meta}</p></div></a>`}).join('')
            :'<p class="empty">Momentálně nemáme vypsané žádné akce.</p>';
          return;
        }
        list.innerHTML=items.length?items.map(card).join(''):'<p class="empty">Momentálně nemáme vypsané žádné akce. Sledujte nás na Facebooku a Instagramu.</p>';
        list.querySelectorAll('details').forEach(x=>x.addEventListener('toggle',relayout));
      });
      // online přihláška k akci (např. turnaj): formulář ze stránky se přesune do karty akce a rozbalí se tlačítkem
      document.querySelectorAll('[data-prihlaska-akce]').forEach(blk=>{
        const art=[...document.querySelectorAll('[data-akce] .akce')].find(x=>x.querySelector('h3')?.textContent.trim()===blk.dataset.prihlaskaAkce);
        if(!art){blk.hidden=false;return}
        const btn=document.createElement('button');
        btn.type='button';btn.className='btn sun akce-prihl-btn';btn.setAttribute('aria-expanded','false');
        btn.innerHTML=esc(blk.dataset.tlacitko||'Přihlásit se')+' <span aria-hidden="true">→</span>';
        blk.querySelectorAll('.reveal').forEach(x=>x.classList.add('in'));
        blk.style.marginTop='';
        art.append(btn,blk);
        const otevri=(scroll)=>{blk.hidden=false;btn.setAttribute('aria-expanded','true');relayout();if(scroll)setTimeout(()=>blk.scrollIntoView({behavior:'smooth',block:'start'}),60)};
        btn.addEventListener('click',()=>{if(blk.hidden)otevri(true);else{blk.hidden=true;btn.setAttribute('aria-expanded','false');relayout()}});
        const zHash=()=>{if(location.hash==='#'+blk.id)otevri(true)};
        zHash();window.addEventListener('hashchange',zHash);
      });
      relayout();
    }).catch(()=>{lists.forEach(l=>l.innerHTML='<p class="empty">Akce se nepodařilo načíst. Zkuste stránku obnovit.</p>')});
  }

  // ---------- pořad měsíce: přehled bohoslužeb po dnech (content/porad.json, mění administrace) ----------
  const pList=document.querySelector('[data-porad-list]');
  if(pList){
    const pFilter=document.querySelector('[data-porad-filter]'), pNote=document.querySelector('[data-porad-note]');
    const place=m=>String(m||'').split(',')[0].trim();
    let dny=[], vyber='';
    const draw=()=>{
      const today=new Date();today.setHours(0,0,0,0);
      let lastMonth='', html='';
      dny.forEach(d=>{
        const dt=new Date(d.datum+'T00:00');
        const bs=(d.bohosluzby||[]).filter(b=>b&&(b.cas||b.misto)).filter(b=>!vyber||place(b.misto)===vyber).sort((x,y)=>String(x.cas).localeCompare(String(y.cas)));
        if(!bs.length)return;
        const mon=dt.toLocaleDateString('cs-CZ',{month:'long',year:'numeric'});
        if(mon!==lastMonth){html+=`<h3 class="porad-month">${esc(mon)}</h3>`;lastMonth=mon}
        const wd=dt.toLocaleDateString('cs-CZ',{weekday:'long'});
        const isToday=+dt===+today, sun=dt.getDay()===0||!!d.svatek;
        html+=`<article class="pday${sun?' feast':''}${isToday?' today':''}">
          <div class="pday-date"><strong>${dt.getDate()}</strong><span>${esc(dt.toLocaleDateString('cs-CZ',{month:'short'}).replace('.',''))}</span></div>
          <div class="pday-body">
            <p class="pday-head"><b>${esc(wd)}</b>${isToday?'<span class="badge">dnes</span>':''}${d.svatek?`<span class="svatek">${esc(d.svatek)}</span>`:''}</p>
            <ul class="pmass">${bs.map(b=>`<li><time>${esc(b.cas)}</time><span class="pm-place">${esc(b.misto)}${adresaNavic(b)?`<a class="adr" href="${esc(mapaUrl(b))}" target="_blank" rel="noopener">${esc(b.adresa)}</a>`:''}</span><span class="pm-type">${esc(b.udalost||'mše svatá')}</span></li>`).join('')}</ul>
          </div></article>`;
      });
      pList.innerHTML=html||`<p class="empty">${vyber?'V tomto místě teď není v pořadu žádná bohoslužba.':'Nový pořad bohoslužeb připravujeme. Sledujte nás prosím brzy znovu.'}</p>`;
      relayout();
    };
    loadData('porad').then(d=>{
      const today=new Date();today.setHours(0,0,0,0);
      dny=(d.dny||[]).filter(x=>x&&x.datum&&new Date(x.datum+'T00:00')>=today).sort((x,y)=>x.datum.localeCompare(y.datum));
      if(d.nazev)document.querySelector('[data-porad-nazev]').textContent=d.nazev;
      if(d.poznamka&&pNote){pNote.textContent=d.poznamka;pNote.hidden=false}
      const mista=[...new Set(dny.flatMap(x=>(x.bohosluzby||[]).map(b=>place(b.misto))).filter(Boolean))].sort((a,b)=>a.localeCompare(b,'cs'));
      if(pFilter&&mista.length>1){
        pFilter.innerHTML=['',...mista].map(m=>`<button type="button" class="chip" data-m="${esc(m)}" aria-pressed="${m===''}">${m?esc(m):'Všechna místa'}</button>`).join('');
        pFilter.addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;vyber=b.dataset.m;pFilter.querySelectorAll('.chip').forEach(c=>c.setAttribute('aria-pressed',c===b));draw()});
      }
      draw();
    }).catch(()=>{pList.innerHTML='<p class="empty">Pořad bohoslužeb se nepodařilo načíst. Zkuste stránku obnovit.</p>'});
  }

  // ---------- poutě: stejný princip jako pořad (content/poute.json, mění administrace) – proběhlé se skryjí samy ----------
  const poList=document.querySelector('[data-poute-list]');
  if(poList){
    const poFilter=document.querySelector('[data-poute-filter]'), poNote=document.querySelector('[data-poute-note]');
    const place=m=>String(m||'').split(',')[0].trim();
    let poute=[], vyber='';
    const card=a=>{
      const d=new Date(a.datum+'T00:00');
      const mon=d.toLocaleDateString('cs-CZ',{month:'short'}).replace('.','');
      const wd=d.toLocaleDateString('cs-CZ',{weekday:'long',day:'numeric',month:'long',year:'numeric'});
      const popis=(a.popis||'').split(/\n\s*\n/).filter(p=>p.trim()).map(p=>`<p>${esc(p).replace(/\n/g,'<br>')}</p>`).join('');
      const img=a.plakat?String(a.plakat).replace(/^(?!\/|https?:)/,'/'):'';
      return `<article class="akce reveal in${img?' has-plakat':''}">
        ${img?`<a class="akce-plakat" href="${esc(img)}" target="_blank" rel="noopener" aria-label="Plakát: ${esc(a.nazev)} (otevřít ve velkém)"><img src="${esc(img)}" alt="Plakát – ${esc(a.nazev)}" loading="lazy"></a>`:''}
        <div class="akce-date"><strong>${d.getDate()}</strong><span>${esc(mon)}</span></div>
        <p class="when">${esc(wd)}${a.cas?' · '+esc(a.cas):''}</p>
        <h3>${esc(a.nazev)}</h3>
        ${kde(a)}
        ${popis?`<div class="desc">${popis}</div>`:''}
      </article>`};
    const draw=()=>{
      let last='', html='';
      poute.filter(a=>!vyber||place(a.misto)===vyber).forEach(a=>{
        const m=new Date(a.datum+'T00:00').toLocaleDateString('cs-CZ',{month:'long',year:'numeric'});
        if(m!==last){html+=`<h3 class="porad-month">${esc(m)}</h3>`;last=m}
        html+=card(a);
      });
      poList.innerHTML=html||`<p class="empty">${vyber?'V tomto místě teď není vypsaná žádná pouť.':'Termíny poutí právě připravujeme. Sledujte nás prosím brzy znovu.'}</p>`;
      relayout();
    };
    loadData('poute').then(d=>{
      const today=new Date();today.setHours(0,0,0,0);
      poute=(d.poute||[]).filter(a=>a&&a.nazev&&a.datum&&new Date(a.datum+'T00:00')>=today).sort((x,y)=>(x.datum+(x.cas||'')).localeCompare(y.datum+(y.cas||'')));
      if(d.nazev)document.querySelector('[data-poute-nazev]').textContent=d.nazev;
      if(d.poznamka&&poNote){poNote.textContent=d.poznamka;poNote.hidden=false}
      const mista=[...new Set(poute.map(a=>place(a.misto)).filter(Boolean))].sort((a,b)=>a.localeCompare(b,'cs'));
      if(poFilter&&mista.length>1){
        poFilter.innerHTML=['',...mista].map(m=>`<button type="button" class="chip" data-m="${esc(m)}" aria-pressed="${m===''}">${m?esc(m):'Všechna místa'}</button>`).join('');
        poFilter.addEventListener('click',e=>{const b=e.target.closest('.chip');if(!b)return;vyber=b.dataset.m;poFilter.querySelectorAll('.chip').forEach(c=>c.setAttribute('aria-pressed',c===b));draw()});
      }
      draw();
    }).catch(()=>{poList.innerHTML='<p class="empty">Poutě se nepodařilo načíst. Zkuste stránku obnovit.</p>'});
  }

  // ---------- dar: QR platba (formát SPD, české banky) ----------
  const qrBox=document.getElementById('qr');
  if(qrBox&&window.qrcode){
    const IBAN='CZ7908000000000860622379';
    const btns=[...document.querySelectorAll('.amounts button')],own=document.getElementById('own');
    let amount=500;
    const render=()=>{
      const am=amount>0?`AM:${amount.toFixed(2)}*`:'';
      const spd=`SPD*1.0*ACC:${IBAN}*${am}CC:CZK*MSG:DAR FARNOSTI KRASLICE*`;
      const q=qrcode(0,'M');q.addData(spd);q.make();
      qrBox.innerHTML=q.createSvgTag({cellSize:4,margin:0,scalable:true});
      const lab=document.getElementById('qr-amount');
      if(lab)lab.textContent=amount>0?amount.toLocaleString('cs-CZ')+' Kč':'částku zadáte v bance';
    };
    btns.forEach(b=>b.addEventListener('click',()=>{
      btns.forEach(x=>x.setAttribute('aria-pressed',x===b));own.value='';
      amount=+b.dataset.am;render();
    }));
    own.addEventListener('input',()=>{
      btns.forEach(x=>x.setAttribute('aria-pressed',false));
      amount=Math.max(0,Math.round(+own.value.replace(/\s/g,'').replace(',','.')||0));render();
    });
    render();
  }
  // ---------- platba tábora: QR kód s pevnou částkou a jménem dítěte ve zprávě ----------
  const qrT=document.getElementById('qr-tabor');
  if(qrT&&window.qrcode){
    const IBAN='CZ7908000000000860622379', am=+qrT.dataset.amount||0, jm=document.getElementById('tabor-jmeno');
    const clean=t=>t.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[*]/g,' ').toUpperCase().trim().slice(0,40);
    const nar=document.getElementById('tabor-narozeni'), vsLab=document.getElementById('tabor-vs');
    // variabilní symbol = datum narození DDMMRRRR (přijme i „15. 3. 2015“ nebo „15032015“)
    const toVS=t=>{
      const m=t.match(/^\s*(\d{1,2})\s*[.\/ -]\s*(\d{1,2})\s*[.\/ -]\s*(\d{4})\s*$/);
      if(m)return m[1].padStart(2,'0')+m[2].padStart(2,'0')+m[3];
      const d=t.replace(/\D/g,'');return d.length===8?d:'';
    };
    const renderT=()=>{
      const msg=('TABOR 2027 '+clean(jm.value)).trim(), vs=toVS(nar.value);
      vsLab.textContent=vs?'VS: '+vs:'VS: datum narození';
      const q=qrcode(0,'M');q.addData(`SPD*1.0*ACC:${IBAN}*AM:${am.toFixed(2)}*CC:CZK*${qrT.dataset.due?'DT:'+qrT.dataset.due+'*':''}${vs?'X-VS:'+vs+'*':''}${qrT.dataset.ss?'X-SS:'+qrT.dataset.ss.replace(/\D/g,'')+'*':''}MSG:${msg}*`);q.make();
      qrT.innerHTML=q.createSvgTag({cellSize:4,margin:0,scalable:true});
    };
    jm.addEventListener('input',renderT);nar.addEventListener('input',renderT);renderT();
  }
  document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',()=>{
    const t=b.dataset.copy,old=b.textContent;
    (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{b.textContent='Zkopírováno ✓';setTimeout(()=>b.textContent=old,1800)}).catch(()=>{});
  }));

  // ---------- online přihláška na tábor (Netlify Forms → e-mail pořadatelům) ----------
  document.querySelectorAll('form[data-netlify]').forEach(form=>{
    const ok=form.querySelector('.form-ok'),err=form.querySelector('.form-err'),inv=form.querySelector('.form-invalid'),btn=form.querySelector('button[type=submit]');
    form.addEventListener('submit',e=>{
      e.preventDefault();
      [ok,err,inv].forEach(x=>x&&(x.hidden=true));
      form.classList.add('tried');
      if(!form.checkValidity()){inv.hidden=false;const f=form.querySelector(':invalid');if(f){f.focus({preventScroll:true});f.scrollIntoView({block:'center',behavior:'smooth'})}return}
      btn.disabled=true;
      fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(form)).toString()})
        .then(r=>{if(!r.ok)throw r.status;ok.hidden=false;form.reset();form.classList.remove('tried')})
        .catch(()=>{err.hidden=false})
        .finally(()=>{btn.disabled=false;relayout()});
    });
  });

})();
