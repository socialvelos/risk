(function(){
function showErr(m){
  var c=document.getElementById('toasts');if(!c)return;
  var e=document.createElement('div');e.className='toast err';e.textContent=m;c.appendChild(e);
  setTimeout(function(){if(e.parentNode)e.parentNode.removeChild(e);},4500);
}
window.onerror=function(m,u,l){showErr('خطأ: '+m+' ('+l+')');};

var PREFIX='risk-sv-';
var SKEY='risk_sv_v4';
var ICONS={
  cardMini:'<svg viewBox="0 0 16 20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><rect x="2.5" y="2" width="11" height="16" rx="2"/><line x1="5.5" y1="7" x2="10.5" y2="7"/></svg>',
  soundOn:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M18.8 5.5a9.5 9.5 0 0 1 0 13"/></svg>',
  soundOff:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><line x1="22" y1="9" x2="16" y2="15"/><line x1="16" y1="9" x2="22" y2="15"/></svg>',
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
  return '<svg viewBox="0 0 180 260" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="cbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#f2e5c2"/><stop offset="100%" stop-color="#d2ba87"/></linearGradient></defs><rect width="180" height="260" fill="url(#cbg)"/><g fill="rgba(120,90,40,0.16)"><path d="M18,32 L64,22 L80,58 L44,86 L16,66 Z"/><path d="M110,44 L158,34 L164,88 L122,94 Z"/><path d="M22,172 L78,162 L92,216 L46,232 L18,208 Z"/><path d="M108,160 L158,150 L162,214 L118,228 Z"/></g><g transform="translate(148,28)" stroke="#6a512a" fill="none" opacity="0.72"><circle r="14" stroke-width="1.3"/><line x1="0" y1="-17" x2="0" y2="17" stroke-width="1.1"/><line x1="-17" y1="0" x2="17" y2="0" stroke-width="1.1"/><polygon points="0,-13 3,0 0,3 -3,0" fill="#6a512a" stroke="none"/></g><g transform="translate(90,130) rotate(-90)"><rect x="-102" y="-34" width="204" height="68" rx="10" fill="#b8231f" stroke="#fff" stroke-width="4.5"/><text x="0" y="18" text-anchor="middle" font-family="Cairo,Tahoma,sans-serif" font-size="52" font-weight="900" fill="#fff">ريسك</text></g></svg>';
}
function unitInner(t,f){
  if(t==='infantry')return '<g fill="'+f+'"><path d="M28 8c-6 0-10.5 3.6-10.8 8.2h21.6C38.5 11.6 34 8 28 8z"/><rect x="14" y="15.5" width="28" height="3.2" rx="1.6" opacity="0.9"/><circle cx="28" cy="23.5" r="5.2"/><path d="M18 33c0-3.2 4.3-5.2 10-5.2s10 2 10 5.2v6.5h-5.2v10.5h-9.6V39.5H18V33z"/><rect x="43.5" y="13" width="3.4" height="37" rx="1.2"/><polygon points="45.2,3 48.2,13.5 42.2,13.5"/><rect x="41.5" y="34" width="7.2" height="2.6" rx="1"/><rect x="12" y="49.5" width="40" height="4" rx="2" opacity="0.85"/></g>';
  if(t==='cavalry')return '<g fill="'+f+'"><circle cx="29" cy="11" r="4"/><path d="M23 9.5c2-4 10-4 12 0z"/><path d="M24 16h10l2.5 9h-14z"/><line x1="34" y1="18" x2="50" y2="7" stroke="'+f+'" stroke-width="2.6" stroke-linecap="round"/><path d="M48 16c-3 0-6 1.5-7.8 4l-3.6 5.2-12.6 2.2c-6 1-10.2 5.4-10.2 10.6v2.2L9 48.5h4.6l4.6-6.5h12.2l2.6 6.5h4.8l-1.8-9.8c3.6-2 6-5.5 6.8-9.8l1.6-4.2 5.6-2c1.4-.5 2-2 1.4-3.3l-1-2.2c-.6-1.1-1.6-1.2-2.4-1.2z"/><rect x="8" y="49.5" width="48" height="4" rx="2" opacity="0.85"/></g>';
  return '<g fill="'+f+'"><path d="M10 21.5 50 11c2.2-.6 4.4.6 5 2.8.6 2.1-.6 4.2-2.7 4.8L13 30c-2.8.8-5.6-.8-6.3-3.5-.7-2.4.7-4.5 3.3-5z"/><circle cx="8" cy="26.5" r="3.4"/><path d="M16 32l24 14.5-2.6 3.5-25-15z" opacity="0.9"/><circle cx="29" cy="36" r="11.5" fill="none" stroke="'+f+'" stroke-width="4.2"/><circle cx="29" cy="36" r="3.2"/><g stroke="'+f+'" stroke-width="2"><line x1="29" y1="24.5" x2="29" y2="47.5"/><line x1="17.5" y1="36" x2="40.5" y2="36"/></g><circle cx="50" cy="46.5" r="3"/><circle cx="56" cy="46.5" r="3"/><rect x="8" y="49.5" width="50" height="4" rx="2" opacity="0.85"/></g>';
}
function unitSVG(t,f){
  if(t==='wild')return '<svg viewBox="0 0 112 80" xmlns="http://www.w3.org/2000/svg"><g fill="#8c1f1c"><polygon points="56,2 59,9 66,9 60.5,13.5 62.5,20 56,16 49.5,20 51.5,13.5 46,9 53,9"/></g><g transform="translate(2,26) scale(0.58)">'+unitInner('infantry','#1b4f6b')+'</g><g transform="translate(36,20) scale(0.62)">'+unitInner('cavalry','#7a4f10')+'</g><g transform="translate(72,26) scale(0.58)">'+unitInner('artillery','#8a1b19')+'</g><rect x="10" y="66" width="92" height="4" rx="2" fill="#181410" opacity="0.85"/></svg>';
  return '<svg viewBox="0 0 64 56" xmlns="http://www.w3.org/2000/svg">'+unitInner(t,f||'#181410')+'</svg>';
}

var snd=true,actx=null;
function ensureAC(){if(!snd)return null;try{if(!actx){var AC=window.AudioContext||window.webkitAudioContext;if(AC)actx=new AC();}if(actx&&actx.state==='suspended')actx.resume();}catch(e){}return actx;}
function tone(f,d,tp,v,dl){var c=ensureAC();if(!c)return;try{var t=c.currentTime+(dl||0),o=c.createOscillator(),g=c.createGain();o.type=tp||'triangle';o.frequency.setValueAtTime(f,t);g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(v||0.1,t+0.015);g.gain.exponentialRampToValueAtTime(0.0001,t+d);o.connect(g);g.connect(c.destination);o.start(t);o.stop(t+d+0.02);}catch(e){}}
function vib(p){try{if(navigator&&navigator.vibrate)navigator.vibrate(p);}catch(e){}}
function sfxFlip(){tone(320,0.07,'sine',0.09,0);tone(560,0.1,'triangle',0.11,0.12);tone(780,0.16,'triangle',0.11,0.28);}
function sfxTrade(){var fs=[523,659,784,1046];for(var i=0;i<fs.length;i++)tone(fs[i],0.18,'triangle',0.11,i*0.07);}
function sfxTurn(){tone(587,0.12,'sine',0.09,0);tone(880,0.16,'sine',0.1,0.11);vib([60,40,60]);}

function buildDeck(){
  var d=[],i;
  for(i=0;i<TERR.length;i++)d.push({id:TERR[i][0],name:TERR[i][1],continent:TERR[i][2],icon:TERR[i][3]});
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
var peer=null,hConn=null,gConns={},hbTm=null,netOk=false;
var selIds=[],lastTid='',waitClaim=false;
var st={status:'lobby',players:[],deck:[],discard:[],turn:0,conq:false,drawn:false,vote:null};

function saveS(){try{if(!rCode||!myId)return;localStorage.setItem(SKEY,JSON.stringify({isHost:isHost,rCode:rCode,myId:myId,myCol:myCol,myName:myName,st:st}));}catch(e){}}
function loadS(){try{var r=localStorage.getItem(SKEY);return r?JSON.parse(r):null;}catch(e){return null;}}
function clearS(){try{localStorage.removeItem(SKEY);}catch(e){}}

function findP(id){for(var i=0;i<st.players.length;i++){if(st.players[i].id===id)return st.players[i];}return null;}
function alivePs(){var a=[];for(var i=0;i<st.players.length;i++){if(!st.players[i].eliminated)a.push(st.players[i]);}return a;}
function curP(){return st.players[st.turn]||null;}
function nextAlive(){
  var n=st.players.length;if(!n)return;
  for(var s=1;s<=n;s++){var ix=(st.turn+s)%n;if(!st.players[ix].eliminated){st.turn=ix;break;}}
  st.conq=false;st.drawn=false;
}
function killPeer(){
  if(hbTm){clearInterval(hbTm);hbTm=null;}
  if(hConn){try{hConn.close();}catch(e){}hConn=null;}
  var ks=Object.keys(gConns);for(var i=0;i<ks.length;i++){try{gConns[ks[i]].close();}catch(e){}}
  gConns={};netOk=false;
  if(peer){try{peer.destroy();}catch(e){}peer=null;}
}
var PCFG={config:{iceServers:[{urls:'stun:stun.l.google.com:19302'},{urls:'stun:stun1.l.google.com:19302'},{urls:'stun:stun2.l.google.com:19302'}]}};

function setConnPill(kind,txt){
  var p=$('conn-pill');if(!p)return;
  p.className='pill '+(kind==='ok'?'pill-ok':(kind==='off'?'pill-off':'pill-g'));
  p.textContent=txt;
}
function renderPal(){
  var w=$('palette');if(!w)return;w.innerHTML='';
  for(var i=0;i<COLORS.length;i++){
    (function(c){
      var b=document.createElement('button');b.type='button';
      b.className='swatch'+(c.id==='white'?' w':'')+(myCol===c.id?' sel':'');
      b.style.background=c.hex;b.title=c.name;
      b.addEventListener('click',function(){myCol=c.id;renderPal();});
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
  ensureAC();
  var nm=($('in-name').value||(mode==='host'?'المضيف':'لاعب')).replace(/^\s+|\s+$/g,'');
  if(!nm)nm=mode==='host'?'المضيف':'لاعب';
  myName=nm;
  if(mode==='host'){startHost(nm);}
  else{
    var cd=($('in-code').value||'').replace(/\D/g,'').slice(0,4);
    if(cd.length<4){toast('أدخل رمز الغرفة (4 أرقام)');return;}
    setHidden($('setup-st'),false);$('btn-submit').disabled=true;
    startGuest(nm,cd);
  }
}
function startHost(nm){
  killPeer();isHost=true;
  rCode=String(1000+randInt(9000));
  myId='h_'+Math.random().toString(36).slice(2,8);
  st={status:'lobby',players:[{id:myId,name:nm,color:myCol,cards:[],mission:'',eliminated:false}],deck:[],discard:[],turn:0,conq:false,drawn:false,vote:null};
  saveS();enterLobby();setConnPill('off','جاري الربط...');
  ensurePeer(function(ok){if(!ok){setConnPill('off','وضع محلي');return;}connectHostPeer();});
}
function connectHostPeer(){
  if(!isHost||typeof window.Peer==='undefined')return;
  try{
    peer=new window.Peer(PREFIX+rCode,PCFG);
    peer.on('open',function(){netOk=true;setConnPill('ok','متصل أونلاين');});
    peer.on('connection',function(conn){
      conn.on('data',function(msg){onGuestMsg(conn,msg);});
      conn.on('close',function(){var ks=Object.keys(gConns);for(var i=0;i<ks.length;i++){if(gConns[ks[i]]===conn)delete gConns[ks[i]];}});
    });
    peer.on('error',function(err){
      if(err&&err.type==='unavailable-id'){rCode=String(1000+randInt(9000));saveS();$('lobby-code').textContent=rCode;renderQR();try{peer.destroy();}catch(e){}connectHostPeer();return;}
      netOk=false;setConnPill('off','وضع محلي');
    });
    peer.on('disconnected',function(){setConnPill('off','انقطع الربط');});
  }catch(e){netOk=false;setConnPill('off','وضع محلي');}
}
function startGuest(nm,cd){
  killPeer();isHost=false;rCode=cd;
  var sv=loadS();
  myId=(sv&&!sv.isHost&&sv.rCode===cd&&sv.myId)?sv.myId:('u_'+Math.random().toString(36).slice(2,9));
  ensurePeer(function(ok){
    if(!ok){toast('تعذر تحميل شبكة الاتصال');setHidden($('setup-st'),true);$('btn-submit').disabled=false;return;}
    try{
      peer=new window.Peer(PCFG);
      var joined=false;
      var tm=setTimeout(function(){if(!joined){toast('تعذر العثور على الغرفة');setHidden($('setup-st'),true);$('btn-submit').disabled=false;}},10000);
      peer.on('open',function(){
        hConn=peer.connect(PREFIX+cd,{reliable:true,serialization:'json'});
        hConn.on('open',function(){
          joined=true;clearTimeout(tm);netOk=true;
          hConn.send({type:'join',id:myId,name:nm,color:myCol});
          hbTm=setInterval(function(){if(hConn&&hConn.open){try{hConn.send({type:'ping'});}catch(e){}}},5000);
        });
        hConn.on('data',function(msg){onHostMsg(msg);});
        hConn.on('close',function(){netOk=false;toast('انقطع الاتصال بالمضيف');setConnPill('off','منقطع');});
      });
      peer.on('error',function(err){
        clearTimeout(tm);
        toast(err&&err.type==='peer-unavailable'?'الغرفة غير موجودة':'تعذر الاتصال بالغرفة');
        setHidden($('setup-st'),true);$('btn-submit').disabled=false;
      });
    }catch(e){toast('تعذر الاتصال بالغرفة');setHidden($('setup-st'),true);$('btn-submit').disabled=false;}
  });
}
function sendGuest(obj){if(hConn&&hConn.open){try{hConn.send(obj);}catch(e){toast('انقطع الاتصال');}}else{toast('غير متصل بالمضيف');}}
function bcast(obj){if(!isHost)return;var ks=Object.keys(gConns);for(var i=0;i<ks.length;i++){var c=gConns[ks[i]];if(c&&c.open){try{c.send(obj);}catch(e){}}}}
function bcastState(){saveS();bcast({type:'state',st:st});}
function onHostMsg(m){
  if(!m||m.type==='pong')return;
  if(m.type==='state'){st=m.st;saveS();if(st.status==='lobby'){enterLobby();setConnPill('ok','متصل');}else{showScr('screen-game');renderGame();checkTurn();}}
  else if(m.type==='reveal'){waitClaim=true;showReveal(m.card);}
  else if(m.type==='toast'){toast(m.text);}
  else if(m.type==='trade'){sfxTrade();toast(m.text);}
  else if(m.type==='error'){toast(m.text);killPeer();clearS();showScr('screen-setup');setHidden($('setup-st'),true);$('btn-submit').disabled=false;}
}
function onGuestMsg(conn,m){
  if(!isHost||!m)return;
  if(m.type==='ping'){try{conn.send({type:'pong'});}catch(e){}return;}
  if(m.type==='join'){
    var ex=findP(m.id);
    if(!ex&&st.players.length>=6){try{conn.send({type:'error',text:'الغرفة ممتلئة (6 لاعبين)'});}catch(e){}return;}
    if(!ex){
      var used={},i,col=m.color;
      for(i=0;i<st.players.length;i++)used[st.players[i].color]=true;
      if(used[col]){for(i=0;i<COLORS.length;i++){if(!used[COLORS[i].id]){col=COLORS[i].id;break;}}}
      st.players.push({id:m.id,name:m.name,color:col,cards:[],mission:'',eliminated:false});
    }
    gConns[m.id]=conn;bcastState();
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
    if(ok){try{new window.QRCode(q,{text:url,width:152,height:152,colorDark:'#0f1419',colorLight:'#ffffff'});return;}catch(e){}}
    q.innerHTML='<div style="color:#0f1419;font-weight:900;font-size:1.6rem;direction:ltr">'+esc(rCode)+'</div>';
  });
}
function enterLobby(){
  showScr('screen-lobby');$('lobby-code').textContent=rCode;
  setConnPill(netOk?'ok':'off',isHost?(netOk?'متصل أونلاين':'جاري الربط...'):(netOk?'متصل':'منضم'));
  renderQR();renderLobby();
}
function moveP(i,d){
  if(!isHost)return;var t=i+d;if(t<0||t>=st.players.length)return;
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
  setHidden($('btn-start'),!isHost);setHidden($('wait-box'),isHost);
}
function startGame(){
  if(!isHost||!st.players.length)return;
  var ms=genMissions(st.players),i;
  for(i=0;i<st.players.length;i++){st.players[i].cards=[];st.players[i].mission=ms[i];st.players[i].eliminated=false;}
  st.deck=buildDeck();st.discard=[];st.turn=0;st.conq=false;st.drawn=false;st.vote=null;st.status='playing';
  lastTid='';selIds=[];bcastState();showScr('screen-game');renderGame();checkTurn();
}
function doConq(pid){var p=findP(pid);if(!p||p.cards.length>=5||st.drawn)return;st.conq=true;bcastState();renderGame();}
function doDraw(pid){
  if(!st.conq||st.drawn)return null;var p=findP(pid);if(!p||p.cards.length>=5)return null;
  if(!st.deck.length){if(st.discard.length){st.deck=shuf(st.discard);st.discard=[];}else{toast('الكومة فارغة');return null;}}
  var c=st.deck.pop();p.cards.push(c);st.drawn=true;bcastState();renderGame();return c;
}
function doTrade(pid,ids){
  var p=findP(pid);if(!p||!ids||ids.length!==3)return;
  var ch=[],i,j,found,keep=[];
  for(i=0;i<ids.length;i++){found=null;for(j=0;j<p.cards.length;j++){if(p.cards[j].id===ids[i]){found=p.cards[j];break;}}if(found)ch.push(found);}
  var v=setVal(ch);if(!v)return;
  for(i=0;i<p.cards.length;i++){if(ids.indexOf(p.cards[i].id)===-1)keep.push(p.cards[i]);}
  p.cards=keep;for(i=0;i<ch.length;i++)st.discard.push(ch[i]);
  var m='بدّل '+p.name+' بطاقاته (+'+v+' جندي)';
  bcastState();bcast({type:'trade',text:m});renderGame();sfxTrade();toast(m);
}
function doEnd(){var a=curP();if(a&&a.cards.length>=5){toast('معك 5+ بطاقات — التبديل إجباري');return;}nextAlive();bcastState();renderGame();checkTurn();}
function doProposeElim(kid,tid){
  if(st.vote)return;var k=findP(kid),t=findP(tid);if(!k||!t||k.eliminated||t.eliminated||k.id===t.id)return;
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
function renderGame(){
  var a=curP(),me=findP(myId)||{cards:[],mission:'',eliminated:false};
  var mine=Boolean(a&&a.id===myId&&!me.eliminated),must=mine&&me.cards.length>=5;
  $('stat-room').textContent=rCode;
  var sh='',i,p;
  for(i=0;i<st.players.length;i++){
    p=st.players[i];
    sh+='<div class="chip'+(i===st.turn&&!p.eliminated?' act':'')+(p.eliminated?' out':'')+'"><span class="dot'+(p.color==='white'?' w':'')+'" style="background:'+getCol(p.color).hex+'"></span><span>'+esc(p.name)+'</span>'+(p.eliminated?'<span class="out-t">خارج</span>':'<span class="cnt'+(p.cards.length>=5?' warn':'')+'"><span class="ic ic-sm" style="width:13px;height:13px">'+ICONS.cardMini+'</span>'+p.cards.length+'</span>')+'</div>';
  }
  $('strip').innerHTML=sh;
  var db=$('btn-draw');if(!db.innerHTML)db.innerHTML=cardBackSVG();
  var dl=st.deck.length;setHidden($('dl3'),dl<3);setHidden($('dl2'),dl<2);
  db.disabled=!(mine&&!must&&st.conq&&!st.drawn&&dl>0);
  var dst=$('deck-st'),bc=$('btn-conq'),be=$('btn-end-no');
  if(me.eliminated){dst.className='deck-st wait';dst.textContent='أُقصيت من اللعبة';setHidden(bc,true);setHidden(be,true);}
  else if(must){dst.className='deck-st warn';dst.textContent='تبديل إجباري (5+ بطاقات)';setHidden(bc,true);setHidden(be,true);}
  else if(mine){if(st.conq){dst.className='deck-st';dst.textContent='اسحب بطاقة';setHidden(bc,true);setHidden(be,false);}else{dst.className='deck-st';dst.textContent='دورك';setHidden(bc,false);setHidden(be,false);}}
  else{dst.className='deck-st wait';dst.textContent='دور '+(a?a.name:'—');setHidden(bc,true);setHidden(be,true);}
  $('btn-elim').disabled=me.eliminated;
  renderHand();renderVote();
}
function renderHand(){
  var me=findP(myId)||{cards:[],mission:''},h=me.cards||[],i,j,ic;
  $('hand-cnt').textContent=h.length;$('mission-tx').textContent=me.mission||'—';
  var cnt={infantry:0,cavalry:0,artillery:0,wild:0};
  for(i=0;i<h.length;i++)cnt[h[i].icon]=(cnt[h[i].icon]||0)+1;
  var ks=['infantry','cavalry','artillery','wild'],th='';
  for(i=0;i<ks.length;i++){ic=ks[i];th+='<div class="t-it'+(cnt[ic]>0?' on':'')+'"><span class="u-m">'+(ic==='wild'?'<svg viewBox="0 0 24 24" fill="'+(cnt[ic]>0?'#f0cf82':'#7b8c98')+'"><polygon points="12 2 15 9 22 9.5 16.5 14 18.2 21 12 17.2 5.8 21 7.5 14 2 9.5 9 9"/></svg>':unitSVG(ic,cnt[ic]>0?'#f0cf82':'#7b8c98'))+'</span><span>'+cnt[ic]+'</span></div>';}
  $('tally').innerHTML=th;
  var bs=bestSet(h),sb=$('smart-bar'),stx=$('smart-tx'),ba=$('btn-auto');
  if(bs){
    var bc=[];for(i=0;i<3;i++)for(j=0;j<h.length;j++){if(h[j].id===bs[i])bc.push(h[j]);}
    var val=setVal(bc);sb.className='s-bar '+(h.length>=5?'f':'r');setHidden(sb,false);
    stx.textContent=(h.length>=5?'تبديل إجباري':'مجموعة جاهزة')+' (+'+val+')';setHidden(ba,false);
  }else{setHidden(sb,true);setHidden(ba,true);}
  var nsel=[];for(i=0;i<selIds.length;i++)for(j=0;j<h.length;j++){if(h[j].id===selIds[i]){nsel.push(selIds[i]);break;}}
  selIds=nsel;
  var g=$('cards-grid');g.innerHTML='';
  if(!h.length){g.innerHTML='<div class="muted tc" style="grid-column:1/-1;padding:12px 4px;border:1px dashed rgba(157,176,190,0.22);border-radius:10px">لا توجد بطاقات</div>';}
  else{
    for(i=0;i<h.length;i++)(function(c){
      var d=document.createElement('div');d.className='rc'+(c.icon==='wild'?' wild':'')+(selIds.indexOf(c.id)!==-1?' sel':'');d.innerHTML=cardHTML(c);
      d.addEventListener('click',function(){var ix=selIds.indexOf(c.id);if(ix!==-1)selIds.splice(ix,1);else{if(selIds.length>=3){toast('3 بطاقات فقط');return;}selIds.push(c.id);}renderHand();});
      g.appendChild(d);
    })(h[i]);
  }
  var tb=$('trade-bar'),bt=$('btn-trade');
  if(selIds.length>0){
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
  var ov=$('ov-reveal'),bx=$('rev-box'),bk=$('rev-back'),fr=$('rev-front'),cl=$('btn-claim');
  bk.innerHTML=cardBackSVG();fr.innerHTML='<div class="rc'+(c.icon==='wild'?' wild':'')+'">'+cardHTML(c)+'</div>';
  setHidden(bk,false);setHidden(fr,true);setHidden(cl,true);bx.classList.remove('sh');setHidden(ov,false);sfxFlip();
  setTimeout(function(){bx.classList.add('sh');},180);
  setTimeout(function(){setHidden(bk,true);setHidden(fr,false);bx.classList.remove('sh');},430);
  setTimeout(function(){setHidden(cl,false);},660);
}
function openElim(){
  var ts=[],i,p;for(i=0;i<st.players.length;i++){p=st.players[i];if(!p.eliminated&&p.id!==myId)ts.push(p);}
  if(!ts.length){toast('تحتاج لاعبين على الأقل للإقصاء');return;}
  var el=$('elim-list'),h='';
  for(i=0;i<ts.length;i++){p=ts[i];h+='<button type="button" class="e-it" data-eid="'+esc(p.id)+'"><span style="display:flex;align-items:center;gap:8px"><span class="dot'+(p.color==='white'?' w':'')+'" style="background:'+getCol(p.color).hex+'"></span><span>'+esc(p.name)+'</span></span><span class="cnt"><span class="ic ic-sm" style="width:13px;height:13px">'+ICONS.cardMini+'</span>'+p.cards.length+'</span></button>';}
  el.innerHTML=h;
  var bs=el.querySelectorAll('[data-eid]');
  for(i=0;i<bs.length;i++)(function(b){b.addEventListener('click',function(){var tid=b.getAttribute('data-eid');setHidden($('ov-elim'),true);if(isHost)doProposeElim(myId,tid);else sendGuest({type:'elim',kid:myId,tid:tid});});})(bs[i]);
  setHidden($('ov-elim'),false);
}

document.addEventListener('visibilitychange',function(){if(document.visibilityState==='visible'&&peer&&peer.disconnected&&!peer.destroyed){try{peer.reconnect();}catch(e){}}});
function on(id,fn){var e=$(id);if(e)e.addEventListener('click',fn);}
$('sound-ic').innerHTML=ICONS.soundOn;
on('btn-go-host',function(){openSetup('host');});
on('btn-go-join',function(){openSetup('join');});
on('btn-setup-back',function(){showScr('screen-home');});
on('btn-submit',submitSetup);
$('in-code').addEventListener('keydown',function(e){if(e.key==='Enter')submitSetup();});
$('in-name').addEventListener('keydown',function(e){if(e.key==='Enter'&&mode==='host')submitSetup();});
on('btn-lobby-leave',function(){killPeer();clearS();showScr('screen-home');});
on('btn-copy-link',function(){copyTxt(roomURL(),'تم نسخ الرابط');});
on('btn-copy-code',function(){copyTxt(rCode,'تم نسخ الرقم');});
on('btn-start',startGame);
on('btn-sound',function(){snd=!snd;$('sound-ic').innerHTML=snd?ICONS.soundOn:ICONS.soundOff;});
on('btn-menu',function(){setHidden($('ov-menu'),false);});
on('btn-close-menu',function(){setHidden($('ov-menu'),true);});
on('btn-close-elim',function(){setHidden($('ov-elim'),true);});
on('btn-conq',function(){var a=curP();if(!a||a.id!==myId)return;if(a.cards.length>=5){toast('التبديل إجباري أولاً');return;}if(isHost)doConq(myId);else sendGuest({type:'conq',id:myId});});
on('btn-draw',function(){var a=curP();if(!a||a.id!==myId)return;if(a.cards.length>=5){toast('التبديل إجباري أولاً');return;}if(!st.conq||st.drawn)return;if(isHost){var c=doDraw(myId);if(c){waitClaim=true;showReveal(c);}}else sendGuest({type:'draw',id:myId});});
on('btn-end-no',function(){var a=curP();if(!a||a.id!==myId)return;if(a.cards.length>=5){toast('التبديل إجباري أولاً');return;}if(isHost)doEnd();else sendGuest({type:'endNo',id:myId});});
on('btn-elim',openElim);
on('btn-auto',function(){var me=findP(myId),b=me?bestSet(me.cards):null;if(b){selIds=b;renderHand();}});
on('btn-trade',function(){if(selIds.length!==3)return;var cp=selIds.slice();selIds=[];if(isHost)doTrade(myId,cp);else sendGuest({type:'trade',id:myId,ids:cp});renderHand();});
on('btn-clear',function(){selIds=[];renderHand();});
on('btn-claim',function(){setHidden($('ov-reveal'),true);if(waitClaim){waitClaim=false;if(isHost)doEnd();else sendGuest({type:'claimEnd',id:myId});}else renderGame();});
on('btn-vy',function(){if(isHost)doVote(myId,true);else sendGuest({type:'vote',id:myId,yes:true});});
on('btn-vn',function(){if(isHost)doVote(myId,false);else sendGuest({type:'vote',id:myId,yes:false});});
on('btn-m-copy',function(){setHidden($('ov-menu'),true);copyTxt(roomURL(),'تم نسخ الرابط');});
on('btn-m-reset',function(){setHidden($('ov-menu'),true);if(isHost)startGame();else toast('للمضيف فقط');});
on('btn-m-exit',function(){waitClaim=false;setHidden($('ov-menu'),true);setHidden($('ov-reveal'),true);setHidden($('ov-elim'),true);setHidden($('ov-vote'),true);killPeer();clearS();showScr('screen-home');});

var rm=getQuery('room').replace(/\D/g,'').slice(0,4);
if(rm){openSetup('join');$('in-code').value=rm;}
})();