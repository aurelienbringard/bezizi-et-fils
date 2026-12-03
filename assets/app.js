const io=new IntersectionObserver(e=>e.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.12});
document.querySelectorAll('.rv').forEach(el=>io.observe(el));
const b=document.querySelector('.burger'),u=document.querySelector('nav ul');
if(b)b.addEventListener('click',()=>{const o=u.classList.toggle('open');b.setAttribute('aria-expanded',o)});

(function(){
  const list=document.getElementById('faq-list');
  if(!list) return;
  const items=[...list.querySelectorAll('.faq-item')];
  const cats=[...list.querySelectorAll('.faq-cat')];
  const empty=document.getElementById('faq-empty');
  const search=document.getElementById('faq-search');
  const chips=[...document.querySelectorAll('.chip')];
  const fold=s=>(s||'').normalize('NFD').replace(/\p{Diacritic}/gu,'').toLowerCase();
  let cat='all';

  const open=item=>{
    items.forEach(el=>{
      const on=el===item;
      el.classList.toggle('is-open',on);
      const btn=el.querySelector('.faq-btn');
      if(btn)btn.setAttribute('aria-expanded',on?'true':'false');
    });
  };
  const closeAll=()=>{
    items.forEach(el=>{
      el.classList.remove('is-open');
      const btn=el.querySelector('.faq-btn');
      if(btn)btn.setAttribute('aria-expanded','false');
    });
  };
  items.forEach(el=>{
    const btn=el.querySelector('.faq-btn');
    btn.addEventListener('click',()=>{
      if(el.classList.contains('is-open')) closeAll();
      else {
        open(el);
        if(el.id) history.replaceState(null,'','#'+el.id);
      }
    });
  });

  const apply=()=>{
    const q=fold(search?search.value.trim():'');
    let n=0;
    items.forEach(el=>{
      const matchCat=cat==='all'||el.dataset.cat===cat;
      const matchQ=!q||fold(el.textContent).includes(q);
      const show=matchCat&&matchQ;
      el.classList.toggle('is-hidden',!show);
      if(show) n++;
    });
    cats.forEach(sec=>{
      const vis=[...sec.querySelectorAll('.faq-item')].some(el=>!el.classList.contains('is-hidden'));
      sec.classList.toggle('is-hidden',!vis);
    });
    if(empty){
      empty.hidden=n>0;
      list.hidden=n===0;
    }
  };
  chips.forEach(ch=>{
    ch.addEventListener('click',()=>{
      cat=ch.dataset.cat;
      chips.forEach(c=>{
        const on=c===ch;
        c.classList.toggle('is-on',on);
        c.setAttribute('aria-pressed',on?'true':'false');
      });
      apply();
    });
  });
  if(search) search.addEventListener('input',apply);

  const fromHash=()=>{
    const id=decodeURIComponent(location.hash.replace(/^#/,''));
    if(!id) return;
    const el=document.getElementById(id);
    if(!el||!el.classList.contains('faq-item')) return;
    const owner=el.dataset.cat;
    const chip=chips.find(c=>c.dataset.cat===owner);
    if(chip) chip.click();
    open(el);
    requestAnimationFrame(()=>el.scrollIntoView({behavior:'smooth',block:'start'}));
  };
  fromHash();
  window.addEventListener('hashchange',fromHash);
})();
