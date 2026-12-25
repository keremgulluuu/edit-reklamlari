// S2 · 390-720 · "Nasıl bir video lazımsa, bende." + dört iş + telefona dalış
sahne({ad:'s02',a:390,b:722,kur(k){h('div.tam',k,'',{background:'linear-gradient(160deg,#FF3FC4 0,#F31DB6 38%,#E00A9B 100%)'});const isk=h('div.tam',k,'',{background:'radial-gradient(circle at 50% 46%,rgba(255,170,228,.75) 0,rgba(255,90,200,.35) 420px,rgba(255,60,190,0) 900px)'});
 const p=h('div.tam.per',k),c=nk(p,960,540,'div.a.d3'),tu=nk(c,0,0,'div.a.d3');
 // sayfa tüneli: dört duvar boyunca kameraya akan gerçek videolar
 const L=[],R=rng(11);const Dk=['f_e18','t_Df38eCdItvk','f_e6','t_DfJx3e7Ig6f','f_e16','t_DgCt2meo8hp','f_e3','t_DfPlYdLIp0N'],Yt=['shv_kule','k43108','shv_onay','shv_telefon','silk4','k35540','shv_kure','k744','shv_panel','k12976','stk_top','silk1'];
 for(let i=0;i<30;i++){const dk=i%3===0,ad=dk?Dk[(i/3|0)%Dk.length]:Yt[i%Yt.length],w=dk?300:560,hh=dk?533:315;const e=nk(tu,0,0,'div.a.d3');const s=sayfa(e,ad,w,hh,{r:26,c:8,gol:'0 30px 60px rgba(110,0,70,.35)'});const yan=i%4;const o={e,s,z0:-i*330,yan,j:R()-.5,j2:R()-.5};L.push(o);}
 const pr0=nk(c,0,0,'div.a.d3');ku(pr0,2300,1050,{background:'radial-gradient(ellipse closest-side,rgba(238,24,172,.97) 0,rgba(238,24,172,.9) 45%,rgba(238,24,172,.45) 72%,rgba(238,24,172,0) 100%)'});const y1=new Yazi(c,'Nasıl bir video lazımsa,',{px:132,w:700,renk:'#fff',y:-104}),y2=new Yazi(c,'bende.',{px:300,w:800,renk:'#fff',y:96});for(const y of [y1,y2])y.ic.style.textShadow='0 10px 40px rgba(150,0,100,.45)';
 // dört karo
 const K=[];const kr=nk(c,0,0,'div.a.d3');[['Dikey video','smartphone','pembe',1],['Motion design','spline','mor',0],['Karikatür & animasyon','pencil','turuncu',0],['Yapay zekâ videosu','sparkles','lime',1]].forEach(([ad,i,r],n)=>{const x=-657+n*438;const e=nk(kr,0,0,'div.a.d3');const g=ku(e,398,640,{borderRadius:'52px',background:'linear-gradient(180deg,#fff,#FFF6FC)',boxShadow:'0 40px 80px rgba(120,0,80,.38),inset 0 0 0 2px #fff'});
  const pn=h('div.a.kes',g,'',{left:'16px',top:'16px',width:'366px',height:'486px',borderRadius:'38px',background:'#17121A'});const y=new Yazi(g,ad,{px:n>1?30:36,w:700,ls:-.045,hiza:'l',x:88,y:572});const ko=nk(g,48,572);kutu(ko,r,i,56);K.push({e,g,pn,y,x,ko});});
 K[0].v=[new Dizi(K[0].pn,'teslim',366,651,{top:'-40px'})];
 K[1].v=[new Dizi(K[1].pn,'hv_kule',864,486,{left:'-249px'}),new Dizi(K[1].pn,'tk_hareket',864,486,{left:'-249px'})];
 K[2].v=[new Dizi(K[2].pn,'an_motor',864,486,{left:'-300px'}),new Dizi(K[2].pn,'ilk_av',864,486,{left:'-249px'})];
 K[3].v=[new Dizi(K[3].pn,'t_Df38eCdItvk',366,651,{top:'-110px'}),new Dizi(K[3].pn,'t_DfwvXx7RT-i',366,651,{top:'-60px'})];
 return{pr0,isk,c,tu,L,y1,y2,K,kr};},
ciz(f,q){const k=elk(f,1.2),d=kf(f,[[688,0],[721,1,'cik']]);
 // tünel akışı
 const yol=(f-390)*17+1500*pr(f,390,430,'gir')+kf(f,[[520,0],[560,1700,'ara'],[720,2300,'lin']]);const kis=kf(f,[[528,1],[560,.42,'ara']]);T(q.tu,{rz:sal(f,420,5)+kf(f,[[390,-16],[440,0,'gir']]),ry:sal(f,260,3)});
 q.L.forEach((o,i)=>{const P=30*330;let z=((o.z0+yol)%P+P)%P;z=z-P+900;const g=kl((z+P-900)/900),yk=1-ss(300,860,z);const a=[-1,1,0,0][o.yan],b=[0,0,-1,1][o.yan];const x=a*(1010+90*o.j)+(a?0:o.j*1500),y=b*(640+50*o.j)+(b?0:o.j2*720);T(o.e,{x,y,z,ry:-a*52,rx:b*52,rz:o.j*7+sal(f,200,2,i),o:g*yk*kis,s:1});o.s._v.kare(f/3+i*5);});
 // yazı
 T(q.pr0,{z:-2,y:20,o:ss(392,420,f)*(1-ss(528,546,f))});
 q.y1.ciz(f,{a:394,b:528,ara:1.15,sure:32,cara:.35,csure:14});q.y2.her((i,u)=>{const t0=424+i*2.4,y=E.yay(kl((f-t0)/36)),y2=E.yay(kl((f-t0-2)/36)),c=E.cikY(kl((f-530-i*.6)/14)),v=dalga(f,470,u,.35,34);return{sx:mix(.01,1,y),sy:mix(.01,1,y2)*(1+.07*v),y:.3*(1-y)-.06*v+.006*salla(f,i)-1.3*c,rz:(i%2?1:-1)*9*(1-y)+.25*salla(f*.8,i),o:f>t0?1-ss(.5,1,c):0};});
 T(q.y1.e,{s:kf(f,[[390,1.06],[530,1,'lin']])});T(q.y2.e,{s:kf(f,[[420,.97],[540,1.05,'lin']])});
 // karolar: 540,555,570,585 vuruşlarında
 T(q.kr,{x:-657*0+657*kf(d,[[0,0],[1,1,'lin']])*2.0*1.1,y:d*70,z:0,s:1+.03*pr(f,540,690,'lin')+2.05*d,rz:sal(f,300,.5)});
 q.K.forEach((o,n)=>{const t0=[530,568,618,658][n],g=E.gir(kl((f-t0)/42)),y=E.yay(kl((f-t0)/46));const s2=n?1-ss(.1,.8,d):1;T(o.e,{x:o.x,y:20+980*(1-g)+sal(f,170,7,n*1.7),z:-500*(1-g),rx:-34*(1-y),ry:(n-1.5)*-5*(1-.6*g)+sal(f,150,3.2,n),rz:(n-1.5)*3*(1-y)+sal(f,210,.8,n*2),o:f>=t0?1:0});
  T(o.g,{o:n?s2:1});o.y.ciz(f,{a:t0+16,ara:.9,sure:24,tip:'yuksel'});T(o.ko,{s:Math.max(.001,E.yay(kl((f-t0-12)/30))),rz:-20*(1-E.yay(kl((f-t0-12)/34)))});});
 const i0=(f-534)/2;q.K[0].v[0].ham(1010+kl(i0,0,95));const deg=(v,n,s)=>{const a=Math.floor((f-540-s)/45)%n;v.forEach((x,i)=>x.e.style.display=i===((a%n)+n)%n?'block':'none');};
 q.K[1].v[0].kare((f-534)/2,1);q.K[1].v[1].kare(f-560,1);deg(q.K[1].v,2,15);q.K[2].v[0].kare((f-560)/4,1);q.K[2].v[1].kare((f-560)/2.5,1);deg(q.K[2].v,2,30);q.K[3].v[0].kare((f-540)/2,1);q.K[3].v[1].kare((f-540)/2,1);deg(q.K[3].v,2,45);
}});
