# Seslendirme metinleri: (başlar, biter, cümle). python kod/seslendirme_metni.py -> sure denetimi + seslendirme/ dosyalari
import re,os,sys
sys.stdout.reconfigure(encoding='utf8')
T='[excited, energetic commercial voice, fast confident pace]'; E='[energetic voice, fast pace]'
F1=[(0.3,6.2,'En iyi editi, en uygun fiyata yapabilirim! Lafta kalmasın, hemen göstereyim!'),
(6.4,8.8,'Nasıl bir video lazımsa, bende!'),
(8.8,12.0,'Dikey video, motion design, animasyon, yapay zekâ!'),
(12.0,14.0,'Sen sadece çek, evde bile olur!'),
(14.0,16.1,'Arka plan mı? Tek tıkla gitti!'),
(16.2,20.2,'Sahneni seç, ister laboratuvar, ister üretim bandı!'),
(20.3,24.0,'Bilgi kartıydı, altyazıydı, arka plandı, gerisi benim işim!'),
(24.1,28.0,'İçeri düz duvar girdi, dışarı televizyonluk reklam çıktı!'),
(28.0,30.1,E+' Her hareket, milim milim hesaplı!'),
(30.1,33.1,'Tanıtım filmi, hareketli yazı, su gibi akar!'),
(33.1,38.0,'Kahvenin kokusu ekrandan taşar, araban gaza basar, maçın nefes keser!'),
(38.2,43.9,'Logon, ürünün, uygulaman, hiçbiri yerinde durmaz, hepsi hareket eder!'),
(44.0,46.1,'Karikatür de var, animasyon da!'),
(46.1,50.0,'Çiz, canlansın! Kâğıttan fırlasın, karşında dans etsin!'),
(50.0,54.0,'Çektiğin video çizgi film olsun, izleyen gözünü alamasın!'),
(54.0,57.1,'Üç boyutlu karakter de olur, hem zıplar hem oynar!'),
(57.2,60.0,'Çizgi roman mı? Hayal et, çizeyim!'),
(60.1,64.0,E+' Aklındakini yaz, yapay zekâ çeksin! Kamera yok, set yok!'),
(64.1,68.0,'Sonuç ortada, tek hesapta iki milyon yüz doksan bin izlenme!'),
(68.1,72.0,'İzlenme satışa döner, dört bin beş yüzden fazla mutlu bebek!'),
(72.1,76.0,'Video izlenir, sipariş yağar, sepet taşar, kasa dolar!'),
(76.1,78.5,'Peki ya fiyatı? En güzel yanı da o!'),
(78.5,82.0,'Kalite en üstte, fiyat en altta, ikisi bir arada!'),
(82.0,84.2,'Yani en iyisi, en ucuza!'),
(84.4,88.0,E+' En iyi edit, en uygun fiyat, daha ne olsun!'),
(88.1,90.2,'Videonu gönder, gerisi bende!'),
(90.3,95.0,"WhatsApp'tan yaz, sıfır beş yüz beş, dokuz yüz elli dokuz, otuz beş, sıfır bir!")]
F2=[(0.1,1.9,'Her video için editör bekle,'),(1.9,3.8,'üstüne bir de para öde,'),(3.8,5.6,'beğenmezsen revize iste,'),(5.6,7.4,'sonra otur bir daha bekle!'),
(7.6,10.1,E+' Ya editörün, sen uyurken de çalışsaydı?'),(10.1,11.2,'Artık çalışıyor!'),
(11.2,13.4,'Bir! Yapay zekâya stilini öğret!'),(13.4,15.2,'Beğendiğin videoları göster,'),(15.2,18.6,'tarzını kapsın, rengini, yazını, temponu!'),
(18.7,20.7,'İki! Ham videonu bırak!'),(20.8,28.0,'Sessizlikler gitti, altyazın kelime kelime geldi, görüntüler tam yerine yerleşti, müzik bile oturdu!'),
(28.0,29.8,'Üç! Senin tarzında çıksın!'),(29.8,35.6,'İster belgesel olsun, ister enerjisi taşsın, ister sade kalsın, ister çizgi filme dönsün!'),
(35.6,37.4,'Aynı çekim, istediğin tarz!'),(37.4,39.3,'Ne istersen onu öğretirsin!'),
(39.4,44.2,'Editörde günlerce beklersin, kendi sisteminde videon çoktan hazır!'),(44.2,46.7,'Daha hızlı, daha iyi, tam senin gibi!'),
(46.7,48.5,E+' Öyle hazır paket falan yok!'),(48.5,51.8,'E-ticaretin mi var, YouTube kanalın mı, ajansın mı?'),(51.8,53.1,'Yol sana göre çizilir!'),
(53.1,56.2,'Dinlerim, kurarım, kullanmayı da öğretirim!'),
(56.3,58.9,'Sistemini bir kere kur, hep senin olsun!'),(59.0,61.6,'Hangi tarzı istersen, onu kuralım!'),
(61.8,67.0,"WhatsApp'tan yaz, sıfır beş yüz beş, dokuz yüz elli dokuz, otuz beş, sıfır bir!")]
def hece(s):
    s=re.sub(r'\[.*?\]','',s).replace('motion design','moşın dizayn').replace('YouTube','yutub').replace('WhatsApp','vatsap')
    return len(re.findall('[aeıioöuüâîûAEIİOÖUÜ]',s))
def sure(s,hiz):
    s=re.sub(r'\[.*?\]','',s).strip(); ic=s[:-1]; return hece(s)/hiz+.12*ic.count(',')+.28*len(re.findall('[!?.]',ic))
def ss(t): return f'{int(t//60)}:{t%60:04.1f}'
os.makedirs('seslendirme',exist_ok=True); md=['# Seslendirme metinleri ve oturacakları anlar\n','Süreler filmin kendi sahne aralıkları. Ses gelince cümleler bu aralıklara yerleştirilir.\n']
for ad,F,top in (('Edit hizmeti',F1,95.0),('Kendi edit sistemini kur',F2,67.2)):
    print('\n##',ad); md+=[f'\n## {ad}\n','| Başlar | Biter | Cümle |','|---|---|---|']
    for a,b,s in F:
        n,y=sure(s,6.3),sure(s,5.5); oran=n/(b-a); print(f'{ss(a)}-{ss(b)} {b-a:4.1f}sn hece {hece(s):2d} normal {n:4.1f} yavas {y:4.1f} doluluk {oran:.0%}'+('  <<< TASIYOR' if oran>1 else '  < bos' if oran<.62 else '')); md.append(f'| {ss(a)} | {ss(b)} | {re.sub(r"^.[a-z, ]+. ","",s) if s[0]=="[" else s} |')
    for h in (5.0,5.5,6.3,7.0):
        t=sum(sure(s,h) for *_,s in F)+.28*(len(F)-1); print(f'  {h} hece/sn, tek parça okunursa: {t:.1f} / {top} sn')
    metin=T+' '+' '.join(s for *_,s in F); open(f'seslendirme/{ad}.txt','w',encoding='utf8').write(metin+'\n'); print(len(metin),'harf')
open('seslendirme/zamanlar.md','w',encoding='utf8').write('\n'.join(md)+'\n')
