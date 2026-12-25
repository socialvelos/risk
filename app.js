(function(){
function showErr(m){
  var c=document.getElementById('toasts');if(!c)return;
  var e=document.createElement('div');e.className='toast err';e.textContent=m;c.appendChild(e);
  setTimeout(function(){if(e.parentNode)e.parentNode.removeChild(e);},4500);
}
window.onerror=function(m,u,l){showErr('خطأ: '+m+' ('+l+')');};

var PREFIX='risk-sv-';
var SKEY='risk_sv_v7';
var PID_PREFIX='risk_pid_';
var ICONS={
  cardMini:'<svg viewBox="0 0 16 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><rect x="2.5" y="2" width="11" height="16" rx="2"/><line x1="5.5" y1="7" x2="10.5" y2="7"/></svg>',
  soundOn:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M18.8 5.5a9.5 9.5 0 0 1 0 13"/></svg>',
  soundOff:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><line x1="22" y1="9" x2="16" y2="15"/><line x1="16" y1="9" x2="22" y2="15"/></svg>',
  eye:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.8-7 10-7 10 7 10 7-3.8 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></svg>',
  eyeOff:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M9.9 4.2A10.7 10.7 0 0 1 12 4c6.2 0 10 8 10 8a17.6 17.6 0 0 1-3.4 4.4"/><path d="M6.6 6.6A17.7 17.7 0 0 0 2 12s3.8 8 10 8a10.4 10.4 0 0 0 5.4-1.5"/><line x1="2" y1="2" x2="22" y2="22"/></svg>',
  check:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>'
};
var COLORS=[
  {id:'purple',name:'بنفسجي',hex:'#8142a8'},
  {id:'red',name:'أحمر',hex:'#c92622'},
  {id:'blue',name:'أزرق',hex:'#2269bd'},
  {id:'green',name:'أخضر',hex:'#288246'},
  {id:'yellow',name:'أصفر',hex:'#c99714'},
  {id:'white',name:'أبيض',hex:'#f5f5f2'}
];
var CCOL={na:'#d9b13a',sa:'#d97834',eu:'#4e78ad',af:'#b85842',as:'#72964a',au:'#8b669c'};
var ILBL={infantry:'جندي',cavalry:'فارس',artillery:'مدفع',wild:'جوكر'};
var CSIL={
  na:'<path d="M12,18 L34,10 L58,14 L76,12 L90,26 L78,38 L84,48 L70,58 L54,68 L48,80 L58,90 L44,92 L34,76 L26,56 L18,38 Z"/>',
  sa:'<path d="M36,8 L56,8 L72,22 L76,40 L64,62 L52,82 L44,94 L34,88 L32,66 L26,44 L24,24 Z"/>',
  eu:'<path d="M22,22 L42,10 L68,14 L82,30 L78,52 L88,68 L74,78 L58,72 L46,84 L32,76 L20,66 L14,48 L26,38 Z"/>',
  af:'<path d="M16,18 L42,12 L68,18 L80,36 L88,52 L74,70 L60,92 L46,92 L38,72 L34,54 L14,46 L10,30 Z"/>',
  as:'<path d="M10,24 L30,12 L62,10 L92,18 L96,34 L82,50 L72,68 L58,82 L44,74 L32,84 L20,70 L10,56 L16,38 Z"/>',
  au:'<path d="M16,44 L44,24 L74,26 L92,48 L88,74 L64,84 L40,76 L18,68 Z"/>'
};
var PINS={alaska:[20,26],nw_terr:[40,26],greenland:[74,20],alberta:[38,44],ontario:[55,44],quebec:[72,46],west_us:[36,60],east_us:[58,58],cent_am:[48,80],venezuela:[46,20],peru:[36,44],brazil:[62,40],argentina:[44,76],iceland:[24,20],scand:[48,22],ukraine:[76,42],uk:[26,46],n_eu:[48,46],w_eu:[28,66],s_eu:[54,68],n_af:[28,32],egypt:[60,26],e_af:[70,48],congo:[46,56],s_af:[54,80],madagascar:[80,68],ural:[28,28],siberia:[48,24],yakutsk:[68,20],kamchatka:[86,26],irkutsk:[64,38],mongolia:[62,50],afghan:[32,46],china:[58,60],japan:[86,52],mid_east:[20,60],india:[44,70],siam:[64,74],indonesia:[28,18],new_guinea:[52,18],w_au:[34,56],e_au:[70,56]};
var TERR=[
  ['alaska','ألاسكا','na','infantry'],['nw_terr','الإقليم الشمالي الغربي','na','artillery'],['greenland','جرينلاند','na','cavalry'],
  ['alberta','ألبرتا','na','infantry'],['ontario','أونتاريو','na','cavalry'],['quebec','كيبيك','na','artillery'],
  ['west_us','غرب الولايات المتحدة','na','infantry'],['east_us','شرق الولايات المتحدة','na','artillery'],['cent_am','أمريكا الوسطى','na','cavalry'],
  ['venezuela','فنزويلا','sa','artillery'],['peru','بيرو','sa','cavalry'],['brazil','البرازيل','sa','artillery'],['argentina','الأرجنتين','sa','infantry'],
  ['iceland','آيسلندا','eu','infantry'],['scand','إسكندنافيا','eu','artillery'],['ukraine','أوكرانيا','eu','artillery'],
  ['uk','بريطانيا العظمى','eu','cavalry'],['n_eu','شمال أوروبا','eu','cavalry'],['w_eu','غرب أوروبا','eu','infantry'],['s_eu','جنوب أوروبا','eu','cavalry'],
  ['n_af','شمال أفريقيا','af','infantry'],['egypt','مصر','af','infantry'],['e_af','شرق أفريقيا','af','artillery'],
  ['congo','الكونغو','af','cavalry'],['s_af','جنوب أفريقيا','af','artillery'],['madagascar','مدغشقر','af','infantry'],
  ['ural','الأورال','as','cavalry'],['siberia','سيبيريا','as','artillery'],['yakutsk','ياكوتسك','as','cavalry'],
  ['kamchatka','كامشاتكا','as','cavalry'],['irkutsk','إيركوتسك','as','infantry'],['mongolia','منغوليا','as','artillery'],
  ['afghan','أفغانستان','as','infantry'],['china','الصين','as','cavalry'],['japan','اليابان','as','infantry'],
  ['mid_east','الشرق الأوسط','as','artillery'],['india','الهند','as','infantry'],['siam','سيام','as','artillery'],
  ['indonesia','إندونيسيا','au','cavalry'],['new_guinea','غينيا الجديدة','au','cavalry'],['w_au','غرب أستراليا','au','artillery'],['e_au','شرق أستراليا','au','infantry']
];

function $(id){return document.getElementById(id);}
function setHidden(el,h){if(!el)return;if(h)el.classList.add('hidden');else el.classList.remove('hidden');}
function esc(s){return String(s==null?'':s).replace(/&/g,'&').replace(/</g,'<').replace(/>/g,'>').replace(/"/g,'"').replace(/'/g,''');}
function normName(s){return String(s||'').replace(/\s+/g,' ').replace(/^\s+|\s+$/g,'').toLowerCase();}
function toast(m){
  var c=$('toasts');if(!c)return;
  var e=document.createElement('div');e.className='toast';e.textContent=m;c.appendChild(e);
  setTimeout(function(){e.style.opacity='0';e.style.transition='opacity 0.25s';setTimeout(function(){if(e.parentNode)e.parentNode.removeChild(e);},260);},2600);
}
function getQuery(k){
  var q=window.location.search||'';
  var m=q.match(new RegExp('[?&]'+k+'=([^&]+)'));
  return m?decodeURIComponent(m[1]):'';
}
function roomURL(){return window.location.href.split('?')[0].split('#')[0]+'?room='+rCode;}
function getCol(id){for(var i=0;i<COLORS.length;i++){if(COLORS[i].id===id)return COLORS[i];}return COLORS[0];}
function showScr(id){
  var list=['screen-home','screen-setup','screen-lobby','screen-game'];
  for(var i=0;i<list.length;i++){setHidden($(list[i]),list[i]!==id);}
  if(id==='screen-home')refreshResumeBtn();
}
function copyTxt(t,lbl){
  try{if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(function(){toast(lbl);},function(){toast(t);});return;}}catch(e){}
  toast(t);
}
function loadScript(urls,idx,cb){
  if(idx>=urls.length){cb(false);return;}
  var s=document.createElement('script');s.async=true;s.src=urls[idx];
  var done=false;
  var tm=setTimeout(function(){if(!done){done=true;loadScript(urls,idx+1,cb);}},5000);
  s.onload=function(){if(!done){done=true;clearTimeout(tm);cb(true);}};
  s.onerror=function(){if(!done){done=true;clearTimeout(tm);loadScript(urls,idx+1,cb);}};
  document.head.appendChild(s);
}
function ensurePeer(cb){
  if(typeof window.Peer!=='undefined'){cb(true);return;}
  loadScript(['https://cdn.jsdelivr.net/npm/peerjs@1.5.4/dist/peerjs.min.js','https://unpkg.com/peerjs@1.5.4/dist/peerjs.min.js'],0,function(ok){cb(ok&&typeof window.Peer!=='undefined');});
}
function ensureQR(cb){
  if(typeof window.QRCode!=='undefined'){cb(true);return;}
  loadScript(['https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js','https://cdn.jsdelivr.net/npm/qrcodejs@1.0.0/qrcode.min.js'],0,function(ok){cb(ok&&typeof window.QRCode!=='undefined');});
}
function randInt(mx){
  try{if(window.crypto&&window.crypto.getRandomValues){var a=new Uint32Array(1);window.crypto.getRandomValues(a);return a[0]%mx;}}catch(e){}
  return Math.floor(Math.random()*mx);
}
function shuf(arr){
  var x=arr.slice(),i,j,t;
  for(i=x.length-1;i>0;i--){j=randInt(i+1);t=x[i];x[i]=x[j];x[j]=t;}
  return x;
}

function cardBackSVG(uid){
  var u=uid||'d';
  return '<svg viewBox="0 0 180 260" xmlns="http://www.w3.org/2000/svg">'
    +'<defs>'
    +'<linearGradient id="cbg-'+u+'" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#1b293b"/><stop offset="55%" stop-color="#111b27"/><stop offset="100%" stop-color="#090f17"/></linearGradient>'
    +'<linearGradient id="cgold-'+u+'" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#f8dc8c"/><stop offset="50%" stop-color="#cfa03e"/><stop offset="100%" stop-color="#8c6419"/></linearGradient>'
    +'<linearGradient id="cbdg-'+u+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#1d2c3f"/><stop offset="100%" stop-color="#0b121c"/></linearGradient>'
    +'</defs>'
    +'<rect width="180" height="260" fill="url(#cbg-'+u+')"/>'
    +'<g stroke="rgba(217,169,68,0.1)" stroke-width="0.9" fill="none">'
    +'<line x1="0" y1="65" x2="180" y2="65"/><line x1="0" y1="130" x2="180" y2="130" stroke-dasharray="4 4"/><line x1="0" y1="195" x2="180" y2="195"/>'
    +'<line x1="45" y1="0" x2="45" y2="260"/><line x1="90" y1="0" x2="90" y2="260" stroke-dasharray="4 4"/><line x1="135" y1="0" x2="135" y2="260"/>'
    +'</g>'
    +'<g fill="rgba(217,169,68,0.11)">'
    +'<path d="M16,32 L64,22 L78,56 L44,82 L16,64 Z"/>'
    +'<path d="M108,42 L160,30 L166,86 L120,92 Z"/>'
    +'<path d="M20,174 L76,164 L88,216 L44,234 L16,208 Z"/>'
    +'<path d="M108,162 L160,152 L164,214 L118,228 Z"/>'
    +'</g>'
    +'<rect x="9" y="9" width="162" height="242" rx="10" fill="none" stroke="url(#cgold-'+u+')" stroke-width="1.8" opacity="0.82"/>'
    +'<rect x="15" y="15" width="150" height="230" rx="6" fill="none" stroke="rgba(247,215,127,0.28)" stroke-width="1"/>'
    +'<g transform="translate(146,32)" stroke="#e6bc5c" fill="none" opacity="0.72">'
    +'<circle r="13" stroke-width="1.1"/><line x1="0" y1="-16" x2="0" y2="16" stroke-width="1"/><line x1="-16" y1="0" x2="16" y2="0" stroke-width="1"/>'
    +'<polygon points="0,-12 2.8,0 0,2.8 -2.8,0" fill="#e6bc5c" stroke="none"/>'
    +'</g>'
    +'<g transform="translate(90,130) rotate(-90)">'
    +'<rect x="-92" y="-32" width="184" height="64" rx="11" fill="url(#cbdg-'+u+')" stroke="url(#cgold-'+u+')" stroke-width="2.4"/>'
    +'<rect x="-86" y="-26" width="172" height="52" rx="7" fill="none" stroke="rgba(247,215,127,0.26)" stroke-width="1"/>'
    +'<rect x="-62" y="-32" width="124" height="3.2" rx="1.5" fill="#c92a2a"/>'
    +'<rect x="-62" y="28.8" width="124" height="3.2" rx="1.5" fill="#c92a2a"/>'
    +'<text x="0" y="16" text-anchor="middle" font-family="Cairo,Tahoma,sans-serif" font-size="46" font-weight="900" fill="url(#cgold-'+u+')">ريسك</text>'
    +'</g>'
    +'</svg>';
}

function unitInner(t,f){
  if(t==='infantry'){
    return '<g fill="'+f+'">'
      +'<path d="M20 13.5c0-4.6 4.4-7.8 9.8-7.8s9.8 3.2 9.8 7.8v1.2H20v-1.2z"/>'
      +'<rect x="17.5" y="14.2" width="24.6" height="2.8" rx="1.4"/>'
      +'<circle cx="29.8" cy="21.2" r="4.3"/>'
      +'<path d="M21 29.8c0-3 3.6-4.8 8.8-4.8s8.8 1.8 8.8 4.8v10.4h-3.6v11.6h-4.2V41.5h-2v10.3h-4.2V40.2H21V29.8z"/>'
      +'<path d="M21 31.2 15.8 36.4l2.4 2.4 4.2-3.6z"/>'
      +'<path d="M38.2 30.8 44.5 34l-1.5 3.1-5.4-2.5z"/>'
      +'<rect x="44.2" y="12.5" width="3.1" height="39.3" rx="1.2"/>'
      +'<polygon points="45.75,3.5 48.3,12.8 43.2,12.8"/>'
      +'<rect x="42.4" y="34" width="6.8" height="2.4" rx="1"/>'
      +'<rect x="13" y="52.2" width="39" height="3.6" rx="1.8" opacity="0.88"/>'
      +'</g>';
  }
  if(t==='cavalry'){
    return '<g fill="'+f+'">'
      +'<path d="M25.5 11.2c1.2-3.4 4.4-5.4 8-5.2 2.4.1 4.4 1.3 5.4 3.1-2.5-.9-5.3-1-8.2-.4l-5.2 2.5z"/>'
      +'<circle cx="31.2" cy="13.2" r="3.4"/>'
      +'<path d="M26.5 17.6h9.2l2.2 8.2h-12.6z"/>'
      +'<path d="M35.5 19.2 49.8 8.4l1.8 2.2-14.6 11.1z"/>'
      +'<path d="M47 18.2c-2.6 0-5.4 1.5-7 4l-3.6 5.2-13.2 2c-5.4.8-9.2 4.6-9.8 9.8l-4 7.8 3.6 1.8 4.4-6.4c1.3.4 2.8.6 4.4.6h8.2l1.8 8.6h4.2l-.9-9.2c2.2-.8 4.1-2.2 5.4-4l4.8 9.2 3.8-1.8-4.5-10.2c1.3-2.1 2-4.6 2.2-7.4l1.8-3.8 5.4-1.5c1.3-.4 2-1.8 1.4-3.1l-.8-1.6c-.7-1.2-1.7-1.4-2.6-1.4z"/>'
      +'<path d="M13.8 31.8c-3.2.5-5.6 2.8-6.4 6.2 2.2-1.4 4.4-2 6.8-1.8z"/>'
      +'<rect x="8" y="52.2" width="48" height="3.6" rx="1.8" opacity="0.88"/>'
      +'</g>';
  }
  return '<g fill="'+f+'">'
    +'<path d="M10.5 23.2 49.5 11.4c2.4-.7 4.8.6 5.4 3 .6 2.3-.7 4.7-3 5.4L13.5 31.8c-2.8.9-5.8-.7-6.6-3.5-.8-2.5.7-4.4 3.6-5.1z"/>'
    +'<rect x="47.5" y="10.2" width="3.4" height="10.8" rx="1.4" transform="rotate(-17 49.2 15.6)"/>'
    +'<circle cx="7.4" cy="28.2" r="3.4"/>'
    +'<path d="M16.5 32.8 43 47.4l-2.6 3.8-26.2-14.8z"/>'
    +'<circle cx="29.5" cy="37.8" r="12.2" fill="none" stroke="'+f+'" stroke-width="4.2"/>'
    +'<circle cx="29.5" cy="37.8" r="3.4"/>'
    +'<g stroke="'+f+'" stroke-width="2" stroke-linecap="round">'
    +'<line x1="29.5" y1="25.8" x2="29.5" y2="49.8"/>'
    +'<line x1="17.5" y1="37.8" x2="41.5" y2="37.8"/>'
    +'<line x1="21" y1="29.3" x2="38" y2="46.3"/>'
    +'<line x1="38" y1="29.3" x2="21" y2="46.3"/>'
    +'</g>'
    +'<circle cx="50.5" cy="48.8" r="3.1"/><circle cx="56.5" cy="48.8" r="3.1"/><circle cx="53.5" cy="43.8" r="3.1"/>'
    +'<rect x="7" y="52.2" width="51" height="3.6" rx="1.8" opacity="0.88"/>'
    +'</g>';
}

function unitSVG(t,f){
  if(t==='wild'){
    return '<svg viewBox="0 0 116 84" xmlns="http://www.w3.org/2000/svg">'
      +'<g fill="#9e201d"><polygon points="58,3 61.5,10.5 69.5,11 63.2,16.2 65.2,23.8 58,19.5 50.8,23.8 52.8,16.2 46.5,11 54.5,10.5"/></g>'
      +'<g transform="translate(2,28) scale(0.56)">'+unitInner('infantry','#1a4e6b')+'</g>'
      +'<g transform="translate(38,22) scale(0.6)">'+unitInner('cavalry','#7c4f0e')+'</g>'
      +'<g transform="translate(76,28) scale(0.56)">'+unitInner('artillery','#8f1c19')+'</g>'
      +'<rect x="10" y="70" width="96" height="3.8" rx="1.9" fill="#181410" opacity="0.84"/>'
      +'</svg>';
  }
  return '<svg viewBox="0 0 64 60" xmlns="http://www.w3.org/2000/svg">'+unitInner(t,f||'#181410')+'</svg>';
}

var snd=true,actx=null;
function ensureAC(){if(!snd)return null;try{if(!actx){var AC=window.AudioContext||window.webkitAudioContext;if(AC)actx=new AC();}if(actx&&actx.state==='suspended')actx.resume();}catch(e){}return actx;}
function tone(f,d,tp,v,dl,f2){
  var c=ensureAC();if(!c)return;
  try{
    var t=c.currentTime+(dl||0),o=c.createOscillator(),g=c.createGain();
    o.type=tp||'triangle';o.frequency.setValueAtTime(f,t);
    if(f2)o.frequency.exponentialRampToValueAtTime(f2,t+d);
    g.gain.setValueAtTime(0.0001,t);
    g.gain.exponentialRampToValueAtTime(v||0.1,t+0.014);
    g.gain.exponentialRampToValueAtTime(0.0001,t+d);
    o.connect(g);g.connect(c.destination);o.start(t);o.stop(t+d+0.025);
  }catch(e){}
}
function noiseBurst(d,v,dl,freq){
  var c=ensureAC();if(!c)return;
  try{
    var t=c.currentTime+(dl||0),len=Math.max(1,Math.floor(c.sampleRate*d));
    var buf=c.createBuffer(1,len,c.sampleRate),ch=buf.getChannelData(0);
    for(var i=0;i<len;i++)ch[i]=(Math.random()*2-1)*(1-i/len);
    var src=c.createBufferSource();src.buffer=buf;
    var flt=c.createBiquadFilter();flt.type='bandpass';flt.frequency.setValueAtTime(freq||1200,t);flt.Q.setValueAtTime(1.2,t);
    var g=c.createGain();g.gain.setValueAtTime(v||0.06,t);g.gain.exponentialRampToValueAtTime(0.0001,t+d);
    src.connect(flt);flt.connect(g);g.connect(c.destination);src.start(t);
  }catch(e){}
}
function vib(p){try{if(navigator&&navigator.vibrate)navigator.vibrate(p);}catch(e){}}
function sfxClick(){tone(420,0.045,'triangle',0.055,0,320);}
function sfxFlip(){noiseBurst(0.11,0.08,0,1600);tone(360,0.08,'sine',0.08,0.04,520);noiseBurst(0.09,0.06,0.22,2200);tone(587,0.14,'triangle',0.1,0.24);tone(880,0.2,'triangle',0.1,0.34);vib(25);}
function sfxTrade(){var fs=[440,554,659,880,1108];for(var i=0;i<fs.length;i++)tone(fs[i],0.2,'triangle',0.1,i*0.065);vib([35,30,45]);}
function sfxTurn(){tone(523,0.12,'triangle',0.09,0);tone(784,0.18,'triangle',0.1,0.11);vib([55,35,55]);}
function sfxShuffle(){for(var i=0;i<4;i++){noiseBurst(0.06,0.06,i*0.075,1400+i*180);tone(280+i*45,0.04,'sine',0.04,i*0.075);}}

function buildTerrDeck(){
  var d=[],i;
  for(i=0;i<TERR.length;i++)d.push({id:TERR[i][0],name:TERR[i][1],continent:TERR[i][2],icon:TERR[i][3]});
  return shuf(d);
}
function buildDeck(){
  var d=buildTerrDeck();
  d.push({id:'wild_1',name:'جوكر',continent:'wild',icon:'wild'});
  d.push({id:'wild_2',name:'جوكر',continent:'wild',icon:'wild'});
  return shuf(d);
}
function setVal(cs){
  if(!cs||cs.length!==3)return 0;
  var w=0,ns=[],u={},k,i;
  for(i=0;i<3;i++){if(cs[i].icon==='wild')w++;else{ns.push(cs[i].icon);u[cs[i].icon]=true;}}
  k=Object.keys(u);
  if(w===0){if(k.length===3)return 10;if(k.length===1)return ns[0]==='artillery'?8:(ns[0]==='cavalry'?6:4);return 0;}
  if(w===1){if(k.length===2)return 10;if(k.length===1)return ns[0]==='artillery'?8:(ns[0]==='cavalry'?6:4);return 10;}
  return 10;
}
function bestSet(h){
  if(!h||h.length<3)return null;
  var b=null,bs=-9999,i,j,k,c,v,w,sc;
  for(i=0;i<h.length-2;i++)for(j=i+1;j<h.length-1;j++)for(k=j+1;k<h.length;k++){
    c=[h[i],h[j],h[k]];v=setVal(c);if(!v)continue;
    w=(c[0].icon==='wild'?1:0)+(c[1].icon==='wild'?1:0)+(c[2].icon==='wild'?1:0);
    sc=v*100-w*10;if(sc>bs){bs=sc;b=[c[0].id,c[1].id,c[2].id];}
  }
  return b;
}
function genMissions(ps){
  var base=['أوروبا + أستراليا + قارة ثالثة','أوروبا + أمريكا الجنوبية + قارة ثالثة','أمريكا الشمالية + أفريقيا','أمريكا الشمالية + أستراليا','آسيا + أمريكا الجنوبية','آسيا + أفريقيا','احتل 24 منطقة','احتل 18 منطقة (جنديان على الأقل بكل منطقة)'];
  var out=[],i,j,p,o,pool,pk;
  for(i=0;i<ps.length;i++){
    p=ps[i];pool=[];
    for(j=0;j<base.length;j++)pool.push({t:base[j],tid:null});
    for(j=0;j<ps.length;j++){o=ps[j];if(o.id!==p.id)pool.push({t:'اقضِ على '+o.name+' ('+getCol(o.color).name+')',tid:o.id});}
    pool=shuf(pool);pk=base[0];
    for(j=0;j<pool.length;j++){if(pool[j].tid!==p.id){pk=pool[j].t;break;}}
    out.push(pk);
  }
  return out;
}

var mode='host',isHost=false,rCode='',myId='',myCol='purple',myName='';
var peer=null,hConn=null,gConns={},hbTm=null,reconnTm=null,pongAt=0,netOk=false,activeRoom=false,hostRetryCnt=0;
var selIds=[],placedIds=[],lastTid='',waitClaim=false;
var hideCards=false,hideMission=false,wakeLock=null;
var st={status:'lobby',players:[],deck:[],discard:[],turn:0,conq:false,drawn:false,vote:null,useDeal:false};

function saveS(){
  try{
    if(!rCode||!myId)return;
    localStorage.setItem(SKEY,JSON.stringify({isHost:isHost,rCode:rCode,myId:myId,myCol:myCol,myName:myName,st:st,ts:Date.now()}));
    localStorage.setItem(PID_PREFIX+rCode,myId);
  }catch(e){}
}
function loadS(){
  try{
    var r=localStorage.getItem(SKEY);if(!r)return null;
    var o=JSON.parse(r);
    if(!o||!o.rCode||!o.myId)return null;
    if(o.ts&&(Date.now()-o.ts)>12*60*60*1000)return null;
    return o;
  }catch(e){return null;}
}
function getRoomPid(cd){
  try{return localStorage.getItem(PID_PREFIX+cd)||'';}catch(e){return '';}
}
function clearS(){try{localStorage.removeItem(SKEY);}catch(e){}refreshResumeBtn();}
function refreshResumeBtn(){
  var sv=loadS(),btn=$('btn-resume'),rc=$('resume-code');
  if(!btn)return;
  if(sv&&sv.rCode){rc.textContent=sv.rCode;setHidden(btn,false);}
  else{setHidden(btn,true);}
}

function requestWakeLock(){
  try{
    if(!activeRoom||!('wakeLock' in navigator)||!navigator.wakeLock)return;
    if(wakeLock)return;
    navigator.wakeLock.request('screen').then(function(l){
      wakeLock=l;
      l.addEventListener('release',function(){wakeLock=null;});
    },function(){});
  }catch(e){}
}
function releaseWakeLock(){
  try{if(wakeLock){wakeLock.release();wakeLock=null;}}catch(e){}
}

function findP(id){for(var i=0;i<st.players.length;i++){if(st.players[i].id===id)return st.players[i];}return null;}
function findGuestByName(nm){
  var n=normName(nm);if(!n)return null;
  for(var i=0;i<st.players.length;i++){
    if(st.players[i].id===myId)continue;
    if(normName(st.players[i].name)===n)return st.players[i];
  }
  return null;
}
function alivePs(){var a=[];for(var i=0;i<st.players.length;i++){if(!st.players[i].eliminated)a.push(st.players[i]);}return a;}
function curP(){return st.players[st.turn]||null;}
function nextAlive(){
  var n=st.players.length;if(!n)return;
  for(var s=1;s<=n;s++){var ix=(st.turn+s)%n;if(!st.players[ix].eliminated){st.turn=ix;break;}}
  st.conq=false;st.drawn=false;
}
function clearTimers(){
  if(hbTm){clearInterval(hbTm);hbTm=null;}
  if(reconnTm){clearTimeout(reconnTm);reconnTm=null;}
}
function killPeer(keepActive){
  clearTimers();
  if(!keepActive){activeRoom=false;releaseWakeLock();}
  if(hConn){try{hConn.close();}catch(e){}hConn=null;}
  var ks=Object.keys(gConns);for(var i=0;i<ks.length;i++){try{gConns[ks[i]].close();}catch(e){}}
  gConns={};netOk=false;
  if(peer){try{peer.destroy();}catch(e){}peer=null;}
}
var PCFG={config:{iceServers:[{urls:'stun:stun.l.google.com:19302'},{urls:'stun:stun1.l.google.com:19302'},{urls:'stun:stun2.l.google.com:19302'},{urls:'stun:stun.cloudflare.com:3478'}]}};

function setConnPill(kind,txt){
  var cls='pill '+(kind==='ok'?'pill-ok':(kind==='off'?'pill-off':'pill-g'));
  var p=$('conn-pill');if(p){p.className=cls;p.textContent=txt;}
  var gp=$('game-conn-pill');if(gp){gp.className=cls+' conn-mini';gp.textContent=txt;}
}
function renderPal(){
  var w=$('palette');if(!w)return;w.innerHTML='';
  for(var i=0;i<COLORS.length;i++){
    (function(c){
      var b=document.createElement('button');b.type='button';
      b.className='swatch'+(c.id==='white'?' w':'')+(myCol===c.id?' sel':'');
      b.style.background=c.hex;b.title=c.name;
      b.addEventListener('click',function(){sfxClick();myCol=c.id;renderPal();});
      w.appendChild(b);
    })(COLORS[i]);
  }
}
function openSetup(m){
  mode=m;
  $('setup-title').textContent=m==='host'?'مضيف':'منضم';
  setHidden($('code-wrap'),m==='host');
  $('submit-lbl').textContent=m==='host'?'إنشاء غرفة':'دخول الغرفة';
  setHidden($('setup-st'),true);
  $('btn-submit').disabled=false;
  var sv=loadS();
  if(sv&&sv.myName&&!$('in-name').value)$('in-name').value=sv.myName;
  if(sv&&sv.myCol)myCol=sv.myCol;
  if(m==='join'&&sv&&sv.rCode&&!$('in-code').value)$('in-code').value=sv.rCode;
  renderPal();showScr('screen-setup');
}
function submitSetup(){
  ensureAC();sfxClick();
  var nm=($('in-name').value||(mode==='host'?'المضيف':'لاعب')).replace(/^\s+|\s+$/g,'');
  if(!nm)nm=mode==='host'?'المضيف':'لاعب';
  myName=nm;
  if(mode==='host'){startHost(nm);}
  else{
    var cd=($('in-code').value||'').replace(/\D/g,'').slice(0,4);
    if(cd.length<4){toast('أدخل رمز الغرفة (4 أرقام)');return;}
    myId='';
    setHidden($('setup-st'),false);$('btn-submit').disabled=true;
    startGuest(nm,cd,false);
  }
}
function startHost(nm){
  killPeer(false);isHost=true;activeRoom=true;hostRetryCnt=0;
  rCode=String(1000+randInt(9000));
  myId='h_'+Math.random().toString(36).slice(2,8);
  st={status:'lobby',players:[{id:myId,name:nm,color:myCol,cards:[],mission:'',eliminated:false}],deck:[],discard:[],turn:0,conq:false,drawn:false,vote:null,useDeal:false};
  saveS();requestWakeLock();enterLobby();setConnPill('off','جاري الربط...');
  ensurePeer(function(ok){if(!ok){setConnPill('off','وضع محلي');return;}connectHostPeer(false);});
}
function scheduleHostReconnect(){
  if(!isHost||!activeRoom||reconnTm)return;
  reconnTm=setTimeout(function(){
    reconnTm=null;
    if(!isHost||!activeRoom)return;
    if(peer&&!peer.destroyed&&peer.disconnected){
      try{peer.reconnect();}catch(e){}
      reconnTm=setTimeout(function(){
        reconnTm=null;
        if(isHost&&activeRoom&&(!peer||peer.destroyed||peer.disconnected)){connectHostPeer(true);}
      },3000);
    }else if(!peer||peer.destroyed){
      connectHostPeer(true);
    }
  },2200);
}
function connectHostPeer(keepCode){
  if(!isHost||!activeRoom||typeof window.Peer==='undefined')return;
  clearTimers();
  if(peer){try{peer.destroy();}catch(e){}peer=null;}
  setConnPill('off','جاري الربط...');
  try{
    var curPeer=new window.Peer(PREFIX+rCode,PCFG);
    peer=curPeer;
    curPeer.on('open',function(){
      if(peer!==curPeer)return;
      hostRetryCnt=0;netOk=true;
      setConnPill('ok','متصل');
      bcastState();
    });
    curPeer.on('connection',function(conn){
      if(peer!==curPeer)return;
      conn.on('data',function(msg){onGuestMsg(conn,msg);});
      conn.on('close',function(){
        var ks=Object.keys(gConns);
        for(var i=0;i<ks.length;i++){if(gConns[ks[i]]===conn)delete gConns[ks[i]];}
      });
    });
    curPeer.on('error',function(err){
      if(peer!==curPeer)return;
      if(err&&err.type==='unavailable-id'){
        if(!keepCode&&st.status==='lobby'&&st.players.length<=1){
          rCode=String(1000+randInt(9000));saveS();$('lobby-code').textContent=rCode;renderQR();
          connectHostPeer(false);return;
        }
        if(hostRetryCnt<20){
          hostRetryCnt++;
          setConnPill('off','إعادة اتصال...');
          reconnTm=setTimeout(function(){reconnTm=null;connectHostPeer(true);},2500);
          return;
        }
      }
      netOk=false;setConnPill('off','إعادة اتصال...');
      scheduleHostReconnect();
    });
    curPeer.on('disconnected',function(){
      if(peer!==curPeer)return;
      netOk=false;setConnPill('off','إعادة اتصال...');
      scheduleHostReconnect();
    });
  }catch(e){
    netOk=false;setConnPill('off','إعادة اتصال...');
    scheduleHostReconnect();
  }
}

function startGuest(nm,cd,isReconn){
  killPeer(isReconn);isHost=false;activeRoom=true;rCode=cd;myName=nm;
  var sv=loadS();
  if(!myId){
    var savedPid=getRoomPid(cd);
    if(savedPid)myId=savedPid;
    else if(sv&&!sv.isHost&&sv.rCode===cd&&sv.myId)myId=sv.myId;
    else myId='u_'+Math.random().toString(36).slice(2,9);
  }
  requestWakeLock();
  if(isReconn)setConnPill('off','إعادة اتصال...');
  ensurePeer(function(ok){
    if(!ok){
      if(!isReconn){toast('تعذر تحميل شبكة الاتصال');setHidden($('setup-st'),true);$('btn-submit').disabled=false;activeRoom=false;}
      else scheduleGuestReconnect();
      return;
    }
    try{
      var curPeer=new window.Peer(PCFG);
      peer=curPeer;
      var joined=false;
      var tm=setTimeout(function(){
        if(peer!==curPeer||joined)return;
        if(!isReconn){
          toast('تعذر العثور على الغرفة');setHidden($('setup-st'),true);$('btn-submit').disabled=false;activeRoom=false;
        }else{
          scheduleGuestReconnect();
        }
      },isReconn?7000:10000);
      curPeer.on('open',function(){
        if(peer!==curPeer)return;
        var conn=curPeer.connect(PREFIX+cd,{reliable:true,serialization:'json'});
        hConn=conn;
        conn.on('open',function(){
          if(hConn!==conn)return;
          joined=true;clearTimeout(tm);netOk=true;pongAt=Date.now();
          setConnPill('ok','متصل');
          conn.send({type:'join',id:myId,name:myName,color:myCol});
          if(isReconn)toast('تمت إعادة الاتصال');
          if(hbTm)clearInterval(hbTm);
          hbTm=setInterval(function(){
            if(!activeRoom||isHost)return;
            if(hConn&&hConn.open){
              try{hConn.send({type:'ping'});}catch(e){}
              if(pongAt&&(Date.now()-pongAt)>12000){
                netOk=false;setConnPill('off','إعادة اتصال...');
                scheduleGuestReconnect();
              }
            }else{
              netOk=false;setConnPill('off','إعادة اتصال...');
              scheduleGuestReconnect();
            }
          },4000);
        });
        conn.on('data',function(msg){if(hConn===conn)onHostMsg(msg);});
        conn.on('close',function(){
          if(hConn!==conn)return;
          netOk=false;setConnPill('off','إعادة اتصال...');
          if(activeRoom)scheduleGuestReconnect();
        });
        conn.on('error',function(){
          if(hConn!==conn)return;
          netOk=false;setConnPill('off','إعادة اتصال...');
          if(activeRoom)scheduleGuestReconnect();
        });
      });
      curPeer.on('error',function(err){
        if(peer!==curPeer)return;
        clearTimeout(tm);
        if(!isReconn&&!joined){
          toast(err&&err.type==='peer-unavailable'?'الغرفة غير موجودة':'تعذر الاتصال بالغرفة');
          setHidden($('setup-st'),true);$('btn-submit').disabled=false;activeRoom=false;
        }else if(activeRoom){
          netOk=false;setConnPill('off','إعادة اتصال...');
          scheduleGuestReconnect();
        }
      });
      curPeer.on('disconnected',function(){
        if(peer!==curPeer)return;
        if(activeRoom){netOk=false;setConnPill('off','إعادة اتصال...');scheduleGuestReconnect();}
      });
    }catch(e){
      if(!isReconn){toast('تعذر الاتصال بالغرفة');setHidden($('setup-st'),true);$('btn-submit').disabled=false;activeRoom=false;}
      else scheduleGuestReconnect();
    }
  });
}
function scheduleGuestReconnect(){
  if(isHost||!activeRoom||reconnTm)return;
  reconnTm=setTimeout(function(){
    reconnTm=null;
    if(!activeRoom||isHost)return;
    if(hConn&&hConn.open&&netOk)return;
    startGuest(myName,rCode,true);
  },2500);
}
function forceReconnect(){
  if(!activeRoom)return;
  toast('جاري إعادة الاتصال...');
  if(isHost){connectHostPeer(true);}
  else{startGuest(myName,rCode,true);}
}
function resumeSession(){
  ensureAC();sfxClick();
  var sv=loadS();if(!sv)return;
  isHost=Boolean(sv.isHost);rCode=sv.rCode;myId=sv.myId;myCol=sv.myCol||'purple';myName=sv.myName||(isHost?'المضيف':'لاعب');
  st=sv.st||st;
  activeRoom=true;requestWakeLock();
  if(st.status==='lobby'){enterLobby();}
  else{showScr('screen-game');renderGame();}
  setConnPill('off','إعادة اتصال...');
  if(isHost){
    ensurePeer(function(ok){if(ok)connectHostPeer(true);else setConnPill('off','وضع محلي');});
  }else{
    startGuest(myName,rCode,true);
  }
}

function sendGuest(obj){
  if(hConn&&hConn.open){try{hConn.send(obj);return true;}catch(e){}}
  toast('جاري إعادة الاتصال بالمضيف...');
  startGuest(myName,rCode,true);
  return false;
}
function bcast(obj){
  if(!isHost)return;
  var ks=Object.keys(gConns);
  for(var i=0;i<ks.length;i++){var c=gConns[ks[i]];if(c&&c.open){try{c.send(obj);}catch(e){}}}
}
function bcastState(){saveS();bcast({type:'state',st:st});}

function onHostMsg(m){
  if(!m)return;
  if(m.type==='pong'){pongAt=Date.now();return;}
  if(m.type==='reclaimed'){myId=m.id;if(m.color)myCol=m.color;saveS();return;}
  if(m.type==='state'){
    pongAt=Date.now();netOk=true;setConnPill('ok','متصل');
    st=m.st;saveS();
    if(st.status==='playing')placedIds=[];
    if(st.status==='lobby'){enterLobby();}
    else{showScr('screen-game');renderGame();checkTurn();}
  }
  else if(m.type==='reveal'){waitClaim=true;showReveal(m.card);}
  else if(m.type==='toast'){toast(m.text);}
  else if(m.type==='trade'){sfxTrade();toast(m.text);}
  else if(m.type==='error'){toast(m.text);killPeer(false);clearS();showScr('screen-setup');setHidden($('setup-st'),true);$('btn-submit').disabled=false;}
}

function onGuestMsg(conn,m){
  if(!isHost||!m)return;
  if(m.type==='ping'){try{conn.send({type:'pong'});}catch(e){}return;}
  if(m.type==='join'){
    var ex=findP(m.id);
    if(ex&&ex.id===myId)ex=null;
    if(!ex)ex=findGuestByName(m.name);
    if(!ex){
      if(st.status!=='lobby'){
        try{conn.send({type:'error',text:'اللعبة بدأت — أدخل اسمك السابق للرجوع'});}catch(e){}
        return;
      }
      if(st.players.length>=6){
        try{conn.send({type:'error',text:'الغرفة ممتلئة (6 لاعبين)'});}catch(e){}
        return;
      }
      var used={},i,col=m.color;
      for(i=0;i<st.players.length;i++)used[st.players[i].color]=true;
      if(used[col]){for(i=0;i<COLORS.length;i++){if(!used[COLORS[i].id]){col=COLORS[i].id;break;}}}
      ex={id:m.id,name:m.name,color:col,cards:[],mission:'',eliminated:false};
      st.players.push(ex);
    }else if(ex.id!==m.id){
      try{conn.send({type:'reclaimed',id:ex.id,color:ex.color});}catch(e){}
    }
    gConns[ex.id]=conn;
    bcastState();
    if(st.status==='lobby')renderLobby();else renderGame();
    return;
  }
  var act=curP();
  if(m.type==='conq'&&act&&act.id===m.id)doConq(m.id);
  else if(m.type==='draw'&&act&&act.id===m.id){var c=doDraw(act.id);if(c){try{conn.send({type:'reveal',card:c});}catch(e){}}}
  else if((m.type==='claimEnd'||m.type==='endNo')&&act&&act.id===m.id)doEnd();
  else if(m.type==='trade')doTrade(m.id,m.ids);
  else if(m.type==='elim')doProposeElim(m.kid,m.tid);
  else if(m.type==='vote')doVote(m.id,m.yes);
}

function renderQR(){
  var q=$('qr-box');if(!q)return;q.innerHTML='';
  var url=roomURL();
  ensureQR(function(ok){
    q.innerHTML='';
    if(ok){try{new window.QRCode(q,{text:url,width:152,height:152,colorDark:'#0b1118',colorLight:'#ffffff'});return;}catch(e){}}
    q.innerHTML='<div style="color:#0b1118;font-weight:900;font-size:1.6rem;direction:ltr">'+esc(rCode)+'</div>';
  });
}
function enterLobby(){
  showScr('screen-lobby');$('lobby-code').textContent=rCode;
  setConnPill(netOk?'ok':'off',isHost?(netOk?'متصل':'جاري الربط...'):(netOk?'متصل':'إعادة اتصال...'));
  renderQR();renderLobby();
}
function moveP(i,d){
  if(!isHost)return;var t=i+d;if(t<0||t>=st.players.length)return;
  sfxClick();
  var tmp=st.players[i];st.players[i]=st.players[t];st.players[t]=tmp;
  bcastState();renderLobby();
}
function renderLobby(){
  var ls=st.players||[],h='',i,p;$('lobby-cnt').textContent=ls.length;
  for(i=0;i<ls.length;i++){
    p=ls[i];
    h+='<div class="p-row'+(p.id===myId?' me':'')+'"><div style="display:flex;align-items:center;gap:8px;min-width:0"><span class="ord-b">'+(i+1)+'</span><span class="dot'+(p.color==='white'?' w':'')+'" style="background:'+getCol(p.color).hex+'"></span><span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap">'+esc(p.name)+'</span></div>'+(isHost?'<div class="re-btns"><button type="button" class="re-btn" data-up="'+i+'"'+(i===0?' disabled':'')+'>▲</button><button type="button" class="re-btn" data-dn="'+i+'"'+(i===ls.length-1?' disabled':'')+'>▼</button></div>':'<span class="pill">'+getCol(p.color).name+'</span>')+'</div>';
  }
  var box=$('lobby-list');box.innerHTML=h;
  if(isHost){
    var ups=box.querySelectorAll('[data-up]'),dns=box.querySelectorAll('[data-dn]');
    for(i=0;i<ups.length;i++)(function(b){b.addEventListener('click',function(){moveP(Number(b.getAttribute('data-up')),-1);});})(ups[i]);
    for(i=0;i<dns.length;i++)(function(b){b.addEventListener('click',function(){moveP(Number(b.getAttribute('data-dn')),1);});})(dns[i]);
  }
  setHidden($('deal-opt-box'),!isHost);
  if($('chk-deal'))$('chk-deal').checked=Boolean(st.useDeal);
  setHidden($('btn-start'),!isHost);setHidden($('wait-box'),isHost);
}

function startGame(){
  if(!isHost||!st.players.length)return;
  var ms=genMissions(st.players),i,n=st.players.length;
  var useDeal=$('chk-deal')?$('chk-deal').checked:Boolean(st.useDeal);
  st.useDeal=useDeal;
  for(i=0;i<n;i++){st.players[i].cards=[];st.players[i].mission=ms[i];st.players[i].eliminated=false;}
  st.discard=[];st.turn=0;st.conq=false;st.drawn=false;st.vote=null;
  lastTid='';selIds=[];placedIds=[];
  if(useDeal){
    var td=buildTerrDeck();
    for(i=0;i<td.length;i++)st.players[i%n].cards.push(td[i]);
    st.deck=[];
    st.status='setup_deal';
    sfxShuffle();
    bcastState();showScr('screen-game');renderGame();
  }else{
    st.deck=buildDeck();
    st.status='playing';
    sfxShuffle();
    bcastState();showScr('screen-game');renderGame();checkTurn();
  }
}
function finishDealAndPlay(){
  if(!isHost||st.status!=='setup_deal')return;
  for(var i=0;i<st.players.length;i++)st.players[i].cards=[];
  st.deck=buildDeck();st.discard=[];st.turn=0;st.conq=false;st.drawn=false;st.vote=null;st.status='playing';
  selIds=[];placedIds=[];lastTid='';
  sfxShuffle();
  bcastState();renderGame();checkTurn();
}

function doConq(pid){var p=findP(pid);if(!p||p.cards.length>=5||st.drawn||st.status!=='playing')return;st.conq=true;bcastState();renderGame();}
function doDraw(pid){
  if(st.status!=='playing'||!st.conq||st.drawn)return null;
  var p=findP(pid);if(!p||p.cards.length>=5)return null;
  if(!st.deck.length){if(st.discard.length){st.deck=shuf(st.discard);st.discard=[];}else{toast('الكومة فارغة');return null;}}
  var c=st.deck.pop();p.cards.push(c);st.drawn=true;bcastState();renderGame();return c;
}
function doTrade(pid,ids){
  if(st.status!=='playing')return;
  var p=findP(pid);if(!p||!ids||ids.length!==3)return;
  var ch=[],i,j,found,keep=[];
  for(i=0;i<ids.length;i++){found=null;for(j=0;j<p.cards.length;j++){if(p.cards[j].id===ids[i]){found=p.cards[j];break;}}if(found)ch.push(found);}
  var v=setVal(ch);if(!v)return;
  for(i=0;i<p.cards.length;i++){if(ids.indexOf(p.cards[i].id)===-1)keep.push(p.cards[i]);}
  p.cards=keep;for(i=0;i<ch.length;i++)st.discard.push(ch[i]);
  var m='بدّل '+p.name+' بطاقاته (+'+v+' جندي)';
  bcastState();bcast({type:'trade',text:m});renderGame();sfxTrade();toast(m);
}
function doEnd(){if(st.status!=='playing')return;var a=curP();if(a&&a.cards.length>=5){toast('معك 5+ بطاقات — التبديل إجباري');return;}nextAlive();bcastState();renderGame();checkTurn();}
function doProposeElim(kid,tid){
  if(st.vote||st.status!=='playing')return;var k=findP(kid),t=findP(tid);if(!k||!t||k.eliminated||t.eliminated||k.id===t.id)return;
  var al=alivePs(),vs=[],vmap={},i;for(i=0;i<al.length;i++)vs.push(al[i].id);vmap[kid]=true;
  st.vote={kid:k.id,kname:k.name,tid:t.id,tname:t.name,voters:vs,votes:vmap};
  checkVote();bcastState();renderGame();
}
function doVote(vid,yes){
  if(!st.vote)return;
  if(!yes){var tn=st.vote.tname;st.vote=null;bcastState();bcast({type:'toast',text:'تم رفض إقصاء '+tn});toast('تم رفض إقصاء '+tn);renderGame();return;}
  st.vote.votes[vid]=true;checkVote();bcastState();renderGame();
}
function checkVote(){
  var v=st.vote;if(!v)return;
  for(var i=0;i<v.voters.length;i++){if(v.votes[v.voters[i]]!==true)return;}
  var k=findP(v.kid),t=findP(v.tid),tr=0;
  if(k&&t){
    tr=t.cards.length;if(tr){for(var j=0;j<t.cards.length;j++)k.cards.push(t.cards[j]);t.cards=[];}
    t.eliminated=true;var a=curP();if(a&&a.id===t.id)nextAlive();
    var msg=tr?'تم إقصاء '+t.name+' وانتقلت '+tr+' بطاقة إلى '+k.name:'تم إقصاء '+t.name;
    bcast({type:'toast',text:msg});toast(msg);
  }
  st.vote=null;
}
function checkTurn(){if(st.status!=='playing')return;var a=curP();if(!a)return;if(a.id!==lastTid){lastTid=a.id;if(a.id===myId){sfxTurn();toast('دورك الآن');}}}

function cardHTML(c){
  if(c.icon==='wild')return '<div class="rc-ck">'+ICONS.check+'</div><div class="rc-t">جوكر</div><div class="rc-ws">'+unitSVG('wild')+'</div>';
  var col=CCOL[c.continent]||'#72964a',p=CSIL[c.continent]||CSIL.as,pin=PINS[c.id]||[52,50];
  return '<div class="rc-ck">'+ICONS.check+'</div><div class="rc-t">'+esc(c.name)+'</div><div class="rc-m"><svg viewBox="0 0 104 100" xmlns="http://www.w3.org/2000/svg"><g fill="'+col+'" stroke="#14100b" stroke-width="3.2" stroke-linejoin="round">'+p+'</g><circle cx="'+pin[0]+'" cy="'+pin[1]+'" r="8" fill="rgba(255,245,214,0.45)"/><circle cx="'+pin[0]+'" cy="'+pin[1]+'" r="4" fill="#fff7e2" stroke="#851512" stroke-width="2"/></svg></div><div class="rc-u"><div class="rc-us">'+unitSVG(c.icon,'#181410')+'</div><div class="rc-ul">'+ILBL[c.icon]+'</div></div>';
}

function renderToggles(){
  var bc=$('btn-toggle-cards'),bm=$('btn-toggle-mission');
  if(bc)bc.innerHTML='<span class="ic ic-xs">'+(hideCards?ICONS.eye:ICONS.eyeOff)+'</span><span>'+(hideCards?'إظهار':'إخفاء')+'</span>';
  if(bm)bm.innerHTML='<span class="ic ic-xs">'+(hideMission?ICONS.eye:ICONS.eyeOff)+'</span><span>'+(hideMission?'إظهار':'إخفاء')+'</span>';
  setHidden($('cards-body'),hideCards);
  setHidden($('cards-hidden-box'),!hideCards);
  setHidden($('mission-tx'),hideMission);
  setHidden($('mission-hidden-tx'),!hideMission);
}

function renderGame(){
  var isDeal=st.status==='setup_deal';
  var a=curP(),me=findP(myId)||{cards:[],mission:'',eliminated:false};
  var mine=!isDeal&&Boolean(a&&a.id===myId&&!me.eliminated),must=mine&&me.cards.length>=5;
  $('stat-room').textContent=rCode;
  setConnPill(netOk?'ok':'off',netOk?'متصل':'إعادة اتصال...');

  var sh='',i,p;
  for(i=0;i<st.players.length;i++){
    p=st.players[i];
    sh+='<div class="chip'+(!isDeal&&i===st.turn&&!p.eliminated?' act':'')+(p.eliminated?' out':'')+'"><span class="dot'+(p.color==='white'?' w':'')+'" style="background:'+getCol(p.color).hex+'"></span><span>'+esc(p.name)+'</span>'+(p.eliminated?'<span class="out-t">خارج</span>':'<span class="cnt'+(!isDeal&&p.cards.length>=5?' warn':'')+'"><span class="ic ic-sm" style="width:13px;height:13px">'+ICONS.cardMini+'</span>'+p.cards.length+'</span>')+'</div>';
  }
  $('strip').innerHTML=sh;

  var dst=$('deck-st');
  if(isDeal){
    dst.className='deck-st';dst.textContent='توزيع المناطق';
    setHidden($('deck-wrap-el'),true);
    setHidden($('deck-ctrl-play'),true);
    setHidden($('deck-ctrl-deal'),false);
    setHidden($('btn-finish-deal'),!isHost);
    setHidden($('deal-wait-tx'),isHost);
  }else{
    setHidden($('deck-wrap-el'),false);
    setHidden($('deck-ctrl-play'),false);
    setHidden($('deck-ctrl-deal'),true);
    var db=$('btn-draw');if(!db.innerHTML)db.innerHTML=cardBackSVG('deck');
    var dl=st.deck.length;setHidden($('dl3'),dl<3);setHidden($('dl2'),dl<2);
    db.disabled=!(mine&&!must&&st.conq&&!st.drawn&&dl>0);
    var bc=$('btn-conq'),be=$('btn-end-no');
    if(me.eliminated){dst.className='deck-st wait';dst.textContent='أُقصيت من اللعبة';setHidden(bc,true);setHidden(be,true);}
    else if(must){dst.className='deck-st warn';dst.textContent='تبديل إجباري (5+ بطاقات)';setHidden(bc,true);setHidden(be,true);}
    else if(mine){if(st.conq){dst.className='deck-st';dst.textContent='اسحب بطاقة';setHidden(bc,true);setHidden(be,false);}else{dst.className='deck-st';dst.textContent='دورك';setHidden(bc,false);setHidden(be,false);}}
    else{dst.className='deck-st wait';dst.textContent='دور '+(a?a.name:'—');setHidden(bc,true);setHidden(be,true);}
    $('btn-elim').disabled=me.eliminated;
  }
  renderHand();renderVote();
}

function renderHand(){
  var isDeal=st.status==='setup_deal';
  var me=findP(myId)||{cards:[],mission:''},h=me.cards||[],i,j,ic;
  $('hand-cnt').textContent=h.length;$('mission-tx').textContent=me.mission||'—';
  renderToggles();

  setHidden($('tally'),isDeal);
  if(!isDeal){
    var cnt={infantry:0,cavalry:0,artillery:0,wild:0};
    for(i=0;i<h.length;i++)cnt[h[i].icon]=(cnt[h[i].icon]||0)+1;
    var ks=['infantry','cavalry','artillery','wild'],th='';
    for(i=0;i<ks.length;i++){ic=ks[i];th+='<div class="t-it'+(cnt[ic]>0?' on':'')+'"><span class="u-m">'+(ic==='wild'?'<svg viewBox="0 0 24 24" fill="'+(cnt[ic]>0?'#f7d77f':'#7b8c98')+'"><polygon points="12 2 15 9 22 9.5 16.5 14 18.2 21 12 17.2 5.8 21 7.5 14 2 9.5 9 9"/></svg>':unitSVG(ic,cnt[ic]>0?'#f7d77f':'#7b8c98'))+'</span><span>'+cnt[ic]+'</span></div>';}
    $('tally').innerHTML=th;
    var bs=bestSet(h),sb=$('smart-bar'),stx=$('smart-tx'),ba=$('btn-auto');
    if(bs){
      var bc=[];for(i=0;i<3;i++)for(j=0;j<h.length;j++){if(h[j].id===bs[i])bc.push(h[j]);}
      var val=setVal(bc);sb.className='s-bar '+(h.length>=5?'f':'r');setHidden(sb,false);
      stx.textContent=(h.length>=5?'تبديل إجباري':'مجموعة جاهزة')+' (+'+val+')';setHidden(ba,false);
    }else{setHidden(sb,true);setHidden(ba,true);}
  }else{
    setHidden($('smart-bar'),true);
    setHidden($('btn-auto'),true);
  }

  var nsel=[];for(i=0;i<selIds.length;i++)for(j=0;j<h.length;j++){if(h[j].id===selIds[i]){nsel.push(selIds[i]);break;}}
  selIds=nsel;

  var g=$('cards-grid');g.innerHTML='';
  if(!h.length){g.innerHTML='<div class="muted tc" style="grid-column:1/-1;padding:12px 4px;border:1px dashed rgba(148,171,190,0.22);border-radius:10px">لا توجد بطاقات</div>';}
  else{
    for(i=0;i<h.length;i++)(function(c,idx){
      var isPlaced=isDeal&&placedIds.indexOf(c.id)!==-1;
      var isSel=!isDeal&&selIds.indexOf(c.id)!==-1;
      var d=document.createElement('div');
      d.className='rc'+(c.icon==='wild'?' wild':'')+(isSel?' sel':'')+(isPlaced?' placed':'');
      d.style.animationDelay=Math.min(idx*0.03,0.3)+'s';
      d.innerHTML=cardHTML(c);
      d.addEventListener('click',function(){
        sfxClick();
        if(isDeal){
          var px=placedIds.indexOf(c.id);
          if(px!==-1)placedIds.splice(px,1);else placedIds.push(c.id);
          renderHand();return;
        }
        var ix=selIds.indexOf(c.id);
        if(ix!==-1)selIds.splice(ix,1);
        else{if(selIds.length>=3){toast('3 بطاقات فقط');return;}selIds.push(c.id);}
        renderHand();
      });
      g.appendChild(d);
    })(h[i],i);
  }

  var tb=$('trade-bar'),bt=$('btn-trade');
  if(!isDeal&&selIds.length>0){
    setHidden(tb,false);var ch=[];for(i=0;i<selIds.length;i++)for(j=0;j<h.length;j++){if(h[j].id===selIds[i])ch.push(h[j]);}
    var tv=setVal(ch);bt.disabled=!tv;bt.textContent=tv?'تبديل (+'+tv+')':(ch.length<3?'اختر '+(3-ch.length):'غير متطابقة');
  }else{setHidden(tb,true);}
}

function renderVote(){
  var ov=$('ov-vote'),v=st.vote;if(!v){setHidden(ov,true);return;}setHidden(ov,false);
  $('vote-desc').textContent=v.kname+' أقصى '+v.tname+' — هل توافق؟';
  var y=0,i;for(i=0;i<v.voters.length;i++){if(v.votes[v.voters[i]]===true)y++;}
  $('vote-prog').textContent='الموافقة: '+y+' / '+v.voters.length;
  setHidden($('vote-acts'),v.votes[myId]===true||v.voters.indexOf(myId)===-1);
}

function showReveal(c){
  var ov=$('ov-reveal'),stEl=$('rev-stage'),bx=$('rev-box'),bk=$('rev-back'),fr=$('rev-front'),cl=$('btn-claim');
  bk.innerHTML=cardBackSVG('rev');
  fr.innerHTML='<div class="rc'+(c.icon==='wild'?' wild':'')+'">'+cardHTML(c)+'</div>';
  bx.classList.remove('flipped');
  setHidden(cl,true);
  setHidden(ov,false);
  if(stEl){stEl.style.animation='none';void stEl.offsetWidth;stEl.style.animation='';}
  void bx.offsetWidth;
  sfxFlip();
  setTimeout(function(){bx.classList.add('flipped');},240);
  setTimeout(function(){setHidden(cl,false);},820);
}

function openElim(){
  var ts=[],i,p;for(i=0;i<st.players.length;i++){p=st.players[i];if(!p.eliminated&&p.id!==myId)ts.push(p);}
  if(!ts.length){toast('تحتاج لاعبين على الأقل للإقصاء');return;}
  var el=$('elim-list'),h='';
  for(i=0;i<ts.length;i++){p=ts[i];h+='<button type="button" class="e-it" data-eid="'+esc(p.id)+'"><span style="display:flex;align-items:center;gap:8px"><span class="dot'+(p.color==='white'?' w':'')+'" style="background:'+getCol(p.color).hex+'"></span><span>'+esc(p.name)+'</span></span><span class="cnt"><span class="ic ic-sm" style="width:13px;height:13px">'+ICONS.cardMini+'</span>'+p.cards.length+'</span></button>';}
  el.innerHTML=h;
  var bs=el.querySelectorAll('[data-eid]');
  for(i=0;i<bs.length;i++)(function(b){b.addEventListener('click',function(){sfxClick();var tid=b.getAttribute('data-eid');setHidden($('ov-elim'),true);if(isHost)doProposeElim(myId,tid);else sendGuest({type:'elim',kid:myId,tid:tid});});})(bs[i]);
  setHidden($('ov-elim'),false);
}

document.addEventListener('visibilitychange',function(){
  if(document.visibilityState==='visible'&&activeRoom){
    requestWakeLock();
    if(isHost){
      if(!peer||peer.destroyed){connectHostPeer(true);}
      else if(peer.disconnected){try{peer.reconnect();}catch(e){connectHostPeer(true);}}
      else{bcastState();}
    }else{
      if(!hConn||!hConn.open){startGuest(myName,rCode,true);}
      else{try{hConn.send({type:'ping'});}catch(e){startGuest(myName,rCode,true);}}
    }
  }
});
window.addEventListener('online',function(){
  if(!activeRoom)return;
  if(isHost){if(!peer||peer.destroyed||peer.disconnected)connectHostPeer(true);}
  else{if(!hConn||!hConn.open)startGuest(myName,rCode,true);}
});

function on(id,fn){var e=$(id);if(e)e.addEventListener('click',fn);}
$('sound-ic').innerHTML=ICONS.soundOn;
on('btn-resume',resumeSession);
on('btn-go-host',function(){sfxClick();openSetup('host');});
on('btn-go-join',function(){sfxClick();openSetup('join');});
on('btn-setup-back',function(){sfxClick();showScr('screen-home');});
on('btn-submit',submitSetup);
$('in-code').addEventListener('keydown',function(e){if(e.key==='Enter')submitSetup();});
$('in-name').addEventListener('keydown',function(e){if(e.key==='Enter'&&mode==='host')submitSetup();});
on('btn-lobby-leave',function(){sfxClick();killPeer(false);clearS();showScr('screen-home');});
on('btn-copy-link',function(){sfxClick();copyTxt(roomURL(),'تم نسخ الرابط');});
on('btn-copy-code',function(){sfxClick();copyTxt(rCode,'تم نسخ الرقم');});
on('btn-start',function(){sfxClick();startGame();});
on('btn-finish-deal',function(){sfxClick();finishDealAndPlay();});
on('game-conn-pill',function(){if(!netOk)forceReconnect();});
on('btn-sound',function(){snd=!snd;$('sound-ic').innerHTML=snd?ICONS.soundOn:ICONS.soundOff;if(snd)sfxClick();});
on('btn-menu',function(){sfxClick();setHidden($('ov-menu'),false);});
on('btn-close-menu',function(){sfxClick();setHidden($('ov-menu'),true);});
on('btn-close-elim',function(){sfxClick();setHidden($('ov-elim'),true);});
on('btn-toggle-cards',function(){sfxClick();hideCards=!hideCards;renderToggles();});
on('btn-toggle-mission',function(){sfxClick();hideMission=!hideMission;renderToggles();});
on('btn-conq',function(){sfxClick();var a=curP();if(!a||a.id!==myId)return;if(a.cards.length>=5){toast('التبديل إجباري أولاً');return;}if(isHost)doConq(myId);else sendGuest({type:'conq',id:myId});});
on('btn-draw',function(){var a=curP();if(!a||a.id!==myId)return;if(a.cards.length>=5){toast('التبديل إجباري أولاً');return;}if(!st.conq||st.drawn)return;if(isHost){var c=doDraw(myId);if(c){waitClaim=true;showReveal(c);}}else sendGuest({type:'draw',id:myId});});
on('btn-end-no',function(){sfxClick();var a=curP();if(!a||a.id!==myId)return;if(a.cards.length>=5){toast('التبديل إجباري أولاً');return;}if(isHost)doEnd();else sendGuest({type:'endNo',id:myId});});
on('btn-elim',function(){sfxClick();openElim();});
on('btn-auto',function(){sfxClick();var me=findP(myId),b=me?bestSet(me.cards):null;if(b){selIds=b;renderHand();}});
on('btn-trade',function(){if(selIds.length!==3)return;var cp=selIds.slice();if(isHost){selIds=[];doTrade(myId,cp);renderHand();}else{if(sendGuest({type:'trade',id:myId,ids:cp})){selIds=[];renderHand();}}});
on('btn-clear',function(){sfxClick();selIds=[];renderHand();});
on('btn-claim',function(){sfxClick();if(waitClaim){if(isHost){waitClaim=false;setHidden($('ov-reveal'),true);doEnd();}else{if(sendGuest({type:'claimEnd',id:myId})){waitClaim=false;setHidden($('ov-reveal'),true);}}}else{setHidden($('ov-reveal'),true);renderGame();}});
on('btn-vy',function(){sfxClick();if(isHost)doVote(myId,true);else sendGuest({type:'vote',id:myId,yes:true});});
on('btn-vn',function(){sfxClick();if(isHost)doVote(myId,false);else sendGuest({type:'vote',id:myId,yes:false});});
on('btn-m-copy',function(){sfxClick();setHidden($('ov-menu'),true);copyTxt(roomURL(),'تم نسخ الرابط');});
on('btn-m-reconn',function(){sfxClick();setHidden($('ov-menu'),true);forceReconnect();});
on('btn-m-reset',function(){sfxClick();setHidden($('ov-menu'),true);if(isHost)startGame();else toast('للمضيف فقط');});
on('btn-m-exit',function(){sfxClick();waitClaim=false;setHidden($('ov-menu'),true);setHidden($('ov-reveal'),true);setHidden($('ov-elim'),true);setHidden($('ov-vote'),true);killPeer(false);clearS();showScr('screen-home');});
if($('chk-deal'))$('chk-deal').addEventListener('change',function(){sfxClick();st.useDeal=$('chk-deal').checked;saveS();});

refreshResumeBtn();
var rm=getQuery('room').replace(/\D/g,'').slice(0,4);
if(rm){openSetup('join');$('in-code').value=rm;}
})();
