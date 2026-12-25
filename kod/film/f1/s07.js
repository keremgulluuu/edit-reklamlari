// S7 · 4560-5040 · fiyat: iki sürgü, kalite yukarı, fiyat aşağı
sahne({ad:'s07',a:4558,b:5046,kur(k){const z=zemin(k),p=h('div.tam.per',k),c=nk(p,960,540,'div.a.d3');
 const A=nk(c,0,0,'div.a.d3'),t1=new Yazi(A,'Peki ya',{px:190,w:700,y:-170}),t2=new Yazi(A,'fiyatı',{px:380,w:800,x:-110,y:90}),soru=new Yazi(A,'?',{px:470,w:800,x:560,y:60,renk:PEM});
 // orta: aynı görüntü pikselden nete
 const B=nk(c,0,0,'div.a.d3');const ek=ku(B,1000,582,{borderRadius:'52px',background:'#fff',boxShadow:'0 60px 110px rgba(190,40,140,.32)'});const D=new Dogus(ek,'st_araba',976,558,{left:'12px',top:'12px',borderRadius:'42px'});const kal=h('div.a.nw.num',ek,'',{left:'36px',bottom:'34px',height:'70px',lineHeight:'70px',padding:'0 28px',borderRadius:'35px',background:'rgba(18,10,20,.62)',color:'#fff',fontSize:'38px',fontWeight:700,letterSpacing:'-.03em'});
 const surgu=(x,ad,renk,dol)=>{const e=nk(B,x,0,'div.a.d3');ku(e,104,640,{borderRadius:'52px',background:'#fff',boxShadow:GOL+',inset 0 6px 16px rgba(120,40,90,.10)'});const ic=h('div.a',e,'',{left:'-36px',width:'72px',bottom:'-304px',borderRadius:'36px',background:dol});const t=nk(e,0,0,'div.a.d3');ku(t,150,150,{borderRadius:'50%',background:'radial-gradient(circle at 50% 38%,#fff,#F8F1F6)',boxShadow:'0 22px 38px rgba(150,40,110,.32),inset 0 0 0 3px #fff,0 0 0 1px rgba(200,170,190,.5)',display:'grid',placeItems:'center'}).innerHTML=ik(ad==='Kalite'?'star':'tag',68,2.3,renk);const y=new Yazi(e,ad,{px:74,w:800,y:400});return{e,ic,t,y};};
 const s1=surgu(-738,'Kalite','#7BB800','linear-gradient(180deg,#D3FF62,#A6E615)'),s2=surgu(738,'Fiyat','#D4007C','linear-gradient(180deg,#FF6CCB,#E0089A)');
 const L1=new Yazi(c,'Kalite en üstte.',{px:112,w:800,hiza:'r',x:-24,y:-432}),L2=new Yazi(c,'Fiyat en altta.',{px:112,w:800,hiza:'l',x:24,y:-432,renk:PEM});
 const im=new Imlec(c);const yil=[];for(let i=0;i<14;i++){const e=nk(c,0,0,'div.a.d3');const s=34+((i*37)%5)*12;h('div.a',e,ik('star',s,0,'none').replace('fill="none"','fill="'+(i%3?LIM:PEM)+'"'),{left:px(-s/2),top:px(-s/2)});yil.push(e);}
 // final satırı
 const C2=nk(c,0,0,'div.a.d3'),k1=new Yazi(C2,'En iyisi,',{px:360,w:800,x:-20,y:-150}),et=nk(C2,150,205,'div.a.d3');const eg=h('div.a',et,`<svg width="10" height="10" style="position:absolute;overflow:visible"><path fill-rule="evenodd" d="M-470 0L-374 -106Q-360 -122 -338 -122L400 -122Q440 -122 440 -82L440 82Q440 122 400 122L-338 122Q-360 122 -374 106Z M-372 0a20 20 0 1 0 .01 -.01Z" fill="${LIM}" style="filter:drop-shadow(0 26px 26px rgba(120,190,20,.38))"/></svg>`);const k2=new Yazi(et,'en ucuza.',{px:170,w:800,x:34,y:-4});
 return{z,c,A,t1,t2,soru,B,D,kal,ek,s1,s2,L1,L2,im,yil,C2,k1,et,k2};},
ciz(f,q){const k=elk(f,1.3);zeminCiz(q.z,f+100,1);const yk=pr(f,5018,5045,'cik');T(q.c,{x:k.x,y:k.y+1200*yk,rz:k.rz});
 // soru 4560-4662
 q.t1.ciz(f,{a:4566,b:4646,ara:1.6,sure:32});q.t2.ciz(f,{a:4584,b:4648,ara:2,sure:36,tip:'jole'});const v=dalga(f,4610,.5,.8,40);q.soru.her(()=>{const y=E.yayY(kl((f-4604)/50)),c=E.cikY(kl((f-4652)/14));return{y:-1.6*(1-y)-1.3*c,rz:26*(1-y)+9*Math.sin(f/9)*Math.exp(-(f-4604)/60)+3*Math.sin(f/21),s:1+.04*v,o:f>4604?1-ss(.5,1,c):0};});T(q.A,{s:kf(f,[[4560,1],[4660,1.05,'lin']])});
 // sürgüler 4660-4920
 const g=pr(f,4656,4692,'gir'),c2=pr(f,4904,4926,'cikY');T(q.B,{y:60+1200*(1-g),s:kf(f,[[4660,.96],[4904,1,'lin']])*(1-.25*c2),o:f>=4654&&f<4928?1-ss(.5,1,c2):0,rx:c2*20});
 const q1=kf(f,[[4660,.1],[4704,.1],[4744,.98,'ara'],[4800,.98]]),q2=kf(f,[[4660,.92],[4776,.92],[4816,.05,'ara']]);const yk2=u=>248-496*u;
 for(const [s,u,fz] of [[q.s1,q1,0],[q.s2,q2,3]]){const y=yk2(u);T(s.t,{y,s:1+.0*u});s.ic.style.height=px(n4(304-y+36));s.y.ciz(f,{a:4682+fz,ara:1.6,sure:30});}T(q.s1.e,{y:sal(f,170,6),ry:10+sal(f,200,2)});T(q.s2.e,{y:sal(f,170,6,2),ry:-10+sal(f,200,2)});
 T(q.ek,{ry:sal(f,220,3),rx:sal(f,180,2),s:1+.04*Math.exp(-Math.max(0,f-4744)/9)*(f>4744?1:0)+.03*pr(f,4744,4900,'lin')});if(f>=4654&&f<4928)q.D.ciz(kl((q1-.1)/.86),(f-4660)/2,Math.floor(f/2),1);q.kal.textContent=['240p','360p','480p','720p','1080p','4K'][Math.min(5,Math.floor(kl((q1-.1)/.86)*5.99))];
 // imleç iki tutamağı da taşır
 const m1=yk2(q1),m2=yk2(q2);T(q.im.e,{x:kf(f,[[4680,-300],[4702,-716,'gir'],[4748,-716,'lin'],[4774,760,'ara'],[4820,760,'lin'],[4850,1150,'cikY']]),y:f<4748?mix(560,60+m1+24,E.gir(kl((f-4680)/22))):f<4774?mix(60+m1+24,60+m2+24,E.ara((f-4748)/26)):f<4820?60+m2+24:mix(60+m2+24,760,E.cikY((f-4820)/30)),z:140,s:.98,o:f>4680&&f<4850?1:0});
 q.yil.forEach((e,i)=>{const t=(f-4742-i%4)/50;if(t<=0||t>=1){O(e,0);return;}const a=-Math.PI/2+(i-6.5)*.23,G=E.gir(t);T(e,{x:-738+Math.cos(a)*420*G,y:-190+Math.sin(a)*330*G+360*t*t,z:80,rz:220*t*(i%2?1:-1),s:1-ss(.55,1,t),o:1});});
 q.L1.ciz(f,{a:4724,b:4902,ara:1,sure:30,cara:.3,csure:14});q.L2.ciz(f,{a:4792,b:4904,ara:1,sure:30,cara:.3,csure:14});
 // En iyisi, en ucuza. 4920-5040
 T(q.C2,{s:kf(f,[[4918,.98],[5030,1.05,'lin']]),o:f>=4916?1:0});q.k1.her((i,u)=>{const t0=4920+i*1.8,y=E.yay(kl((f-t0)/36)),d=dalga(f,4966,u,.3,36);return{sx:mix(.01,1,y),sy:mix(.01,1,E.yay(kl((f-t0-2)/36)))*(1+.07*d),y:.3*(1-y)-.06*d+.005*salla(f,i),rz:(i%2?1:-1)*8*(1-y)+.2*salla(f*.8,i),o:f>t0?1:0};});
 const t=f-4950,du=E.yayY(kl(t/50));T(q.et,{x:150,y:205-900*(1-du),rz:-3+14*Math.exp(-Math.max(0,t)/36)*Math.cos(t/8.5)+1.2*Math.sin(t/27),o:t>0?1:0});q.et.style.left=q.et.style.top='0px';q.k2.her((i,u)=>({y:-.05*dalga(f,4984,u,.3,34),rz:.2*salla(f,i)}));
}});
