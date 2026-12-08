const $=s=>document.querySelector(s),$$=s=>document.querySelectorAll(s);
if('IntersectionObserver' in window){document.documentElement.classList.add('js');
const o=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');o.unobserve(e.target)}}));$$('.rv').forEach(e=>o.observe(e))}
addEventListener('scroll',()=>$('header').classList.toggle('up',scrollY>10));
$('.menu').onclick=e=>e.currentTarget.setAttribute('aria-expanded',$('nav').classList.toggle('open'));
$$('.filters button').forEach(b=>b.onclick=()=>{$$('.filters button').forEach(x=>x.setAttribute('aria-pressed',x===b));$$('.shot').forEach(s=>s.hidden=b.dataset.f!=='All'&&s.dataset.c!==b.dataset.f)});
$$('.shot').forEach(s=>s.onclick=()=>{$('#box div').innerHTML=s.innerHTML;$('#box').showModal()});
if($('#box'))$('#box > button').onclick=()=>$('#box').close();
if($('#quote'))$('#quote').onsubmit=e=>{e.preventDefault();const t=[...new FormData(e.target)].map(([k,v])=>k+': '+v).join('\n');location.href='https://wa.me/919820012345?text='+encodeURIComponent('Quote request\n'+t)};
