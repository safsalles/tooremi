// Contador de visitas (Google Analytics) e aviso de cookies.
// O Google só é carregado depois que a pessoa aceita. Sem ID, nada disto aparece.
(()=>{
const ID='G-5YVQHK604F';
if(!/^G-[A-Z0-9]+$/.test(ID))return;
const raiz=new URL('.',document.currentScript.src).href,H=document.documentElement;
const T={pt:['Podemos contar a sua visita?','Usamos cookies do Google Analytics só para saber quantas pessoas passam por aqui e o que elas veem.','Aceitar','Recusar','Privacidade e cookies'],
         en:['Can we count your visit?','We use Google Analytics cookies only to learn how many people come by and what they look at.','Accept','Decline','Privacy and cookies']};
const le=()=>{try{return localStorage.getItem('cookies')}catch{}},guarda=v=>{try{localStorage.setItem('cookies',v)}catch{}};
let aviso,ligado=false;
function liga(){
  window['ga-disable-'+ID]=false;
  if(ligado)return; ligado=true;
  window.dataLayer=window.dataLayer||[];
  window.gtag=function(){dataLayer.push(arguments)};
  gtag('js',new Date());
  gtag('config',ID,{allow_google_signals:false,allow_ad_personalization_signals:false});
  const s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ID;document.head.append(s);
}
function desliga(){
  window['ga-disable-'+ID]=true;
  const d=location.hostname.replace(/^www\./,'');
  document.cookie.split(';').map(c=>c.split('=')[0].trim()).filter(n=>/^_ga/.test(n)).forEach(n=>['',';domain='+d,';domain=.'+d].forEach(x=>document.cookie=n+'=;path=/;max-age=0'+x));
}
function mostra(foco){
  if(!aviso){
    aviso=document.createElement('section');aviso.className='cookies';
    aviso.innerHTML='<div><strong></strong><p><span></span> <a></a></p></div><div class="acts"><button type="button"></button><button type="button"></button></div>';
    aviso.querySelector('a').href=raiz+'privacidade/';
    aviso.querySelectorAll('button').forEach((b,i)=>b.onclick=()=>{const v=i?'nao':'sim';guarda(v);i?desliga():liga();aviso.hidden=true});
    document.body.append(aviso);
  }
  aviso.hidden=false;texto();if(foco)aviso.querySelector('button').focus();
}
let rodape;
function texto(){
  const t=T[H.lang==='en'?'en':'pt'];
  if(rodape)rodape.textContent=t[4];
  if(!aviso)return;
  aviso.setAttribute('aria-label',t[4]);
  aviso.querySelector('strong').textContent=t[0];aviso.querySelector('span').textContent=t[1];aviso.querySelector('a').textContent=t[4];
  aviso.querySelectorAll('button').forEach((b,i)=>b.textContent=t[2+i]);
}
function comeca(){
  const f=document.querySelector('footer .in');
  if(f){const p=document.createElement('p');rodape=document.createElement('a');rodape.href=raiz+'privacidade/';p.append(rodape);f.append(p)}
  new MutationObserver(texto).observe(H,{attributeFilter:['lang']});
  const b=document.getElementById('mudar-cookies');if(b)b.onclick=()=>mostra(true);
  const v=le();if(v==='sim')liga();else if(v!=='nao')mostra();
  texto();
}
document.readyState==='loading'?document.addEventListener('DOMContentLoaded',comeca):comeca();
})();
