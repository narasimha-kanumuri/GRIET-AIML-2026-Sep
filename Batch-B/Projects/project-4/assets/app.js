(() => {
  'use strict';
  const $ = (selector, scope=document) => scope.querySelector(selector);
  const $$ = (selector, scope=document) => [...scope.querySelectorAll(selector)];
  const storedKey = 'griet-d04-v1-progress';
  let completed = {};
  try { completed = JSON.parse(localStorage.getItem(storedKey) || '{}') || {}; } catch { completed = {}; }
  const tracked = ['project','m01','m02','m03','m04','m05','sprint','homework','methods'];
  function updateProgress() {
    const n = tracked.filter(k => completed[k]).length;
    $('#progress-label').textContent = `${n} / ${tracked.length}`;
    $('#progress-fill').style.width = `${n/tracked.length*100}%`;
    $$('[data-complete]').forEach(b => { const yes = !!completed[b.dataset.complete]; b.setAttribute('aria-pressed',String(yes)); b.firstChild.textContent = yes ? 'Completed ' : 'Mark complete '; });
  }
  document.addEventListener('click', e => {
    const done=e.target.closest('[data-complete]');
    if (done) { completed[done.dataset.complete]=!completed[done.dataset.complete]; try{localStorage.setItem(storedKey,JSON.stringify(completed));}catch{} updateProgress(); }
    const copy=e.target.closest('.copy-code');
    if(copy){const code=copy.parentElement.querySelector('code')?.textContent || ''; navigator.clipboard.writeText(code).then(()=>{copy.textContent='Copied';setTimeout(()=>copy.textContent='Copy code',1300);}).catch(()=>{copy.textContent='Select text';});}
  });
  updateProgress();
  $('#reset-progress').addEventListener('click',()=>{ if(!confirm('Clear Day 04 completion checks on this device?'))return;completed={}; try{localStorage.removeItem(storedKey);}catch{}updateProgress(); });
  $('#menu-btn').addEventListener('click',()=>$('#sidebar').classList.toggle('open'));
  $$('.side-nav a').forEach(a=>a.addEventListener('click',()=>$('#sidebar').classList.remove('open')));
  $('#font-btn').addEventListener('click',()=>document.body.classList.toggle('large-type'));
  $('#projector-btn').addEventListener('click',()=>document.body.classList.toggle('projector'));
  function addCopyButtons(scope=document) { $$('pre',scope).forEach(pre=>{if(pre.querySelector('.copy-code'))return;const b=document.createElement('button');b.type='button';b.className='copy-code';b.textContent='Copy code';b.setAttribute('aria-label','Copy code block');pre.insertBefore(b,pre.firstChild);}); }
  addCopyButtons();
  const tabs=$$('[data-tab]');
  function selectTab(name) {
    tabs.forEach(btn=>{const active=btn.dataset.tab===name;btn.setAttribute('aria-selected',String(active));btn.tabIndex=active?0:-1;});
    $$('.tab-pane').forEach(p=>p.hidden=p.id!=='tab-'+name);
    if(name!=='open')document.querySelector('.content-wrap').scrollIntoView({behavior:'smooth',block:'start'});
  }
  tabs.forEach((btn,i)=>{
    btn.addEventListener('click',()=>selectTab(btn.dataset.tab));
    btn.addEventListener('keydown',e=>{if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();const dir=e.key==='ArrowRight'?1:-1;const target=tabs[(i+dir+tabs.length)%tabs.length];target.focus();selectTab(target.dataset.tab);}});
  });
  // Passwords never enter localStorage, URLs or HTML. Server only returns a protected tier following verification.
  $$('form[data-tier]').forEach(form=>form.addEventListener('submit',async e=>{
    e.preventDefault();
    const tier=form.dataset.tier;
    const feedback=$('.form-feedback',form);
    const password=form.elements.password.value;
    if(!form.elements.gate.checked){feedback.textContent='Complete the release checkpoint first.';return;}
    const btn=$('button[type=submit]',form); btn.disabled=true;feedback.textContent='Checking teacher release…';
    try{
      const res=await fetch('/api/unlock/'+tier,{method:'POST',headers:{'Content-Type':'application/json'},credentials:'same-origin',body:JSON.stringify({password})});
      if(!res.ok){feedback.textContent=res.status===401?'Password not accepted. Ask your instructor for the correct tier.':res.status===404?'Protected tiers require the teaching server, not a static file.':'Unable to unlock: '+res.status;return;}
      const data=await res.json();
      const htmlRes=await fetch('/api/tier/'+tier,{credentials:'same-origin'});
      if(!htmlRes.ok)throw Error('Tier access denied');
      const target=$('#'+tier+'-content');target.innerHTML=await htmlRes.text();target.hidden=false;
      form.closest('.unlock-shell').hidden=true;
      addCopyButtons(target);
      feedback.textContent='';
      target.scrollIntoView({behavior:'smooth',block:'start'});
    }catch(err){feedback.textContent='Protected tier unavailable. Run the local teaching server to unlock; '+err.message;}
    finally{form.elements.password.value='';btn.disabled=false;}
  }));
  const navItems=$$('[data-nav]');
  if('IntersectionObserver' in window){const observer=new IntersectionObserver(entries=>{for(const entry of entries){if(entry.isIntersecting){navItems.forEach(a=>a.classList.toggle('active',a.dataset.nav===entry.target.id));}}},{rootMargin:'-15% 0px -75% 0px'});$$('.lesson').forEach(section=>observer.observe(section));}
  let seconds=3600, interval=null;
  function renderTimer(){const m=Math.floor(seconds/60),s=seconds%60;$('#timer').textContent=`${String(m).padStart(2,'0')}:${String(s).padStart(2,'0')}`;}
  $('#timer-toggle').addEventListener('click',()=>{if(interval){clearInterval(interval);interval=null;$('#timer-toggle').textContent='Resume';return;}
    $('#timer-toggle').textContent='Pause';interval=setInterval(()=>{seconds=Math.max(0,seconds-1);renderTimer();if(!seconds){clearInterval(interval);interval=null;$('#timer-toggle').textContent='Restart';}},1000);if(seconds===0){seconds=3600;renderTimer();}});
  $('#timer-reset').addEventListener('click',()=>{if(interval)clearInterval(interval);interval=null;seconds=3600;renderTimer();$('#timer-toggle').textContent='Start';});
})();
