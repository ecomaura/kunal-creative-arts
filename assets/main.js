const $=s=>document.querySelector(s),$$=s=>document.querySelectorAll(s);
addEventListener('scroll',()=>$('header').classList.toggle('up',scrollY>10));
$('.menu').onclick=e=>e.currentTarget.setAttribute('aria-expanded',$('nav').classList.toggle('open'));
$$('.filters button').forEach(b=>b.onclick=()=>{$$('.filters button').forEach(x=>x.setAttribute('aria-pressed',x===b));$$('.shot').forEach(s=>s.hidden=b.dataset.f!=='All'&&s.dataset.c!==b.dataset.f)});
$$('.shot').forEach(s=>s.onclick=()=>{$('#box div').innerHTML=s.innerHTML;$('#box').showModal()});
if($('#box'))$('#box > button').onclick=()=>$('#box').close();
if($('#quote'))$('#quote').onsubmit=e=>{e.preventDefault();const t=[...new FormData(e.target)].map(([k,v])=>k+': '+v).join('\n');location.href='https://wa.me/'+e.target.dataset.wa+'?text='+encodeURIComponent('Quote request\n'+t)};
