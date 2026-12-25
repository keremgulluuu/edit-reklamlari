// S3 · 720-1680 · dikey video: ham çekim -> arka plan gider -> sahne seçilir -> arayüz oturur -> katmanlar -> önce/sonra
// Anti filminin arayüz öğeleri (DOM'da yeniden kuruldu; ölçü 1080 genişliğe göre)
class AntiKart{constructor(par,s){const e=this.e=ku(par,760*s,330*s,{});const k=this.k=h('div.a',e,'',{left:0,top:0,width:px(760*s),borderRadius:px(26*s),background:'#fff',boxShadow:'0 10px 30px rgba(0,0,0,.22)',overflow:'hidden',height:px(128*s)});this.s=s;this.r=[];[['leaf','Ham maddelerimiz',56,46],['map-pin','Avrupa’dan alınıyor',142,34],['flask-conical','Hepsi standardize ekstre',222,34],['award','Birçoğu patentli',302,34]].forEach(([i,t,y,p],n)=>{const o=h('div.a.nw',k,'',{left:px((n?50:44)*s),top:px((y-34+(n?0:8))*s),height:px(56*s),display:'flex',alignItems:'center',gap:px((n?32:26)*s),fontFamily:'POP',fontWeight:n?500:600,fontSize:px(p*s),letterSpacing:'-.01em',color:'#1D2A24'});h('div',o,ik(i,(n?44:64)*s,n?2:1.9,'#0E6B45'));h('span',o,t);this.r.push(o);});}
 ciz(a,acik){// a: satır girişleri [0..1]x4, acik: kart yüksekliği satır sayısı (ondalıklı)
  const s=this.s,H4=[128,205,285,372];const i=kl(acik,0,3),j=Math.floor(i);this.k.style.height=px(n4(mix(H4[j],H4[Math.min(3,j+1)],i-j)*s));this.r.forEach((o,n)=>T(o,{x:-26*s*(1-a[n]),o:a[n]}));}}
class Cerceve{// 9:16 telefon çerçevesi
 constructor(par,w,o={}){const hh=this.hh=w*16/9;this.w=w;const r=this.r=o.r||54;this.e=nk(par,0,0,'div.a.d3');this.g=ku(this.e,w+22,hh+22,{borderRadius:px(r+11),background:'linear-gradient(150deg,#fff,#F7EAF3 40%,#fff 70%,#EBDDE8)',boxShadow:'0 50px 90px rgba(150,40,110,.28),0 14px 30px rgba(120,40,90,.16),inset 0 0 0 1.5px rgba(255,255,255,.9),0 0 0 1px rgba(200,180,196,.6)'});this.p=h('div.a.kes',this.g,'',{left:'11px',top:'11px',width:px(w),height:px(hh),borderRadius:px(r),background:'#111'});}}
const SRC=(f)=>{// film karesi -> anti kaynak karesi
 if(f<1200)return 936+kl((f-720)/2.84,0,168);if(f<1452)return 285+kl((f-1200)/2,0,125);return 0;};
sahne({ad:'s03',a:720,b:1682,kur(k){const z=zemin(k),halka=nk(k,1290,540);const p=h('div.tam.per',k),c=nk(p,960,540,'div.a.d3');
 // arkadaki dev pembe disk ve halkalar (oyuncunun arkasını doldurur)
 const disk=nk(c,0,0,'div.a.d3');const ds=ku(disk,980,980,{borderRadius:'50%',background:'radial-gradient(circle at 36% 28%,#FF8BD8 0,#F63BC0 34%,#E90F9F 72%,#C70086 100%)',boxShadow:'0 60px 120px rgba(214,0,130,.3)'});
 // silindir şerit: fabrika videoları
 const sr=nk(c,0,0,'div.a.d3');const FK=['e6','e18','e14','e16','e3','e17','e2','e12','e8','e1','e13','e9'];const SR=FK.map((ad,i)=>{const e=nk(sr,0,0,'div.a.d3');const s=sayfa(e,'f_'+ad,300,533,{r:30,c:8,gol:'0 34px 60px rgba(150,40,110,.30)'});const h0=ku(e,330,563,{borderRadius:'42px',border:'8px solid '+LIM,boxShadow:'0 0 40px rgba(182,240,42,.9)'});return{e,s,h0,ad};});
 const C=new Cerceve(c,474);C.g.classList.add('d3');
 const dama=h('div.tam',C.p,'',{width:'474px',height:'843px',background:'linear-gradient(160deg,#FFE3F6,#F9C9EA 55%,#F3B2DF)'});
 const bg=['e6','e18','e14'].map(ad=>new Dizi(C.p,ad,474,843,{}));const ham=new Dizi(C.p,'ham',474,843);
 // tarama ışığı + duvar parçaları
 const isin=h('div.a',C.p,'',{left:'-20px',width:'514px',height:'120px',background:'linear-gradient(180deg,rgba(238,43,255,0),rgba(238,43,255,.35) 70%,#fff 94%,#EE2BFF 100%)'});
 const par=nk(c,0,0,'div.a.d3'),PR=[],R=rng(21);for(let y=0;y<16;y++)for(let x=0;x<9;x++){const e=nk(par,0,0,'div.a.d3');const v=196+R()*26|0;ku(e,50,50,{background:`rgb(${v+6},${v},${v-4})`,borderRadius:'5px',boxShadow:'inset 0 0 0 1px rgba(255,255,255,.35)'});PR.push({e,x:(x-4)*52.6,y:(y-7.5)*52.6,a:R(),b:R(),d:R(),v:y/15});}
 // oyuncu: çerçevenin önünde, taşabilir
 const oy=nk(c,0,0,'div.a.d3'),adam=new Dizi(oy,'oyuncu',474,843,{left:'-237px',top:'-421.5px'});
 // arayüz öğeleri
 const uk=nk(c,0,0,'div.a.d3'),kr=new AntiKart(uk,.52);const alt=nk(uk,0,115,'div.a.d3');const apl=ku(alt,400,64,{borderRadius:'32px',background:'#17121A',boxShadow:'0 18px 34px rgba(60,20,60,.35)',opacity:0});const AL={};for(const t of ['ham maddelerimizin','hepsi','standardize','ekstre','ve birçoğu','patentli']){const y=new Yazi(alt,t,{px:35,ls:-.02,w:700,renk:'#fff',font:'INT'});y.ic.style.textShadow='0 2px 10px rgba(0,0,0,.65),0 0 2px rgba(0,0,0,.5)';AL[t]=y;}
 // REC + köşe işaretleri
 const rec=nk(c,0,0,'div.a.d3');h('div.a.nw',rec,`<span style="display:inline-block;width:20px;height:20px;border-radius:50%;background:#FF2D55;box-shadow:0 0 16px #FF2D55"></span><b style="font:600 25px PJS;letter-spacing:.02em">REC</b><b class="num sure" style="font:600 25px PJS;opacity:.85">00:00:00</b>`,{left:'-205px',top:'-388px',display:'flex',alignItems:'center',gap:'12px',color:'#fff',textShadow:'0 2px 8px rgba(0,0,0,.5)'});
 const ko=[];for(const [a,b] of [[-1,-1],[1,-1],[1,1],[-1,1]]){const e=nk(rec,a*205,b*320);h('div.a',e,'',{width:'54px',height:'54px',left:a<0?0:'-54px',top:b<0?0:'-54px',[a<0?'borderLeft':'borderRight']:'5px solid #fff',[b<0?'borderTop':'borderBottom']:'5px solid #fff',borderRadius:a<0?(b<0?'18px 0 0 0':'0 0 0 18px'):(b<0?'0 18px 0 0':'0 0 18px 0')});ko.push(e);}
 // katman yazıları
 const et=[['Bilgi kartı','layers','lime'],['Oyuncu','user','pembe'],['Altyazı','captions','mor'],['Arka plan','image','mavi']].map(([t,i,r],n)=>{const e=nk(c,0,0,'div.a.d3');const g=h('div.a.nw',e,'',{left:0,top:'-44px',height:'88px',padding:'0 36px 0 14px',borderRadius:'44px',background:'#fff',boxShadow:GOL,display:'flex',alignItems:'center',gap:'18px',fontSize:'37px',fontWeight:700,letterSpacing:'-.045em'});const ks=h('div',g,'',{width:'60px',height:'60px',position:'relative'});kutu(nk(ks,30,30),r,i,60);h('span',g,t);const cz=h('div.a',e,'',{height:'4px',borderRadius:'2px',background:PEM,top:'-2px',transformOrigin:'0 50%'});return{e,g,cz,n};});
 // önce / sonra
 const os=nk(c,0,0,'div.a.d3'),ld=nk(os,0,0,'div.a.d3'),_l=ku(ld,900,900,{borderRadius:'50%',background:'radial-gradient(circle at 36% 28%,#E6FF9A 0,#C4F94A 34%,#A9E81B 76%,#8FD40C 100%)',boxShadow:'0 60px 120px rgba(140,205,30,.3)'}),O2=new Cerceve(os,506);const sol=new Dizi(O2.p,'ham',506,900),sgk=h('div.a.kes',O2.p,'',{left:0,top:0,width:'506px',height:'900px'}),sag=new Dizi(sgk,'teslim',506,900);const cz=h('div.a',O2.g,'',{top:'-30px',width:'8px',height:'982px',left:'-4px',borderRadius:'4px',background:'#fff',boxShadow:'0 0 24px rgba(238,43,255,.8),0 4px 14px rgba(0,0,0,.25)'}),tp=nk(O2.g);ku(tp,92,92,{borderRadius:'50%',background:PG,boxShadow:'0 14px 30px rgba(214,0,130,.45),inset 0 0 0 5px #fff',display:'grid',placeItems:'center'}).innerHTML=ik('chevrons-left-right',50,2.6,'#fff');
 const im=new Imlec(c);const Y=(t,o)=>new Yazi(c,t,{px:146,w:800,hiza:'l',...o});
 return{z,c,ds:disk,sr,SR,C,dama,bg,ham,isin,PR,oy,adam,uk,kr,alt,apl,AL,rec,ko,sure:rec.querySelector('.sure'),et,ld,os,O2,sol,sgk,sag,cz,tp,im,
  a1:Y('Sen sadece',{x:-800,y:-78}),a2:Y('çek.',{x:-810,y:128,px:250,renk:PEM}),b1:Y('Arka plan mı?',{x:-830,y:-80,px:142}),b2:Y('Gitti.',{x:-840,y:122,px:250,renk:PEM}),
  c1:new Yazi(c,'Sahneni',{px:164,w:800,hiza:'r',x:-300,y:-424}),c2:new Yazi(c,'seç.',{px:164,w:800,hiza:'l',x:310,y:-424,renk:PEM}),d1:new Yazi(c,'Gerisi benim işim.',{px:100,w:800,hiza:'l',x:70,y:-428}),
  e1:Y('Düz duvar',{x:-880,y:-86,px:118}),e2:Y('girdi.',{x:-880,y:46,px:118,renk:GRI}),e3:Y('Reklam',{x:372,y:-86,px:138,renk:PEM}),e4:Y('çıktı.',{x:372,y:62,px:138,renk:PEM})};},
ciz(f,q){const k=elk(f,1.2);zeminCiz(q.z,f,1,kf(f,[[720,-200],[960,0,'lin'],[1680,240,'lin']]));T(q.c,{x:k.x,y:k.y,rz:k.rz});const src=SRC(f);
 // ---- çerçevenin yolu
 const vr=Math.exp(-Math.max(0,f-720)/7)*Math.cos((f-720)/3.4);                      // çarpma
 const cx=kf(f,[[720,330],[956,350,'lin'],[996,0,'ara'],[1190,0,'lin'],[1236,-150,'ara'],[1424,-190,'lin'],[1446,0,'cik']]);
 const cs=kf(f,[[720,1.10],[748,1.0,'gir'],[952,1.05,'lin'],[996,.98,'ara'],[1196,1.03,'lin'],[1236,.97,'ara'],[1420,1.02,'lin'],[1444,1.06,'cik']]);
 const cry=kf(f,[[720,-20],[752,-11,'gir'],[950,-3,'lin'],[996,0,'ara'],[1200,0,'lin'],[1240,38,'ara'],[1420,27,'lin'],[1444,0,'cik']]),crx=kf(f,[[1200,0],[1240,9,'ara'],[1420,5,'lin'],[1444,0,'cik']]);
 const ac=kf(f,[[1198,0],[1240,1,'ara'],[1418,1.12,'lin'],[1442,0,'cik']]);         // katman açıklığı
 const kap=f<1444;const cer={x:cx,y:18-22*vr+sal(f,190,5),ry:cry+sal(f,230,1.6),rx:crx+sal(f,170,1.2),rz:-1.2*vr,s:cs*(1+.035*vr),o:kap?1:0};T(q.C.e,cer);
 // duvar silme: 868-930 yukarıdan aşağı
 const sl=kf(f,[[868,0],[930,1,'araX']]);q.ham.e.style.clipPath=sl>0?`inset(${n4(sl*100)}% 0 0 0)`:'none';O(q.ham.e,sl<1?1:0);if(sl<1)q.ham.ham(src);
 T(q.isin,{y:-120+sl*843,o:sl>0&&sl<1?1:0});q.isin.style.top='0px';
 // seçilen arka planlar: 1050,1110,1170 vuruşları
 const SEC=[1050,1110,1170];q.bg.forEach((b,i)=>{const t=SEC[i]+4;O(b.e,f>=t?1:0);if(f>=t&&f<1444&&(i===2||f<SEC[i+1]+8))b.kare((f-1000)/2);});
 O(q.dama,1);
 // oyuncu
 const on=kf(f,[[930,0],[948,1,'yay'],[1198,1,'lin'],[1236,0,'ara']]);const lz=n=>ac*(n-1.5)*250;
 T(q.oy,{...cer,x:cx,s:cs*(1+.035*vr)*(1+.045*on),y:cer.y+(-19*on),o:f<1444?1:0,z:0});if(f<1444&&(sl>0))q.adam.ham(src);O(q.adam.e,sl>0?1:0);
 q.adam.e.style.clipPath=sl<1?`inset(0 0 ${n4((1-sl)*100)}% 0 round 54px)`:`inset(-40px -40px ${n4(kf(f,[[930,6],[948,0,'gir'],[1430,0,'lin']]))}px -40px round 0 0 54px 54px)`;
 q.adam.e.style.filter=`drop-shadow(0 0 ${n4(1.2*on+.01)}px #fff) drop-shadow(0 0 ${n4(1.2*on+.01)}px #fff) drop-shadow(0 18px 24px rgba(90,0,60,${n4(.30*on+.18*ac)}))`;
 // 3B katman ayrışması: çerçeve dönüşünü paylaşan derinlik kayması
 const kat=(e,z,ek={})=>{const a=cer.ry*Math.PI/180,b=cer.rx*Math.PI/180;const dx=z*Math.sin(a)*Math.cos(b),dy=-z*Math.sin(b),dz=z*Math.cos(a)*Math.cos(b);T(e,{...cer,...ek,x:cer.x+dx+(ek.dx||0),y:cer.y+dy+(ek.dy||0),z:dz});};
 if(ac>.001)kat(q.C.e,lz(0));kat(q.oy,lz(1)*kl(ac*4)+14*(1-kl(ac)),{s:cs*(1+.035*vr)*(1+.045*on),dy:-19*on,o:f<1444?1:0});
 kat(q.uk,lz(2)*kl(ac*4)+24*(1-kl(ac)),{o:f>=1050&&f<1444?1:0});T(q.alt,{x:0,y:115,z:4+ac*250});q.apl.style.opacity=n4(.86*ss(.1,.6,ac));
 // arayüz: bilgi kartı satır satır (1056, 1086, 1116, 1146), altyazı kelime kelime
 const S4=[1054,1084,1114,1144].map(t=>E.gir(kl((f-t)/22)));const kg=E.yay(kl((f-1050)/36));q.kr.ciz(S4,kf(f,[[1080,0],[1104,1,'yay'],[1112,1],[1136,2,'yay'],[1142,2],[1166,3,'yay']]));T(q.kr.e,{y:-300-40*(1-kg),s:Math.max(.001,kg)});
 const AT=[['ham maddelerimizin',1062,1100],['hepsi',1100,1122],['standardize',1122,1152],['ekstre',1152,1182],['ve birçoğu',1182,1290],['patentli',1290,1452]];for(const [t,a,b] of AT){const y=q.AL[t];const v=f>=a&&f<b;O(y.e,v?1:0);if(v)T(y.e,{s:mix(.82,1,E.yay(kl((f-a)/22))),o:1});}
 // REC
 T(q.rec,{...cer,z:2,o:f<900?kl((f-726)/8)*(1-ss(858,872,f)):0});q.rec.firstChild.firstChild.style.opacity=(f%40<24)?1:.25;const sn=(f-720)/60;q.sure.textContent=`00:0${Math.floor(sn)}:${pad(Math.floor(sn%1*30),2)}`;q.ko.forEach((e,i)=>T(e,{s:mix(1.5,1,E.yay(kl((f-728-i*2)/30)))}));
 // duvar parçaları: ışın geçtikçe kopar, savrulur
 q.PR.forEach((o,i)=>{const t0=868+62*[0,.03,.09,.17,.26,.36,.45,.53,.6,.67,.74,.81,.87,.92,.97,1][Math.round(o.v*15)]+o.d*4,t=(f-t0)/52;if(t<=0||t>=1){O(o.e,0);return;}const g=E.girY(t),yon=o.x<0?-1:1;T(o.e,{x:cer.x+o.x+(yon*(120+420*o.a)+o.x*.9)*g,y:cer.y+o.y+(-260+520*o.b)*g+420*t*t,z:60+500*o.a*g,rx:420*(o.b-.5)*t,ry:520*(o.a-.5)*t,rz:300*(o.d-.5)*t,s:cs*(1-ss(.45,1,t)),o:1});});
 // disk
 T(q.ds,{x:cx*1.05+20,y:30,z:-420,s:Math.max(.001,kf(f,[[724,0],[770,1.02,'yay'],[950,1.08,'lin'],[990,0,'cik']])),o:f<992?1:0});
 // silindir şerit 960-1200: üç kez durur
 const S0=f>=960&&f<1236;O(q.sr,S0?1:0);if(S0){const don=kf(f,[[960,-200],[1006,-62,'gir'],[1036,-37,'araY'],[1056,-34,'lin'],[1094,-7,'araY'],[1116,-4,'lin'],[1154,23,'araY'],[1200,28,'lin'],[1236,90,'cik']]);const gi=pr(f,960,1004,'gir'),ck=pr(f,1204,1234,'cikY');const Rr=1040,ZZ=-Rr-70;T(q.sr,{y:18,z:ZZ+300*(1-gi)});
  q.SR.forEach((o,i)=>{const a=((i*30-don)%360+540)%360-180,r=a*Math.PI/180,on2=Math.cos(r);const sec=SEC.findIndex((t,j)=>i===j);let uc=0;if(i<3)uc=pr(f,SEC[i]-9,SEC[i]+5,'araX');const yok=i<3&&f>=SEC[i]+5;const X1=(cer.x),Z1=6-ZZ;const v0={x:Math.sin(r)*Rr*(1+.4*ck),y:(1-gi)*(i%2?700:-700)+sal(f,140,9,i),z:Math.cos(r)*Rr,ry:a,s:1.16};if(i<3&&uc>0){v0.x=mix(v0.x,X1,uc);v0.y=mix(v0.y,0,uc)-90*Math.sin(Math.PI*uc);v0.z=mix(v0.z,Z1,uc);v0.ry=mix(v0.ry,cer.ry,uc);v0.s=mix(1.16,cer.s*474/300,uc);}T(o.e,{...v0,s:v0.s*(1-.4*ck),o:yok?0:kl((on2+.1)*3)*gi*(1-ck)});T(o.h0,{o:i<3?ss(SEC[i]-26,SEC[i]-14,f)*(1-uc):0});if(on2>-.1)o.s._v.kare(f/3+i*7);});}
 // imleç: duvara basar; şeritte seçer
 T(q.im.e,{x:kf(f,[[836,980],[862,500,'gir'],[880,520,'yum'],[904,1100,'cikY'],[1006,1100],[1040,590,'gir'],[1056,560,'yum'],[1098,600,'ara'],[1116,570,'yum'],[1158,600,'ara'],[1180,580,'yum'],[1206,1100,'cikY']]),y:kf(f,[[836,560],[862,-150,'gir'],[880,-140,'yum'],[904,500,'cikY'],[1006,560],[1040,70,'gir'],[1056,95,'yum'],[1098,40,'ara'],[1116,70,'yum'],[1158,90,'ara'],[1180,110,'yum'],[1206,560,'cikY']]),z:300,s:.92*(1-[866,1041,1101,1161].reduce((a,t)=>a+.16*Math.exp(-((f-t)**2)/9),0)),o:(f>838&&f<906)||(f>1008&&f<1208)?1:0});
 // yazılar
 q.a1.ciz(f,{a:726,b:826,ara:1.2});q.a2.ciz(f,{a:738,b:832,ara:2,tip:'jole',sure:38});q.b1.ciz(f,{a:842,b:944,ara:1.1});
 // "Gitti." harfleri parçacık gibi dağılarak çıkar
 q.b2.her((i,u)=>{const t0=918+i*1.4,g=E.yay(kl((f-t0)/36)),c=E.cikY(kl((f-958-i*1)/18));const R=[[-.5,-1],[.3,-1.4],[-.2,1.2],[.6,1],[.9,-.8],[1.4,.5]][i]||[0,1];return{sx:mix(.01,1,g),sy:mix(.01,1,E.yay(kl((f-t0-2)/36))),y:.3*(1-g)+.006*salla(f,i)+R[1]*c,x:R[0]*c,rz:R[0]*70*c,s:1-.8*c,o:f>t0?1-ss(.6,1,c):0};});
 q.c1.ciz(f,{a:978,b:1196,ara:1.2});q.c2.ciz(f,{a:994,b:1200,ara:2,tip:'jole'});q.d1.ciz(f,{a:1232,b:1420,ara:1});
 // katman etiketleri: 1250,1265,1280,1295
 q.et.forEach((o,n)=>{const t0=1246+n*15,g=E.yay(kl((f-t0)/34)),c=E.cikY(kl((f-1414-n*2)/18));const sx=[590,520,560,500][n]+10*Math.sin(f/50+n),sy=[-262,-40,214,400][n];const bx=[90,-70,250,-110][n],l=sx-bx-10;T(o.e,{x:sx+500*c,y:sy+sal(f,150,5,n),s:1,o:f>=t0?1-c:0,z:0});T(o.g,{s:Math.max(.001,g),x:0});o.g.style.transformOrigin='0 50%';o.cz.style.left=px(-l);o.cz.style.width=px(l-12);T(o.cz,{sx:E.gir(kl((f-t0+6)/26)),o:.9});});
 // ---- önce / sonra 1440-1680
 const og=f>=1444;O(q.os,og?1:0);if(og){const t=f-1444,v=Math.exp(-t/8)*Math.cos(t/3.6),ck=pr(f,1656,1681,'cik');T(q.O2.e,{y:8+sal(f,190,4),s:.99+.05*v+.025*kl(t/230)+2.6*ck,ry:sal(f,260,4.5),rx:sal(f,190,2),rz:.8*v});const s2=215+kl(t/2,0,117);q.sol.ham(s2);q.sag.ham(s2);
  const m=kf(f,[[1444,-1.06],[1474,.62,'gir'],[1530,.86,'ara'],[1590,.12,'ara'],[1640,.03,'araY'],[1681,-.05,'yum']]);const X=m*506;q.sgk.style.clipPath=`inset(0 0 0 ${n4(X)}px)`;T(q.cz,{x:11+X,o:1-ck*2});T(q.tp,{x:11+X,y:461,s:Math.max(.001,E.yay(kl((f-1450)/30)))*(1+.05*Math.sin(f/9)),o:1-ck*2});
  T(q.ld,{x:210,y:30,z:-420,s:Math.max(.001,kf(f,[[1600,0],[1636,1,'yay'],[1654,1.05,'lin'],[1680,0,'cik']]))});}
 q.e1.ciz(f,{a:1462,b:1652,ara:1.1});q.e2.ciz(f,{a:1472,b:1654,ara:1.3});q.e3.ciz(f,{a:1600,b:1654,ara:1.1,tip:'jole'});q.e4.ciz(f,{a:1614,b:1656,ara:1.1,tip:'jole'});
}});
