// Kare tabanlı motor (60 fps). seek(f) her kareyi sıfırdan hesaplar; f ondalıklı olabilir (hareket bulanıklığı alt kareleri).
const W=1920,H=1080,Q=new URLSearchParams(location.search),DPR=+(Q.get('dpr')||devicePixelRatio||1);
function bezf(x1,y1,x2,y2){const cx=3*x1,bx=3*(x2-x1)-cx,ax=1-cx-bx,cy=3*y1,by=3*(y2-y1)-cy,ay=1-cy-by;
 return t=>{if(t<=0)return 0;if(t>=1)return 1;let lo=0,hi=1,u=t;for(let i=0;i<30;i++){const x=((ax*u+bx)*u+cx)*u;if(Math.abs(x-t)<1e-7)break;if(x<t)lo=u;else hi=u;const d=(3*ax*u+2*bx)*u+cx;let n=d>1e-6?u-(x-t)/d:(lo+hi)/2;u=(n<=lo||n>=hi)?(lo+hi)/2:n;}return((ay*u+by)*u+cy)*u;};}
// moyşın eğrileri: üstel giriş / çıkış / ara, sönümlü yay
const _g=k=>u=>(1-2**(-k*u))/(1-2**-k),_c=k=>u=>1-_g(k)(1-u),_a=k=>{const e=q=>(2**(k*q)-1)/(2**k-1);return u=>u<.5?e(2*u)/2:1-e(2-2*u)/2;},_y=(z,w)=>u=>1-Math.exp(-z*u)*Math.cos(w*u)*(1-u**6);
const E={lin:u=>u,gir:_g(9),girY:_g(6),girS:_g(13),cik:_c(9),cikY:_c(6),cikS:_c(13),ara:_a(9),araY:_a(5.5),araS:_a(13),araX:_a(3.2),yay:_y(7,13),yayS:_y(5.5,17),yayY:_y(6,8.5),yum:bezf(.4,0,.2,1),sin:u=>.5-.5*Math.cos(Math.PI*u),bas:bezf(.5,0,.75,.4),dus:u=>u*u,zip:u=>1-(1-u)*(1-u)};
const mix=(a,b,t)=>Array.isArray(a)?a.map((v,i)=>v+(b[i]-v)*t):a+(b-a)*t;
const _bc=new Map();function eg(e){if(!e)return E.gir;if(typeof e==='function')return e;if(typeof e==='string'){if(!E[e])throw Error('eğri yok '+e);return E[e];}const k=e.join();let f=_bc.get(k);if(!f){f=bezf(...e);_bc.set(k,f);}return f;}
// anahtarlar: [kare,değer,bu kareye gelen eğri]
function kf(f,K){if(f<=K[0][0])return K[0][1];for(let i=1;i<K.length;i++){const b=K[i];if(f<b[0]){const a=K[i-1];if(b[2]==='tut')return a[1];return mix(a[1],b[1],eg(b[2])((f-a[0])/(b[0]-a[0])));}}return K[K.length-1][1];}
const kl=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),pr=(f,a,b,e)=>eg(e)(kl((f-a)/(b-a)));
const ss=(a,b,x)=>{x=kl((x-a)/(b-a));return x*x*(3-2*x);};
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
const sal=(f,p,a,faz=0)=>a*Math.sin(f/p*Math.PI*2+faz);
const salla=(f,z=0)=>{const t=f/60;return.55*(Math.sin(5.3*t+z)+.6*Math.sin(9.1*t+1.7*z)+.35*Math.sin(15.7*t+2.3*z));};
const sars=(f,a,s,g,hz=17)=>{const y=(f-a)/s;return y<0||y>1?0:(1-y)**2.2*g*Math.sin(2*Math.PI*hz*(f-a)/60);};
const n4=v=>Math.abs(v)<1e-5?0:+v.toFixed(4),pad=(v,n=4)=>String(v).padStart(n,'0');
function h(sel,par,html,st){const m=sel.split('.');const e=document.createElement(m[0]||'div');if(m.length>1)e.className=m.slice(1).join(' ');if(html!=null)e.innerHTML=html;if(st)Object.assign(e.style,st);if(par)par.appendChild(e);return e;}
// merkezlenmiş kutu: x,y merkez
const px=v=>v+'px';
function ku(par,w,hh,st={},sel='div.a'){return h(sel,par,'',{width:px(w),height:px(hh),left:px(-w/2),top:px(-hh/2),...st});}
// nokta: içine her şey ortalanarak konur
const nk=(par,x=0,y=0,sel='div.a')=>h(sel,par,'',{left:px(x),top:px(y),width:0,height:0});
function T(e,o){const {x=0,y=0,z=0,rx=0,ry=0,rz=0,s=1,sx=1,sy=1,kx=0,ky=0}=o;let t='';if(x||y||z)t+=z?`translate3d(${n4(x)}px,${n4(y)}px,${n4(z)}px) `:`translate(${n4(x)}px,${n4(y)}px) `;if(ry)t+=`rotateY(${n4(ry)}deg) `;if(rx)t+=`rotateX(${n4(rx)}deg) `;if(rz)t+=`rotate(${n4(rz)}deg) `;if(kx||ky)t+=`skew(${n4(kx)}deg,${n4(ky)}deg) `;if(s!==1||sx!==1||sy!==1)t+=`scale(${n4(s*sx)},${n4(s*sy)})`;e.style.transform=t||'none';if('o'in o)O(e,o.o);if('b'in o)B(e,o.b);}
function O(e,v){v=kl(v);e.style.opacity=n4(v);e.style.visibility=v<=.0005?'hidden':'visible';}
function B(e,v,ek=''){e.style.filter=((v>.05?`blur(${n4(v)}px) `:'')+ek)||'none';}
let LU={};function ik(ad,p=24,w=2,renk='currentColor',ek=''){const d=LU[ad];if(!d)throw Error('ikon yok '+ad);return `<svg class="ik" viewBox="0 0 24 24" width="${p}" height="${p}" fill="none" stroke="${renk}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${ek}>${d.map(([t,a])=>`<${t} ${Object.entries(a).filter(([k])=>k!=='key').map(([k,v])=>`${k}="${v}"`).join(' ')}/>`).join('')}</svg>`;}
const tr=(v,k=0)=>v.toLocaleString('tr-TR',{minimumFractionDigits:k,maximumFractionDigits:k});
// ---- yazı: harf harf. o: {px,w,renk,ls,hiza:'o'|'l'|'r',font}
const KRN=document.createElement('canvas');
// sayaçlar: bulanıklık alt karelerinde sayı değişmesin diye o karenin tam değeri
const kk=f=>window.KARE==null?f:window.KARE;
class Yazi{constructor(par,metin,o={}){const {px:p=120,w=700,renk='#17121A',ls=-.05,hiza='o',font,x=0,y=0}=o;this.p=p;const e=this.e=nk(par,x,y,'div.a.d3');const i=this.ic=h('div.a.nw.d3',e,'',{fontSize:px(p),fontWeight:w,letterSpacing:ls+'em',color:renk,lineHeight:'1.16em',height:'1.16em',transform:`translate(${hiza==='l'?0:hiza==='r'?-100:-50}%,-50%)`});if(font)i.style.fontFamily=font;
  this.h=[];const parca=metin.split(/(\s+)/);for(const k of parca){if(!k)continue;const g=h('span.kl',i,'');for(const c of k){const s=h('span.hf',g,c===' '?'&nbsp;':c);s._bos=c===' ';if(s._bos)s.style.marginRight='.075em';this.h.push(s);}}this.n=this.h.length;
  // harf çifti sıkıştırması (kutular ayrı olduğu için tarayıcı yapmaz)
  const cx=KRN.getContext('2d');cx.font=`${w} 200px ${font||'PJS'}`;cx.fontKerning='normal';const M=t=>cx.measureText(t).width;for(let i=0;i<this.n-1;i++){const a=this.h[i],b=this.h[i+1];if(a._bos||b._bos||(a.textContent==='f'&&/[ıil]/.test(b.textContent)))continue;const A=a.textContent,Bb=b.textContent,k=(M(A+Bb)-M(A)-M(Bb))/200;if(Math.abs(k)>.002)a.style.marginRight=n4(k)+'em';}}
 // fn(i,oran) -> {x,y,z,rz,rx,ry,s,sx,sy,o,b} (x,y em cinsinden)
 her(fn){const p=this.p;this.h.forEach((s,i)=>{const o=fn(i,this.n>1?i/(this.n-1):0,s)||{};T(s,{...o,x:(o.x||0)*p,y:(o.y||0)*p,z:(o.z||0)*p});if('o'in o)O(s,o.o);if('b'in o)B(s,o.b*p);if('w'in o)s.style.fontWeight=Math.round(o.w);if('c'in o)s.style.color=o.c;});}
 // hazır: giriş kare a, çıkış kare b. tip: yuksel|jole|duser|uc|ac
 ciz(f,o){const {a=0,b=1e9,ara=1.4,sure=34,tip='yuksel',ctip='yuksel',cara=.7,csure=16,sag=0,san=1}=o;this.her((i,u)=>{const t0=a+(sag?this.n-1-i:i)*ara,q=kl((f-t0)/sure),z=i*1.3,yer=ss(.4,1,q)*san;const r={x:0,y:0,rz:0,s:1,o:q>0?1:0};const y=E.yay(q),g=E.gir(q),d=i%2?1:-1;
   if(tip==='yuksel'){r.y=1.05*(1-y);r.rz=d*15*(1-y);r.o=kl(q*7);r.sy=mix(1.5,1,E.yay(q));}
   else if(tip==='jole'){r.sx=mix(.01,1,y);r.sy=mix(.01,1,E.yay(kl((f-t0-2)/sure)));r.y=.35*(1-y);r.o=q>0?1:0;}
   else if(tip==='duser'){const k=E.yayS(q);r.y=-1.5*(1-k);r.rz=d*12*(1-k);r.o=kl(q*7);}
   else if(tip==='uc'){r.z=6*(1-g);r.ry=d*50*(1-g);r.rx=-60*(1-g);r.y=-.6*(1-g);r.o=kl(q*4);}
   else if(tip==='yan'){r.x=2.6*(1-g);r.kx=-26*(1-y);r.o=kl(q*6);}
   else if(tip==='gel'){r.y=.32*(1-g);r.o=kl(q*2.2);r.b=.12*(1-g);}
   r.x+=yer*.008*salla(f,z);r.y+=yer*.008*salla(f+37,z+2);r.rz+=yer*.22*salla(f*.8+11,z+4);
   const c=kl((f-b-i*cara)/csure);if(c>0){const k=E.cikY(c);if(ctip==='yuksel'){r.y-=1.3*k;r.rz+=d*14*k;}else if(ctip==='duser'){r.y+=1.4*k;r.rz-=d*14*k;}else if(ctip==='yan'){r.x-=3*k;r.kx=22*k;}else if(ctip==='patla'){r.s=1-k;}else r.y-=.2*k;r.o*=1-ss(.45,1,c);}
   return r;});}}
// ---- görsel kareler
const bekle=[];function resim(img,src){if(img._s===src)return;img._s=src;img.src=src;bekle.push(img.decode().catch(()=>console.error('görsel yok',src)));}
const DZ='/varlik/dizi/';let SAY={};
// kare dizisi <img>. kare(i): i. kare (kirpar ya da gidip gelir)
class Dizi{constructor(par,ad,w,hh,st={}){this.ad=ad;this.e=h('img.a',par,'',{width:px(w),height:px(hh),objectFit:'cover',left:0,top:0,...st});}
 kare(i,gel){const n=SAY[this.ad]||60;i=Math.floor(i);if(gel){const m=2*(n-1);i=((i%m)+m)%m;if(i>=n)i=m-i;}resim(this.e,`${DZ}${this.ad}/${pad(kl(i,0,n-1))}.jpg`);}
 ham(i){resim(this.e,`${DZ}${this.ad}/${pad(Math.floor(i))}.${this.ad==='oyuncu'?'webp':'jpg'}`);}}
// küçük canlı kare tablosu (24 kare, 6 sütun)
class Spr{constructor(par,ad,w,hh,st={}){this.w=w;this.hh=hh;this.e=h('div.a',par,'',{width:px(w),height:px(hh),left:0,top:0,overflow:'hidden',...st});this.i=h('div.a',this.e,'',{width:px(w),height:px(hh),backgroundImage:`url(${DZ}s/${ad}.jpg)`,backgroundSize:`${w*6}px ${hh*4}px`,left:0,top:0});const p=new Image();p.src=`${DZ}s/${ad}.jpg`;bekle.push(p.decode().catch(()=>console.error('sprite yok',ad)));(this.p=p);}
 kare(i){i=((Math.floor(i)%24)+24)%24;const k=`-${(i%6)*this.w}px -${(i/6|0)*this.hh}px`;if(k!==this._k){this._k=k;this.i.style.backgroundPosition=k;}}}
// tam ekran shader
class GL{constructor(cv,fs,o={}){this.cv=cv;cv._w=cv._w||W;cv._h=cv._h||H;const g=this.g=cv.getContext('webgl2',{premultipliedAlpha:true,preserveDrawingBuffer:true,antialias:false});if(!g)throw Error('webgl2 yok');const mk=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(o));return o;};const p=this.p=g.createProgram();g.attachShader(p,mk(g.VERTEX_SHADER,'#version 300 es\nin vec2 p;out vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0,1);}'));g.attachShader(p,mk(g.FRAGMENT_SHADER,'#version 300 es\nprecision highp float;in vec2 uv;out vec4 O;uniform vec2 res;\n'+fs));g.bindAttribLocation(p,0,'p');g.linkProgram(p);g.useProgram(p);const b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0);this.t={};this.n=0;}
 tex(ad,src,o={}){const g=this.g;let t=this.t[ad];if(!t)t=this.t[ad]={i:this.n++,o:g.createTexture()};if(t.s===src&&!o.hep)return;t.s=src;g.activeTexture(g.TEXTURE0+t.i);g.bindTexture(g.TEXTURE_2D,t.o);g.pixelStorei(g.UNPACK_FLIP_Y_WEBGL,!o.duz);g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL,g.NONE);g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,src);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE);const m=o.en?g.NEAREST:g.LINEAR;g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,m);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MAG_FILTER,m);g.uniform1i(g.getUniformLocation(this.p,ad),t.i);}
 ciz(u){const g=this.g,cv=this.cv;const w=Math.round(cv._w*(cv._d||DPR)),hh=Math.round(cv._h*(cv._d||DPR));if(cv.width!==w||cv.height!==hh){cv.width=w;cv.height=hh;}g.viewport(0,0,w,hh);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);g.uniform2f(g.getUniformLocation(this.p,'res'),w,hh);for(const k in u){const l=g.getUniformLocation(this.p,k),v=u[k];if(l==null)continue;if(typeof v==='number')g.uniform1f(l,v);else if(v.length===2)g.uniform2f(l,...v);else if(v.length===3)g.uniform3f(l,...v);else if(v.length===4)g.uniform4f(l,...v);else g.uniform4fv(l,new Float32Array(v));}g.drawArrays(g.TRIANGLE_STRIP,0,4);g.finish();}}
const yukle=src=>new Promise((r,j)=>{const i=new Image();i.onload=()=>i.decode().then(()=>r(i),()=>r(i));i.onerror=()=>j(Error('yüklenmedi '+src));i.src=src;});
const S=[];function sahne(o){S.push(o);}
// ---- sahne geçişleri: {a,b,cik:'eski sahne',tip:'yon'|'daire',dx,dy,cx,cy,renk:[şeritler]}. Yeni sahne sayfa gibi kayar ya da daireyle açılır, önünden renkli şeritler gider.
const GEC={};const gp=(g,f)=>kf(f,[[g.a,0],[g.b,1,[.7,0,.16,1]]]);
const gR=g=>Math.hypot(Math.max(g.cx,W-g.cx),Math.max(g.cy,H-g.cy))*1.02;
function gUyg(el,p,g){const s=el.style;if(p<=0){s.visibility='hidden';return;}s.visibility='visible';if(p>=1){s.clipPath='none';s.transform='none';return;}
 if(g.tip==='daire'){s.clipPath=`circle(${n4(gR(g)*p)}px at ${g.cx}px ${g.cy}px)`;return;}
 const dx=g.dx||0,dy=g.dy||0,e=Math.sin(Math.PI*p)*(dx?230:170);s.transform=`translate(${n4((1-p)*W*dx)}px,${n4((1-p)*H*dy)}px)`;
 s.clipPath=dx>0?`polygon(${n4(e)}px 0,100% 0,100% 100%,0 100%)`:dx<0?`polygon(0 0,100% 0,${n4(W-e)}px 100%,0 100%)`:dy>0?`polygon(0 ${n4(e)}px,100% 0,100% 100%,0 100%)`:`polygon(0 0,100% 0,100% ${n4(H-e)}px,0 100%)`;}
function gecis(s,f){const g=s.g,ic=f>=g.a&&f<g.b;if(!ic){if(g.acik!==0){g.acik=0;gUyg(s.kok,1,g);g.o.kok.style.transform='none';g.sr.forEach(e=>e.style.visibility='hidden');}return 0;}
 g.acik=1;const p=gp(g,f),n=g.sr.length;gUyg(s.kok,p,g);g.sr.forEach((e,i)=>gUyg(e,Math.min(.9999,gp(g,f+(n-i)*2.3)),g));
 g.o.kok.style.transform=g.tip==='daire'?`scale(${n4(1+.07*p)})`:`translate(${n4(-.24*p*W*(g.dx||0))}px,${n4(-.24*p*H*(g.dy||0))}px)`;
 return Math.abs(gp(g,f+.6)-gp(g,f-.6))*(g.tip==='daire'?gR(g):g.dx?W:H);}
let hazir=null;
async function basla(){LU=await(await fetch('/varlik/lucide.json')).json();SAY=await(await fetch('/sayi.json')).json();for(const w of [200,300,400,500,600,700,800])await document.fonts.load(w+' 40px PJS','Hav ığşçöüİ₺');for(const y of ['SER','ANT','EL','EL2','POP','INT','CIZ','BANG','PAT'])await Promise.all([500,600,700].map(w=>document.fonts.load(w+' 40px '+y,'aığş')));await document.fonts.ready;
 S.forEach((s,i)=>{if(!(s.z>=90))s.z=i;});S.sort((a,b)=>a.z-b.z);for(const s of S){const g=GEC[s.ad],o=g&&S.find(x=>x.ad===g.cik);if(o){s.g=g;g.o=o;s.a=Math.min(s.a,g.a);o.b=Math.max(o.b,g.b);g.sr=(g.renk||[]).map(r=>h('div.tam',document.getElementById('film'),'',{background:r,visibility:'hidden'}));}s.kok=h('.sahne.'+s.ad,document.getElementById('film'));s.kok.style.display='none';}}
async function kurs(s){if(s.k)return;s.kok.style.display='block';s.k=(await s.kur(s.kok))||{};await Promise.all([...s.kok.querySelectorAll('img')].filter(i=>i.src).map(i=>i.decode().catch(()=>console.error('img',i.src))));}
let _son=null;
async function seek(f){hazir=hazir||basla();await hazir;bekle.length=0;let iz=0;for(const s of S){const ic=f>=s.a&&f<s.b;if(ic){await kurs(s);s.kok.style.display='block';const r=s.ciz(f,s.k,s.kok);iz=Math.max(iz,r||0);if(s.g)iz=Math.max(iz,gecis(s,f));}else if(s.kok.style.display!=='none')s.kok.style.display='none';}
 if(bekle.length)await Promise.all(bekle);return iz;}
const kareBekle=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
// iki an arasındaki en büyük ekran kayması (px, 1920 ölçeğinde): alt kare sayısını belirler
function konumlar(){const M=new Map();for(const s of S){if(s.kok.style.display==='none')continue;const w=document.createTreeWalker(s.kok,1,{acceptNode:e=>{if(e.style.visibility==='hidden'||e.style.display==='none')return 2;return e.tagName==='svg'||e.tagName==='SVG'?1:e.ownerSVGElement?2:1;}});let e;while(e=w.nextNode()){const r=e.getBoundingClientRect();if(r.width<2||r.right<0||r.left>W||r.bottom<0||r.top>H)continue;M.set(e,[r.left,r.top,r.right,r.bottom]);}}return M;}
async function hareket(f0,f1){let iz=await seek(f0);const A=konumlar();iz=Math.max(iz,await seek(f1));const Bk=konumlar();let m=0;for(const [e,a] of A){const b=Bk.get(e);if(!b)continue;
  // yalnız ekranda kalan kenarlar sayılır
  let d=Math.hypot((a[0]+a[2]-b[0]-b[2])/2,(a[1]+a[3]-b[1]-b[3])/2);for(let k=0;k<4;k++){const L=k%2?H:W;if((a[k]>-20&&a[k]<L+20)||(b[k]>-20&&b[k]<L+20))d=Math.max(d,Math.abs(a[k]-b[k]));}if(d>m&&d<1400)m=d;}
 return Math.max(m,iz);}
