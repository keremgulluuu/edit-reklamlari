# Ses efektleri: her satır filmdeki gerçek bir hareket; zaman = kare (60 fps, 0'dan). python ses_listesi.py f1|f2 VIDEO
import json,os,sys,numpy as np
P=os.path.abspath('.').replace('\\','/'); KS=P+'/varlik/sfx/'; C=[]; r=np.random.default_rng(4)
def s(f,ad,rol,dB=0.,ank='start',et='',kes=None,**k):
    c=dict(t=round(float(max(f/60,0)),4),label=et or str(ad),role=rol,gain_db=round(float(dB),1),anchor=ank)
    if isinstance(ad,tuple): c['id']=ad[1]
    else:
        c['file']=f'{KS}{ad}.wav'; assert os.path.exists(c['file']),ad
    if kes: c['slice']=[round(float(kes[0]),3),round(float(kes[1]),3)]
    c.update(k); C.append(c)
L=lambda n:('L',n)
def wh(f,ad,dB,et,ank='peak',**k): s(f,ad,'whoosh',dB,ank,et,**k)
def pop(f,dB,et,p=0,pan=0,ad=2364): s(f,ad,'pop',dB,et=et,pitch=p,pan=pan)
def tik(f,dB,et='tıklama',pan=0): s(f,2585,'click',dB,et=et,pan=pan)
def say(a,b,n,dB,et,p0=0,p1=7,pan=0):
    for i in range(n): u=i/(n-1); s(a+(b-a)*(1-(1-u)**1.7),2568,'click',dB+2.5*np.sin(np.pi*u),et=et,pitch=round(p0+(p1-p0)*u),max_dur=.07,fade_out=.03,pan=pan)
def kart_wp(a):
    wh(a+8,1492,-3,'numara kartı gelir'); s(a+16,563,'hit',-7,'peak','kart oturur',max_dur=.9,fade_out=.5)
    for i in range(11): s(a+26+i*2.4,2568,'click',-13,et='rakam döner',pitch=i%4,max_dur=.07,fade_out=.03,pan=-.35+.07*i); s(a+42+i*2.4,2568,'click',-10,et='rakam oturur',pitch=2+i//2,max_dur=.07,fade_out=.03,pan=-.35+.07*i)
    s(a+78,L(72),'ui',-2,et='numara tamam'); s(a+80,871,'chime',-10,et='parıltı',fade_out=.9)
S1K=([0,60,115,146,166,205,345,400],[0,60,148,196,226,322,345,400])  # s01.js zaman eğrisi
esl=lambda f:float(np.interp(f,S1K[1],S1K[0]))
def f1():
    # açılış
    wh(9,L(32),-3,'dev yazıdan geri çekilme'); s(44,L(12),'hit',-5,'peak','En iyi oturur'); wh(60,L(29),-9,'editi gelir')
    s(76,1506,'whoosh',-4,'peak','bıçak iner'); s(79,2158,'hit',-7,'peak','yazı ikiye kesilir',max_dur=.7,fade_out=.4); pop(98,-6,'yazı birleşir',2,ad=2357); wh(148,1492,-3,'ikinci cümle'); wh(168,L(17),-10,'uygun')
    s(188,1530,'paper',-7,'peak','etiket düşer'); s(192,2152,'hit',-10,et='etiket sallanır',max_dur=.4); s(226,3194,'paper',-5,et='mürekkep yazar',kes=(.05,1.72),fade_out=.15); s(324,871,'chime',-9,et='yazı parlar',fade_out=.9); pop(330,-5,'nokta damlar',-3,ad=2925); wh(371,1465,-2,'pembe ekranı kaplar',ank='end')
    for c in C: c['t']=round(esl(c['t']*60)/60,4)
    # dört iş
    s(372,563,'hit',-5,'peak','ekran döner',max_dur=.9,fade_out=.5); wh(402,2604,-6,'video tüneli',max_dur=2.2); pop(428,-6,'bende',0,ad=2357); s(528,L(26),'pop',-8,et='nokta bölünür')
    for i,f in enumerate((536,574,624,664)): wh(f,1461,-10,'karo uçar',pan=(-.5,-.2,.2,.5)[i],pitch=i); pop(f+7,-6,'karo oturur',i*2,(-.5,-.2,.2,.5)[i])
    s(720,L(27),'riser',-9,'end','gerilim'); wh(720,1465,-1,'telefona dalış',ank='end')
    # dikey video
    s(720,L(24),'hit',-3,'peak','VURUŞ',fade_out=1.6,max_dur=3); wh(727,1492,-4,'ham çekim çarpar'); s(746,1436,'camera',-5,et='kamera odaklar',kes=(.13,.075)); s(750,1436,'camera',-5,et='kamera odaklar',kes=(.64,.075)); s(792,1434,'camera',-7,et='deklanşör')
    wh(838,L(29),-10,'soru gelir'); tik(866,-1,pan=.3); wh(898,2350,-6,'ışın duvarı tarar',max_dur=1.9,fade_out=.6)
    for i,f in enumerate((876,888,901,914)): s(f,2380 if i%2 else 2386,'paper',-14,et='duvar parçası',pan=.1+.1*i,max_dur=.35,fade_out=.15)
    pop(920,-7,'Gitti',0,-.4,2357); pop(931,-4,'oyuncu öne çıkar',-1,.2,2358); s(934,L(44),'ui',-10,et='temiz')
    wh(976,1471,-3,'şerit döner'); 
    for i,(f,p) in enumerate(((1024,.4),(1080,.4),(1140,.4))): wh(f,L(45),-6,'şerit kayar',pan=p,pitch=i)
    for i,f in enumerate((1050,1110,1170)): tik(f,-2,'sahne seçilir',.3); s(f+3,L(46),'ui',-6,et='seçildi',pitch=i*2); wh(f+4,168,-9,'arka plan yerine uçar',pitch=i)
    for i,f in enumerate((1056,1086,1116,1146)): pop(f+2,-10,'bilgi satırı',i,-.1)
    wh(1221,1490,-3,'katmanlar açılır'); wh(1232,2609,-10,'derinlik',max_dur=1.2,fade_out=.5)
    for i,f in enumerate((1250,1265,1280,1295)): s(f,L(66),'ui',-8,et='katman etiketi',pitch=i,pan=.45)
    wh(1443,1465,-3,'katmanlar kapanır',ank='end'); s(1444,L(13),'hit',-3,'peak','KAPANIŞ')
    for i,(f,p) in enumerate(((1456,-.2),(1504,.3),(1562,-.3),(1618,-.35))): wh(f,168,-9,'tutamak kayar',pan=p,pitch=i%2)
    pop(1476,-10,'Düz duvar',-2,-.5); s(1602,L(44),'ui',-8,et='Reklam çıktı',pan=.4); wh(1680,1492,-1,'çıkış',ank='end')
    # motion design
    s(1680,L(12),'hit',-3,'peak','karanlığa geçiş'); s(1684,2376,'paper',-9,et='eğri çizilir',fade_out=.2); tik(1702,-3,'tutamak',.2); wh(1718,168,-10,'eğri bükülür',pitch=-2); tik(1746,-6,'tutamak',.2); wh(1764,168,-9,'eğri bükülür',pitch=2)
    for i,f in enumerate((1808,1839,1875,1911,1947)): wh(f,(1492,1464,1490,1471,1464)[i],-3,'sayfaya uçuş',pan=(-.3,.3)[i%2]); s(f+9,L(65),'ui',-9,et='sayfa oturur',pitch=(0,2,4,5,7)[i])
    wh(1984,1465,-1,'sayfaya dalış',ank='end')
    s(1986,125,'foley',-3,et='süt dökülür',kes=(1.42,1.25),fade_in=.08,fade_out=.3); wh(1992,L(17),-8,'kahve açılır'); pop(2028,-7,'damga',-4,.4,2358)
    s(2090,1538,'whoosh',-1,'peak','araba geçer',max_dur=3.0,fade_out=.8); s(2096,L(13),'hit',-7,'peak','Gaza bas'); say(2076,2136,15,-15,'hız göstergesi',0,9,.4)
    wh(2164,L(33),-6,'top gelir'); s(2170,L(20),'hit',-12,'peak','sahaya geçiş',max_dur=.6,fade_out=.3)
    for i,f in enumerate((2191,2225,2257)): s(f,2083,'hit',-2+i,'peak','top seker',max_dur=.5,fade_out=.2)
    for i,f in enumerate((2174,2189,2204,2219,2234,2249)): s(f,1061,'click',-9,et='son saniyeler',kes=(.4,.12),pitch=i)
    wh(2284,1471,-1,'duvara çekilme'); wh(2310,L(45),-8,'yazı'); wh(2508,1461,-8,'harfler dalgalanır'); wh(2500,2609,-13,'duvar kayar',max_dur=1.4,fade_out=.6); wh(2637,1465,-1,'her şey noktaya çekilir',ank='end'); s(2639,L(26),'pop',-2,et='nokta')
    # karikatür
    s(2643,3194,'paper',1,et='kalem çizer',kes=(.04,.85),fade_out=.08); s(2677,2369,'paper',0,et='kalem yazar',kes=(.04,.55),fade_out=.08); s(2706,2376,'paper',0,et='alt çizgi',kes=(.04,.4),fade_out=.08)
    for i in range(5): pop(2694+i*4,-9,'harf boyanır',i,-.4+.2*i)
    wh(2752,1492,-7,'başlık uçar')
    wh(2760,1490,-4,'sayfa çıkar',ank='end'); s(2768,1105,'paper',-3,'peak','kâğıt gelir'); s(2758,3011,'paper',1,et='kalem karalar',kes=(.03,1.0),fade_out=.1); s(2790,3194,'paper',-1,et='kalem boyar',kes=(.95,.5),fade_out=.1)
    s(2820,2894,'pop',-6,et='kâğıttan zıplar'); s(2832,1104,'paper',-5,'peak','kâğıt düşer')
    for i in range(8): pop(2836+i*7,-13,'karalama belirir',i%5,(-.7,-.3,.3,.7)[i%4])
    s(2851,2894,'pop',-9,et='canavar',pitch=-5,pan=-.5); s(2881,2894,'pop',-9,et='kahve bardağı',pitch=4,pan=.5); s(2908,2263,'voice',-13,et='çocuk gülüşü',fade_out=.2); wh(3000,1492,-3,'çapraz geçiş',ank='end')
    for i,f in enumerate((2984,3080,3160)): 
        if i: wh(f-3,1464,-5,'yeni çekim',pan=.4 if i%2 else -.4)
        wh(f+22,2350,-10,'çizgi filme döner',max_dur=1.0,fade_out=.4,pitch=i); s(f+24,2369,'paper',-9,et='kalem sürtünür',kes=(.05,.5),fade_out=.1); s(f+58,867,'chime',-13,et='çizgi film oldu',max_dur=1.0,fade_out=.5,pitch=i)
    wh(3246,1471,-3,'robot sahnesi'); s(3256,3117,'foley',-7,et='robot kolu',max_dur=1.2,fade_out=.4); s(3292,3180,'foley',-10,et='robot çalışır',max_dur=.8,fade_out=.3); s(3336,563,'hit',-6,'peak','robot yere iner',max_dur=.7,fade_out=.4)
    for i,f in enumerate((3360,3390)): s(f,3117,'foley',-12,et='robot dans',max_dur=.4,fade_out=.2,pitch=2+i*2)
    wh(3412,1490,-5,'robot çıkar'); s(3436,1105,'paper',-1,'peak','çizgi roman sayfası',pitch=-3)
    for i in range(4): wh(3428+i*15,1461,-12,'panel uçar',pan=(-.5,.5)[i%2],pitch=i); s(3433+i*15,2152,'hit',-8,et='panel oturur',max_dur=.35,pan=(-.5,.5)[i%2],pitch=i)
    s(3462,1538,'whoosh',-7,'peak','VINNN',kes=(.95,.75),fade_in=.1,fade_out=.3,pan=.5,pitch=3); s(3468,2894,'pop',-7,et='HOP',pan=-.5,pitch=2); pop(3480,-3,'konuşma balonu',0,0,2358); s(3500,3194,'paper',-1,et='çizeyim yazılır',kes=(.05,.75),fade_out=.12); s(3542,871,'chime',-9,et='yazı parlar',fade_out=.8); wh(3600,1490,-3,'sayfa çıkar',ank='end')
    # yapay zekâ
    wh(3608,L(17),-7,'istem kutusu'); 
    for i in range(12): s(3617+i*5.2,1392,'click',-3,et='klavye',kes=((.28,.09),(.42,.09),(.52,.1),(.74,.09),(1.02,.1),(1.22,.09),(1.42,.09),(1.52,.09),(1.98,.09),(2.32,.1),(2.4,.1),(.9,.1))[i],pan=-.2+.03*i)
    for i in range(4): pop(3632+i*13,-11,'seçenek',i*2,-.4+.27*i)
    tik(3696,0,'gönder',.3); wh(3712,2350,-4,'fikir videoya akar',max_dur=1.8,fade_out=.6); s(3712,2595,'foley',-15,et='karıncalanma',max_dur=.6,fade_out=.3,lowpass=6000); s(3766,871,'chime',-7,et='video doğar',fade_out=.9); s(3768,L(44),'ui',-6,et='hazır')
    for i,f in enumerate((3726,3750)): wh(f+5,L(29),-11,'söz',pan=-.4,pitch=i)
    pop(3782,-7,'Fikrin yeter',0,-.4,2357)
    for i,f in enumerate((3842,3872,3902)): wh(f+4,(1492,1461,1461)[i],-4,'reels kartı',pan=(0,-.5,.5)[i]); say(f+8,f+50,12,-14,'izlenme sayar',i*2,8+i*2,(0,-.5,.5)[i])
    wh(3974,2604,-3,'yörünge açılır',max_dur=2.2); say(3968,4044,26,-10,'toplam izlenme',0,12); s(4046,L(35),'ui',-1,et='2.190.000+'); s(4047,867,'chime',-8,et='parıltı',fade_out=.7); s(4088,L(16),'riser',-10,'end','gerilim'); wh(4088,1465,-1,'içine dalış',ank='end')
    wh(4094,L(33),-7,'telefon oturur'); pop(4114,-6,'satışa döner',0,.3,2357)
    for i in range(7): s(4111+i*30,L(39),'ui',-7,et='yeni sipariş',pitch=min(i,5),pan=.15); s(4118+i*30,2003,'foley',-7,et='para',max_dur=.4,fade_out=.15,pitch=min(i,5),pan=.3)
    say(4126,4282,22,-17,'mutlu bebek sayar',0,9,.5); s(4285,L(44),'ui',-6,et='4.500+',pan=.5); wh(4324,1492,-2,'yana geçiş',ank='end')
    wh(4328,1471,-4,'eğri yükselir'); s(4545,L(15),'riser',-11,'end','tırmanış')
    for i in range(9): s(4350+i*22,1989,'hit',-4,'peak','kutu sepete düşer',max_dur=.5,fade_out=.2,pitch=i*.5); s(4353+i*22,1993,'foley',-8,et='kasa',max_dur=.6,fade_out=.25,pitch=i*.7,pan=.25)
    s(4446,L(13),'hit',-8,'peak','kasa dolar'); wh(4562,1465,-2,'çıkış',ank='end')
    # fiyat
    pop(4568,-6,'Peki ya',0,0,2358); s(4588,563,'hit',-7,'peak','fiyatı',max_dur=.8,fade_out=.5); s(4606,2894,'pop',-10,et='soru işareti',pitch=-2,pan=.4); wh(4656,L(29),-7,'yazı çıkar'); wh(4672,1471,-4,'sürgüler gelir')
    tik(4703,-1,'kalite tutamağı',-.5); say(4706,4742,12,-9,'kalite yükselir',0,12,-.5); wh(4730,1464,-6,'kalite yükselir'); s(4744,L(44),'ui',-2,et='4K',pan=-.4); s(4745,867,'chime',-8,et='yıldızlar',fade_out=.7,pan=-.4)
    tik(4775,-1,'fiyat tutamağı',.5); say(4778,4814,12,-9,'fiyat düşer',10,-3,.5); s(4816,L(12),'hit',-8,'peak','en altta'); s(4818,2003,'foley',-8,et='para',max_dur=.5,fade_out=.2,pan=.5); wh(4918,1490,-5,'panel çıkar')
    s(4926,L(13),'hit',-3,'peak','En iyisi'); wh(4956,1530,-3,'etiket sallanarak iner'); s(4962,2152,'hit',-6,et='etiket',max_dur=.5); s(4966,1993,'foley',-9,et='para',max_dur=.6,fade_out=.3); wh(5044,1465,-1,'aşağı dalış',ank='end')
    # kapanış
    s(5044,L(24),'hit',-3,'peak','GÖKYÜZÜ',fade_out=1.8,max_dur=3.2); s(5040,2658,'ambience',-13,et='rüzgâr',kes=(4,10.9),fade_in=.5,fade_out=1.5); wh(5070,L(31),-9,'En iyi edit'); wh(5106,L(31),-8,'En uygun fiyat')
    for i,f in enumerate((5135,5196,5262,5330,5396)): s(f,1331,'ambience',-14,et='balon alevi',kes=(1+.9*i,.8),fade_in=.12,fade_out=.45,pan=(-.5,.5,-.2,.6,-.6)[i],lowpass=4500)
    wh(5266,1461,-7,'Videonu gönder'); pop(5334,-5,'gerisi bende',0,0,2357); wh(5402,L(29),-8,'geçiş'); kart_wp(5418); tik(5570,1,'karta basılır',.2); s(5573,L(44),'ui',-5,et='onay'); s(5640,939,'chime',-12,et='son çın',max_dur=1.0,fade_out=.7)
def f2():
    B=28
    s(0,L(12),'hit',-3,'peak','açılış')
    for i in range(12): s(i*B,1061,'click',-4,et='saat tıklar',kes=(.4,.16),pitch=0 if i%2 else -2)
    pop(8,-5,'Bekle',0,0,2357)
    for i in range(5): s(20+i*17,(L(56),L(70))[i%2],'ui',-7,et='mesaj',pan=(-.5,.5,-.5,.5,0)[i],pitch=i%3)
    wh(108,L(29),-6,'geçiş'); s(114,563,'hit',-7,'peak','Öde',max_dur=.8,fade_out=.4)
    for i in range(6): s(124+i*13,1104,'paper',-3,'peak','fatura düşer',pan=-.6+.24*i,pitch=i%3); s(128+i*13,2003,'foley',-10,et='para',max_dur=.4,fade_out=.15,pitch=-i,pan=-.6+.24*i)
    wh(222,L(29),-6,'geçiş'); wh(232,1461,-7,'Revize iste')
    for i in range(6): s(236+i*14,L(65),'ui',-6,et='yeni dosya',pan=(-.6,.6,-.6,.6,0,0)[i],pitch=i)
    s(338,L(12),'hit',-4,'peak','Bir daha bekle'); s(342,1063,'click',-4,et='saat hızlanır',kes=(0,1.3),fade_in=.1,fade_out=.2); s(446,L(16),'riser',-5,'end','bunaltı'); wh(447,1465,0,'her şey içine çöker',ank='end')
    s(449,L(13),'hit',-8,'peak','KARANLIK',lowpass=900); s(452,2658,'ambience',-19,et='gece',kes=(20,3.4),fade_in=.5,fade_out=.8,lowpass=1800); wh(460,L(31),-12,'Ya editörün')
    for i in range(8): s(480+i*14,L(66),'ui',-13,et='video belirir',pan=(-.6,.6)[i%2],pitch=i%4); s(506+i*14,L(48),'ui',-10,et='hazır',pan=(-.6,.6)[i%2],pitch=i)
    wh(606,L(17),-8,'anahtar gelir'); s(623,2582,'click',4,et='anahtar basılır'); s(626,L(46),'ui',-2,et='AÇIK'); wh(672,1492,0,'limon ekranı kaplar',ank='end')
    # 1
    s(672,L(24),'hit',-3,'peak','VURUŞ',fade_out=1.4,max_dur=2.6); pop(676,-4,'1',0,-.3,2358); wh(682,L(29),-9,'Stilini öğret'); wh(780,L(45),-6,'başlık yukarı'); pop(774,-5,'çekirdek',-4,0,2358)
    for i in range(12): wh(828+i*8,168,-13,'video çekirdeğe akar',pitch=i%5,pan=(-.5,.5)[i%2]); s(838+i*8,2925,'pop',-11,et='yutar',pitch=i%6)
    wh(914,2350,-5,'çekirdek öğrenir',max_dur=1.6,fade_out=.6)
    for i in range(5): wh(915+i*14,1461,-10,'parça ayrışır',pan=(-.5,.5,-.6,.6,0)[i],pitch=i); pop(921+i*14,-6,'parça oturur',i*2,(-.5,.5,-.6,.6,0)[i])
    for i in range(5): s(932+i*4,L(66),'ui',-15,et='renk',pitch=i,pan=-.5)
    s(1000,L(44),'ui',-7,et='öğrendi'); wh(1120,1465,-2,'çıkış',ank='end')
    # 2
    s(1124,L(12),'hit',-4,'peak','2'); pop(1128,-5,'2',0,-.3,2358); wh(1166,1471,-5,'ham dosya gelir'); wh(1196,1490,-8,'panel kalkar'); wh(1222,L(33),-7,'dosya bırakılır'); s(1232,L(37),'ui',-1,et='bırakıldı'); s(1233,563,'hit',-8,'peak','oturur',max_dur=.6,fade_out=.3)
    wh(1246,2609,-13,'ses dalgası yayılır',max_dur=1.0,fade_out=.4)
    for i,f in enumerate((1257,1263,1269,1275,1281)): s(f,2158,'foley',-9,'peak','sessizlik kesilir',max_dur=.3,fade_out=.15,pitch=i,pan=-.4+.2*i)
    wh(1312,168,-9,'şerit yayılır'); 
    for i,f in enumerate((1274,1352,1464,1576)): s(f,L(48),'ui',0,et='madde tamam',pitch=i*2,pan=.4); pop(f+4,-9,'onay',i*2,.5)
    for i in range(6): pop(1347+i*7,-10,'altyazı parçası',i,-.5+.2*i)
    for i in range(3): wh(1464+i*14,1461,-8,'görüntü yerleşir',pitch=i,pan=-.4+.4*i); s(1472+i*14,2152,'hit',-10,et='oturur',max_dur=.3,pitch=i,pan=-.4+.4*i)
    s(1570,871,'chime',-9,et='müzik oturur',fade_out=.9); wh(1682,1492,-1,'yana geçiş',ank='end')
    # 3
    s(1684,L(24),'hit',-3,'peak','VURUŞ',fade_out=1.4,max_dur=2.6); pop(1690,-5,'3',0,-.3,2358); wh(1782,1471,-5,'çekim gelir'); s(1806,3194,'paper',-11,et='yazı',kes=(.05,.5),fade_out=.15)
    for i,f in enumerate((1876,1960,2044)): wh(f-3,(1492,1464,1492)[i],-2,'tarz değişir',pan=(.3,-.3,.3)[i]); s(f,L((13,12,13)[i]),'hit',-6,'peak','yeni tarz'); s(f+4,L(74),'ui',-7,et='seçici',pitch=i*2)
    for i,f in enumerate((1880,1900,1922)): s(f,563,'hit',-9,'peak','enerjik kelime',max_dur=.4,fade_out=.2,pitch=i*2)
    s(1908,2376,'paper',-6,et='ok çizilir',kes=(.05,.35),fade_out=.1,pan=.4); pop(1972,-6,'bilgi kartı',0,-.3,2357); s(2060,2894,'pop',-7,et='konuşma balonu',pan=.3)
    wh(2134,1490,-4,'dördü yan yana')
    for i in range(3): pop(2134+i*5,-8,'kare oturur',i*2,(-.4,.4,-.4)[i])
    wh(2244,2604,-3,'örnek duvarı',max_dur=2.0); pop(2270,-5,'öğretirsin',0,0,2357); wh(2355,1465,-1,'içine dalış',ank='end')
    # kıyas
    wh(2362,1492,-3,'iki taraf'); s(2380,L(12),'hit',-8,'peak','beklersin / hazır')
    for i in range(8): s(2414+i*28,1104,'paper',-5,'peak','takvim yaprağı',pan=-.6)
    for i in range(13):
        f=2387+i*28 if i<4 else 2499+(i-4)*14; s(f,2152,'hit',-9,et='video iner',max_dur=.35,pan=.5,pitch=i%6); s(f+3,L(62),'ui',-7,et='hazır',pan=.55,pitch=i)
    wh(2648,2604,-1,'limon taraf kaplar',max_dur=2.0)
    for i,f in enumerate((2660,2688,2716)): s(f,L((12,12,13)[i]),'hit',(-6,-5,-3)[i],'peak',('Daha hızlı','Daha iyi','Tam senin gibi')[i],pitch=i*2)
    wh(2802,1490,-2,'çıkış',ank='end')
    # yol
    for i in range(5): s(2808+i*4,2152,'hit',-8,et='koli dizilir',max_dur=.35,pan=-.6+.3*i,pitch=i)
    s(2857,L(13),'hit',-2,'peak','YOK'); wh(2866,L(20),-5,'koliler savrulur')
    for i in range(3): s(2866+i*7,2386,'paper',-9,et='koli uçar',pan=(-.6,.6,0)[i],max_dur=.4,fade_out=.2)
    wh(2908,1471,-4,'harita açılır')
    for n,a in enumerate((2908,2992,3076)):
        wh(a+24,2350,-9,'yol çizilir',max_dur=1.2,fade_out=.5,pitch=n*2)
        for i,d in enumerate((16,24,32,44)): pop(a+d,-6,'durak',i*2+n,-.5+.33*i)
        s(a+50,L(48),'ui',-7,et='yol tamam',pitch=n*2)
    wh(3160,1490,-4,'harita iner')
    for i in range(3): wh(3170+i*42,1492,-5,'söz kartı',pan=(-.4,.4)[i%2]); s(3180+i*42,563,'hit',-8,'peak','kart oturur',max_dur=.6,fade_out=.3,pitch=i); s(3184+i*42,L(48),'ui',-6,et='söz',pitch=i*3)
    wh(3358,1465,-1,'yukarı çıkış',ank='end')
    # kapanış
    s(3360,L(24),'hit',-3,'peak','GÖKYÜZÜ',fade_out=1.8,max_dur=3.2); s(3358,2658,'ambience',-14,et='rüzgâr',kes=(30,11.1),fade_in=.5,fade_out=1.5); pop(3372,-5,'çekirdek',-4,0,2358); wh(3382,L(31),-9,'Bir kere kur'); pop(3408,-5,'hep senin',0,0,2357)
    for i in range(13): wh(3400+i*28,168,-15,'video doğar',pan=(-.6,.6,-.3,.3)[i%4],pitch=i%5)
    wh(3802,1492,-9,'son söz gelir')
    wh(3520,L(29),-8,'geçiş'); wh(3538,1461,-8,'Hangi tarzı'); pop(3570,-5,'onu kuralım',0,0,2357); wh(3690,L(29),-7,'geçiş'); kart_wp(3710); tik(3900,1,'karta basılır',.2); s(3903,L(44),'ui',-5,et='onay'); s(3921,L(13),'hit',-7,'peak','SON VURUŞ'); s(3922,939,'chime',-10,et='son çın',max_dur=1.7,fade_out=1.0)
ad=sys.argv[1]; MUZ=-6; (f1 if ad=='f1' else f2)(); C.sort(key=lambda c:c['t']); vid=os.path.abspath(sys.argv[2]).replace('\\','/')
json.dump(dict(video=vid,base_audio=[dict(file=f'{P}/cikti/muzik_{ad}.wav',keep_level=True,gain_db=MUZ),dict(file=f'{P}/cikti/voice_{ad}.wav',keep_level=True,gain_db=0)],cues=C),open(f'cikti/ses_{ad}.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print(len(C),'ses')
