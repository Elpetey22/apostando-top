/* apostando.top: cuenta regresiva del partido destacado, cinta de partidos y recuadro de sponsor de portada. */
(function(){
var L=(document.documentElement.lang||'es').slice(0,2);
var T={es:['Empieza en','días','hs','min','seg','Presentado por','Tu marca acá','Ya empezó'],en:['Kick-off in','days','hrs','min','sec','Presented by','Your brand here','Kicked off'],de:['Anpfiff in','Tage','Std','Min','Sek','Sponsorfläche','Ihre Marke hier','Angepfiffen'],it:['Si parte tra','giorni','ore','min','sec','Spazio sponsor','Il tuo brand qui','Iniziata'],fr:['Début dans','jours','h','min','s','Espace sponsor','Votre marque ici','Coup d\'envoi'],pt:['Começa em','dias','h','min','s','','','Começou'],tr:['Başlamasına','gün','sa','dk','sn','Sponsor alanı','Markanız burada','Başladı'],id:['Mulai dalam','hari','jam','mnt','dtk','Ruang sponsor','Brand Anda di sini','Sudah mulai'],vi:['Bắt đầu sau','ngày','giờ','phút','giây','Tài trợ','Thương hiệu của bạn','Đã bắt đầu']};
var t=T[L]||T.en;
var f=document.querySelector('.ap-feat');
if(f){
  var k=f.querySelector('.ap-kicker'); var m=k&&k.textContent.match(/(\d{1,2})\/(\d{1,2})\D+(\d{1,2}):(\d{2})/);
  var lb=document.createElement('span'); lb.className='ap-cd-t'; lb.textContent=t[0]; var w=document.createElement('div'); w.className='ap-cdw'; w.appendChild(lb); if(m){f.insertBefore(w,f.querySelector('h2'));}
  if(m){
    var now=Date.now(), y=new Date().getUTCFullYear();
    var ts=Date.UTC(y,m[2]-1,+m[1],+m[3]+3,+m[4]); if(ts<now-15552e6) ts=Date.UTC(y+1,m[2]-1,+m[1],+m[3]+3,+m[4]);
    var cd=document.createElement('div'); cd.className='ap-cd'; cd.setAttribute('role','timer'); lb.after(cd);
    var u=function(){var s=Math.max(0,Math.floor((ts-Date.now())/1000)); if(!s){cd.innerHTML='<b class="ap-live">'+t[7]+'</b>';return;} var p=[Math.floor(s/86400),Math.floor(s%86400/3600),Math.floor(s%3600/60),s%60]; cd.innerHTML=p.map(function(v,i){return '<span><b>'+(v<10?'0':'')+v+'</b><i>'+t[i+1]+'</i></span>';}).join('');};
    u(); setInterval(u,1000);
  }
  if(L!=='pt'){var sp=document.createElement('a'); sp.className='ap-spon'; sp.href='/publicidad/'; sp.innerHTML='<span>'+t[5]+'</span><b>'+t[6]+' →</b>'; f.appendChild(sp);}
}
var rows=document.querySelectorAll('.ap-row');
if(rows.length){
  var h='';
  rows.forEach(function(r){var tm=r.querySelector('.ap-time b'); var tn=r.querySelectorAll('.ap-teams > span:not(.ap-meta)'); if(tm&&tn.length>1){h+='<a href="'+r.getAttribute('href')+'"><b>'+tm.textContent+'</b>'+tn[0].textContent.trim()+' <i>vs</i> '+tn[1].textContent.trim()+'</a>';}});
  var home=document.querySelector('.ap-home');
  if(h&&home){var tk=document.createElement('div'); tk.className='ap-tick'; tk.setAttribute('aria-hidden','true'); tk.innerHTML='<div>'+h+h+h+h+'</div>'; home.parentNode.insertBefore(tk,home); var fx=function(){tk.style.transform='none'; var l=tk.getBoundingClientRect().left; tk.style.transform='translateX('+(-l)+'px)';}; fx(); window.addEventListener('resize',fx);}
}
})();

/* Afiliados por región (assets/afiliados.json). Solo en previas, nunca en portugués ni desde Brasil. */
(function () {
  var lang = (document.documentElement.lang || 'es').slice(0, 2);
  if (lang === 'pt' || !document.body.classList.contains('single-post')) return;
  var tz = ''; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
  if (!tz || /^America\/(Sao_Paulo|Bahia|Fortaleza|Recife|Belem|Manaus|Cuiaba|Campo_Grande|Porto_Velho|Boa_Vista|Rio_Branco|Araguaina|Maceio|Noronha|Santarem|Eirunepe)/.test(tz)) return;
  fetch('https://cdn.jsdelivr.net/gh/Elpetey22/apostando-top@main/assets/afiliados.json').then(function (r) { return r.json(); }).then(function (cfg) {
    var reg = null, rs = cfg.regiones || {};
    Object.keys(rs).forEach(function (k) { var x = rs[k]; if (x.enabled && x.url && x.zonas.some(function (z) { return tz.indexOf(z) === 0; })) reg = x; });
    if (!reg) return;
    var anchor = document.querySelector('.ap-dato') || document.querySelector('.ap-sources');
    if (!anchor) return;
    var box = document.createElement('aside'); box.className = 'ap-afil';
    var a = document.createElement('a'); a.href = reg.url; a.rel = 'sponsored nofollow noopener'; a.target = '_blank';
    a.innerHTML = '<span class="ap-afil-k">Publicidad' + (reg.marca ? ' · ' + reg.marca : '') + '</span><b></b><i>→</i>';
    a.querySelector('b').textContent = reg.texto;
    var lg = document.createElement('p'); lg.className = 'ap-afil-legal'; lg.textContent = reg.legal;
    box.appendChild(a); box.appendChild(lg); anchor.parentNode.insertBefore(box, anchor);
  }).catch(function () {});
})();
