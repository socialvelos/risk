(function(){
function showErr(m){
  var c=document.getElementById('toasts');if(!c)return;
  var e=document.createElement('div');e.className='toast err';e.textContent=m;c.appendChild(e);
  setTimeout(function(){if(e.parentNode)e.parentNode.removeChild(e);},4500);
}
window.onerror=function(m,u,l){showErr('خطأ: '+m+' ('+l+')');};

var PREFIX='risk-sv-';
var SKEY='risk_sv_v6';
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
function esc(s){return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;');}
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

function cardBackSVG(){
  return '<svg viewBox="0 0 180 260" xmlns="http://www.w3.org/2000/svg">'
    +'<defs>'
    +'<linearGradient id="cbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#1b293b"/><stop offset="55%" stop-color="#111b27"/><stop offset="100%" stop-color="#090f17"/></linearGradient>'
    +'<linearGradient id="cgold" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#f8dc8c"/><stop offset="50%" stop-color="#cfa03e"/><stop offset="100%" stop-color="#8c6419"/></linearGradient>'
    +'<linearGradient id="cbdg" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#1d2c3f"/><stop offset="100%" stop-color="#0b121c"/></linearGradient>'
    +'</defs>'
    +'<rect width="180" height="260" fill="url(#cbg)"/>'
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
    +'<rect x="9" y="9" width="162" height="242" rx="10" fill="none" stroke="url(#cgold)" stroke-width="1.8" opacity="0.82"/>'
    +'<rect x="15" y="15" width="150" height="230" rx="6" fill="none" stroke="rgba(247,215,127,0.28)" stroke-width="1"/>'
    +'<g transform="translate(146,32)" stroke="#e6bc5c" fill="none" opacity="0.72">'
    +'<circle r="13" stroke-width="1.1"/><line x1="0" y1="-16" x2="0" y2="16" stroke-width="1"/><line x1="-16" y1="0" x2="16" y2="0" stroke-width="1"/>'
    +'<polygon points="0,-12 2.8,0 0,2.8 -2.8,0" fill="#e6bc5c" stroke="none"/>'
    +'</g>'
    +'<g transform="translate(90,130) rotate(-90)">'
    +'<rect x="-92" y="-32" width="184" height="64" rx="11" fill="url(#cbdg)" stroke="url(#cgold)" stroke-width="2.4"/>'
    +'<rect x="-86" y="-26" width="172" height="52" rx="7" fill="none" stroke="rgba(247,215,127,0.26)" stroke-width="1"/>'
    +'<rect x="-62" y="-32" width="124" height="3.2" rx="1.5" fill="#c92a2a"/>'
    +'<rect x="-62" y="28.8" width="124" height="3.2" rx="1.5" fill="#c92a2a"/>'
    +'<text x="0" y="16" text-anchor="middle" font-family="Cairo,Tahoma,sans-serif" font-size="46" font-weight="900" fill="url(#cgold)">ريسك</text>'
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
function sfxClick(){try{tone(420,0.045,'triangle',0.055,0,320);}catch(e){}}
function sfxFlip(){try{noiseBurst(0.11,0.08,0,1600);tone(360,0.08,'sine',0.08,0.04,520);noiseBurst(0.09,0.06,0.22,2200);tone(587,0.14,'triangle',0.1,0.24);tone(880,0.2,'triangle',0.1,0.34);vib(25);}catch(e){}}
function sfxTrade(){try{var fs=[440,554,659,880,1108];for(var i=0;i<fs.length;i++)tone(fs[i],0.2,'triangle',0.1,i*0.065);vib([35,30,45]);}catch(e){}}
function sfxTurn(){try{tone(523,0.12,'triangle',0.09,0);tone(784,0.18,'triangle',0.1,0.11);vib([55,35,55]);}catch(e){}}
function sfxShuffle(){try{for(var i=0;i<4;i++){noiseBurst(0.06,0.06,i*0.075,1400+i*180);tone(280+i*45,0.04,'sine',0.04,i*0.075);}}catch(e){}}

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
function clearS(){try{localStorage.removeItem(SKEY);}catch(e){}refreshResumeBtn();}
function refreshResumeBtn(){
  var sv=loadS(),btn=$('btn-resume'),rc=$('resume-code');
  if(!btn)return;
  if(sv&&sv.rCode){if(rc)rc.textContent=sv.rCode;setHidden(btn,false);}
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
function findPByName(nm){
  var n=normName(nm);if(!n)return null;
  for(var i=0;i<st.players.length;i++){if(normName(st.players[i].name)===n)return st.players[i];}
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
  var gp=$('game-conn-pill');if(gp){gp.className=cls+' conn
