// seslendirmeye uyan zaman eğrisi: gerçek kare -> hareketin karesi (eğimi sürekli)
const S1K=[[0,0],[60,60],[115,148],[146,196],[166,226],[205,322],[345,345],[400,400]],S1W=f=>{const K=S1K,n=K.length;if(f<=0)return f;if(f>=400)return f;let i=0;while(f>=K[i+1][0])i++;const e=j=>(K[j+1][1]-K[j][1])/(K[j+1][0]-K[j][0]),m=j=>j<=0||j>=n-1?1:2*e(j-1)*e(j)/(e(j-1)+e(j)),h=K[i+1][0]-K[i][0],t=(f-K[i][0])/h,a=t*t,b=a*t;return (2*b-3*a+1)*K[i][1]+(b-2*a+t)*h*m(i)+(3*a-2*b)*K[i+1][1]+(b-a)*h*m(i+1);};
// S1 · 0-390 · "En iyi editi, en uygun fiyata yapabilirim."
sahne({ad:'s01',a:0,b:392,async kur(k){const z=zemin(k),p=h('div.tam.per',k),c=nk(p,960,540,'div.a.d3');const g=[];
 // uçan parlak kutular (yazının arkasında, kenarlarda)
 [['pembe','scissors',-850,440,-200,132,3],['lime','play',880,445,-420,140,9],['mor','eighth-notes',-120,-462,-520,120,5],['sari','wand-sparkles',-862,-452,-300,120,12],['mavi','type',905,95,-700,150,2],['turuncu','clapperboard',-905,60,-650,140,7]].forEach(([r,i,x,y,zz,b,s],n)=>{const e=nk(c,0,0,'div.a.d3');kutu(e,r,i,b);g.push({e,x,y,zz,s,n});});
 const A=nk(c,0,0,'div.a.d3'),en=new Yazi(A,'En ıyı',{px:350,w:800,ls:-.055});
 const top=[3,5].map(()=>{const e=nk(A),t=ku(e,68,68,{borderRadius:'50%',background:'radial-gradient(circle at 34% 28%,#FF9BDE 0,#F63BC0 30%,#EC14AC 62%,#C9008A 100%)',boxShadow:'0 12px 18px rgba(214,0,130,.28),inset 0 -5px 9px rgba(120,0,80,.28)'});return e;});
 // "editi," iki yarım (bıçak çizgisi üstü/altı), mürekkep ve pembe
 const ed=nk(A,0,0),Y=[];for(const [ust,renk] of [[1,MUR],[0,MUR],[1,PEM],[0,PEM]]){const s=nk(ed);const kes=h('div.a',s,'',{left:'-900px',top:'-300px',width:'1800px',height:'600px',clipPath:ust?'polygon(0 0,100% 0,100% 218px,0 372px)':'polygon(0 372px,100% 218px,100% 100%,0 100%)'});const y=new Yazi(kes,'editi,',{px:350,w:800,ls:-.055,x:900,y:300,renk});Y.push({s,y,ust,kes});}
 const bic=h('div.a',ed,'',{left:'-1100px',top:'-3px',width:'2200px',height:'6px',borderRadius:'3px',background:'linear-gradient(90deg,rgba(255,255,255,0),#fff 30%,#FFB3E6 60%,#EE2BFF)',boxShadow:'0 0 26px 6px rgba(238,43,255,.75)',transformOrigin:'50% 50%'});
 const sec=nk(ed),kx=880,ky=350;const cer=ku(sec,kx,ky,{border:'3px solid '+PEM});const tut=[];for(const [a,b] of [[-1,-1],[0,-1],[1,-1],[1,0],[1,1],[0,1],[-1,1],[-1,0]]){const t=nk(sec,a*kx/2,b*ky/2);ku(t,18,18,{background:'#fff',border:'3px solid '+PEM,borderRadius:'4px'});tut.push(t);}
 const im=new Imlec(ed);const kiv=[];const R=rng(5);for(let i=0;i<22;i++){const e=nk(ed);const d=6+R()*12;ku(e,d,R()<.5?d:d*2.6,{background:[LIM,PEM,'#7E42F5','#FBC71E'][i%4],borderRadius:R()<.5?'50%':'3px'});kiv.push({e,a:R()*6.28,v:260+R()*560,r:R()*720-360,x:(R()-.5)*760});}
 // ikinci çerçeve
 const Bk=nk(c,0,0,'div.a.d3'),uy=new Yazi(Bk,'en uygun',{px:226,w:250,ls:-.05,x:-430,y:-222});
 const et=nk(Bk),ip=h('div.a',et,'',{left:'-2.5px',top:'0px',width:'5px',height:'520px',background:'linear-gradient(180deg,#FF6CCB,#D4007C)',borderRadius:'3px'}),tg=nk(et,0,520);
 h('div.a',tg,`<svg width="880" height="420" viewBox="-440 -60 880 420" style="position:absolute;left:-440px;top:-60px;overflow:visible"><defs><linearGradient id="etg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CBFB52"/><stop offset="1" stop-color="#A9E81B"/></linearGradient></defs><path fill-rule="evenodd" d="M-70 -30 Q-52 -48 -24 -48 L24 -48 Q52 -48 70 -30 L104 4 Q116 16 134 16 L330 16 Q376 16 376 62 L376 234 Q376 280 330 280 L-330 280 Q-376 280 -376 234 L-376 62 Q-376 16 -330 16 L-134 16 Q-116 16 -104 4Z M0 -22 a15 15 0 1 0 .01 0Z" fill="url(#etg)" style="filter:drop-shadow(0 26px 26px rgba(120,190,20,.36))"/><path d="M-330 24 L330 24" stroke="rgba(255,255,255,.7)" stroke-width="4" stroke-linecap="round"/><path d="M0 -56 C-26 -30 -22 8 0 8 C22 8 26 -30 0 -56Z" fill="none" stroke="#D4007C" stroke-width="5"/></svg>`);
 const fy=new Yazi(tg,'fiyata',{px:214,w:800,ls:-.055,y:138});
 const el=await new El(Bk,'yapabilirim',1600).kur();
 const dam=nk(c),dt=ku(dam,60,60,{borderRadius:'50%',background:'linear-gradient(180deg,#F31DB6,#EC14AC)'});
 await document.fonts.ready;const it=i=>{const s=en.h[i],w=en.ic.offsetWidth;return s.offsetLeft+s.offsetWidth/2-w/2;};
 return{z,c,g,A,en,top,ix:[it(3),it(5)],ed,Y,bic,sec,tut,cer,im,kiv,Bk,uy,et,tg,fy,ip,el,dam,dt};},
ciz(F,q){const f=S1W(F);const k=elk(F,1);zeminCiz(q.z,F+200,kf(f,[[0,.35],[60,1,'yum']]));
 // makrodan geri çekilme
 const s=kf(f,[[0,4.9],[46,1.02,[.16,.62,.2,1]],[150,1.07,'lin']]);const px0=q.ix[0]+40,py0=-90;const m=kf(f,[[0,1],[46,0,[.16,.62,.2,1]]]);
 const cik=pr(f,136,153,'cikY');T(q.c,{x:960?k.x:0,y:k.y,rz:k.rz});T(q.A,{x:-px0*s*m*.92,y:-py0*s*m-1200*cik,s,rz:-9*m,ry:0,o:f<154?1:0});
 const up=pr(f,52,74,'araY');q.en.e.style.top=px(n4(-206*up));const yy=-206*up;
 const L=[[30,0],[45,1]];const vur=[0,0];L.forEach(([t0,i])=>{const d=t0-17,u=kl((f-d)/17);let y=-.327*350-900*(1-u*u),sx=1,sy=1;if(f<t0){sy=1+.5*u;sx=1/sy;}else{const t=f-t0;const j=Math.exp(-t/8.5)*Math.abs(Math.sin(Math.PI*t/12));y=-.327*350-120*j;const w=Math.exp(-t/6)*Math.cos(t/2.1);sy=1-.42*w;sx=1+.38*w;vur[i]=Math.exp(-t/8)*Math.cos(t/2.6);}T(q.top[i],{x:q.ix[i],y:y+yy+34*(1-sy)*.6,sx,sy,o:f>=d?1:0});});
 q.en.her((i,u)=>{const d=dalga(f,112,u*.6);const g=pr(f,i*2.2,30+i*2.2,'gir'),b=i===3?vur[0]:i===5?vur[1]:i===4?(vur[0]+vur[1])*.4:0;return{x:.35*(1-g)*(i<2?-1:1),y:-.05*d+.004*salla(F,i)+.045*b,sy:(1+.05*d)*(1-.16*b),sx:1+.09*b,rz:.2*salla(F*.8,i*2)};});
 // editi,
 const ke=86,ka=104,ac=pr(f,ke,ke+7,'gir')-pr(f,ka,ka+16,'yay');T(q.ed,{x:0,y:196+30*(1-up),o:f>=54?1:0});const pem=f>=ka+3?1:0;
 q.Y.forEach((o,n)=>{const u=o.ust?1:-1,r=n>=2,bt=f<ke-2||f>ka+17;o.kes.style.clipPath=bt?'none':o.ust?'polygon(0 0,100% 0,100% 218px,0 372px)':'polygon(0 372px,100% 218px,100% 100%,0 100%)';T(o.s,{x:-u*52*ac+(f>=ke&&f<ka?-u*(f-ke)*.35:0),y:-u*12*ac,rz:u*-1.2*ac,o:bt&&!o.ust?0:r?pem:1-pem});o.y.her((i,v)=>{const t0=55+i*2,g=E.gir(kl((f-t0)/30)),y=E.yay(kl((f-t0)/36)),d=dalga(f,112,.4+v*.6);return{x:3.2*(1-g),kx:-24*(1-y),y:-.05*d+.004*salla(F,i+9),sy:1+.05*d,rz:.2*salla(F*.8,i*2+5),o:f>=t0?1:0};});});
 const bp=(f-ke+3)/9;T(q.bic,{x:kf(bp,[[0,1500],[1,-1500,'lin']]),y:kf(bp,[[0,-128],[1,128,'lin']]),rz:-4.9,o:bp>0&&bp<1?1:0});
 const sg=pr(f,70,84,'gir'),sc=pr(f,ka+4,ka+18,'cikY');T(q.sec,{s:mix(1.12,1,sg)+.1*sc,rz:-1.2*ac*.3,o:sg*(1-sc)});q.tut.forEach((t,i)=>T(t,{s:E.yay(kl((f-72-i)/18))}));q.cer.style.borderWidth='3px';
 T(q.im.e,{x:kf(f,[[62,980],[80,452,'gir'],[96,430,'yum'],[112,900,'cik']]),y:kf(f,[[62,420],[80,-186,'gir'],[98,-190,'yum'],[114,300,'cik']]),s:1.05*(1-.14*Math.exp(-((f-85)**2)/8)),o:ss(62,68,f)*(1-ss(108,114,f))});
 q.kiv.forEach((o,i)=>{const t=(f-ka-2)/34;if(t<=0||t>=1){O(o.e,0);return;}const g=E.gir(t);T(o.e,{x:o.x+Math.cos(o.a)*o.v*g,y:Math.sin(o.a)*o.v*g*.7+260*t*t,rz:o.r*t,s:1-ss(.55,1,t),o:1});});
 // ikinci çerçeve: en uygun + etiket + yapabilirim.
 const by=pr(f,148,186,'gir'),bs=kf(F,[[118,1],[352,1.045,'lin']]);const cc=pr(f,352,372,'cikY');T(q.Bk,{y:620*(1-by),s:bs*(1-.35*cc),o:f>=148&&f<374?1-ss(.5,1,cc):0});
 q.uy.her((i,u)=>{const t0=151+i*1.6,y=E.yay(kl((f-t0)/34));const g=E.gir(kl((f-186-u*22)/34)),d=dalga(f,180,u,.3,40),d2=dalga(f,322,u*.45,.2,30);return{y:.9*(1-y)-.07*d-.05*d2-.05*dalga(F,262,u*.45,.2,30)+.006*salla(F,i),rz:(i%2?1:-1)*12*(1-y)+.2*salla(F*.8,i*2),sy:1+.1*d+.05*d2,o:kl((f-t0)/5),w:kl(250+430*g+260*d,200,800)};});
 const t=f-196,du=E.yayY(kl(t/52)),aci=t>0?15*Math.exp(-t/42)*Math.cos(t/9.5)+1.1*Math.sin(t/31):15;T(q.et,{x:452,y:-880-760*(1-du),rz:aci*.42,o:t>0?1:0});T(q.tg,{rz:aci*.62});const v2=dalga(f,322,.6,.3,30);q.fy.her((i,u)=>({y:.02*Math.sin(F/9+i)*Math.exp(-t/60)-.05*dalga(f,322,.5+u*.4,.2,30),rz:.25*salla(F,i)}));
 q.el.ciz(kf(f,[[226,0],[322,1,[.42,.12,.5,.96]]]),{par:kf(f,[[322,-.2],[352,1.3,'yum']])});T(q.el.kok,{x:10,y:245+3*Math.sin(F/33),rz:-2.2+.25*Math.sin(F/41),s:1+.012*Math.exp(-(((f-324)/6)**2)),o:f>=226?1:0});
 // uçan kutular
 q.g.forEach((o,i)=>{const t0=156+i*5,g=E.gir(kl((f-t0)/50)),y=E.yay(kl((f-t0)/46)),c=pr(f,346+i,366+i,'cikY');T(o.e,{x:o.x*pz(o.zz)*(1.5-.5*g)*(1+.55*c)+sal(F,190,16,o.s),y:o.y*pz(o.zz)*(1.5-.5*g)*(1+.5*c)+sal(F,150,15,o.s*2),z:o.zz*(1-c)+500*c,rz:-12+24*((o.n*37%10)/10)+sal(F,170,7,o.s),ry:sal(F,130,22,o.s),rx:sal(F,160,14,o.s+1),s:Math.max(.001,y),o:f>=t0?1-ss(.7,1,c):0,b:o.zz<-500?3.5:o.zz<-350?1.6:0});});
 // son nokta damlası ekranı boyar
 const nx=(q.el.j.nokta.at(-1)[0]-.5)*q.el.gw,ny=245+(q.el.j.nokta.at(-1)[1]-.5)*q.el.hh;const zi=pr(f,346,372,'araX'),bu=pr(f,366,391,'cik');T(q.dam,{x:mix(nx*1.045+8,0,zi),y:mix(ny*1.045-32,0,zi)-330*Math.sin(Math.PI*zi),s:mix(.62,1.9,zi)+44*bu,sx:1-.16*Math.sin(Math.PI*zi*2),sy:1+.16*Math.sin(Math.PI*zi*2),o:f>=344?1:0});
}});
