# =============================================================================
# Ödev 3 — Kafe Gün Sonu Raporu (örnek çözüm, satır satır açıklamalı)
#
# "#" ile başlayan satırlar YORUMDUR: Python onları çalıştırmaz, sadece
# kodu okuyan insana bilgi verir. Her kod satırının üstünde, o satırın
# ne yaptığını anlatan bir açıklama bulacaksınız.
# =============================================================================


# -----------------------------------------------------------------------------
# HAZIR VERİLER (ödev metninde verilen satırlar)
# -----------------------------------------------------------------------------

# "kafe" adında bir SÖZLÜK oluşturuyoruz. Sözlük { } süslü parantezle yazılır
# ve "anahtar: değer" çiftlerinden oluşur. Bir değeri, anahtarını yazarak buluruz.
kafe = {
    # "ad" anahtarının değeri bir metin (str): kafenin adı.
    "ad": "Köşe Kafe",
    # "adres" anahtarının değeri BAŞKA BİR SÖZLÜK: sözlük içinde sözlük (iç içe yapı).
    # Böylece ilçe ve şehir bilgisini adres başlığı altında bir arada tutuyoruz.
    "adres": {"ilce": "Kadıköy", "sehir": "İstanbul"},
    # "personel" anahtarının değeri bir LİSTE: çalışanların adları.
    # Liste olduğu için daha sonra içine yeni isim ekleyebileceğiz.
    "personel": ["Ayla", "Murat"],
}  # Süslü parantez kapanınca sözlük tamamlanır.

# Menü sözlüğü: anahtar = ürün adı, değer = fiyatı (TL).
# Örneğin menu["çay"] yazınca 20 sonucunu alırız.
menu = {"çay": 20, "kahve": 55, "limonata": 45, "tost": 70, "kurabiye": 30}

# Stok sözlüğü: anahtar = ürün adı, değer = depoda kaç adet olduğu.
stok = {"çay": 200, "kahve": 80, "limonata": 40, "tost": 25, "kurabiye": 60}

# Satış sözlüğü: anahtar = ürün adı, değer = bugün kaç adet satıldığı.
# Dikkat: limonata burada YOK, yani bugün hiç limonata satılmamış.
satis = {"çay": 64, "kahve": 31, "tost": 18, "kurabiye": 22}

# Sabah vardiyasında gelen müşterilerin LİSTESİ. Listeler [ ] ile yazılır.
# Aynı kişi birden çok kez gelmiş olabilir (Ece ve Can iki kez geçiyor).
sabah = ["Ece", "Can", "Ali", "Ece", "Deniz", "Can", "Burak"]

# Akşam vardiyasında gelen müşterilerin listesi (Mert ve Ali iki kez geçiyor).
aksam = ["Ali", "Mert", "Ece", "Selin", "Mert", "Ali"]

# Sadakat kartı olan müşteriler bir KÜME olarak verilmiş.
# Küme de { } ile yazılır ama içinde "anahtar: değer" yoktur, sadece elemanlar vardır.
# Kümede aynı eleman iki kez bulunamaz ve elemanların bir sırası yoktur.
kart_sahipleri = {"Ece", "Ali", "Burak", "Zeynep", "Kerem"}

# Depodaki malzemelerin listesi (bazı malzemeler tekrar ediyor: ekmek, kaşar).
depo = ["ekmek", "kaşar", "süt", "ekmek", "domates", "un", "kaşar"]


# -----------------------------------------------------------------------------
# A) KAFE BİLGİLERİ VE MENÜ
# -----------------------------------------------------------------------------

# input() kullanıcıya soruyu yazar ve klavyeden girilen yazıyı METİN olarak döndürür.
# .strip() yazının başındaki ve sonundaki gereksiz boşlukları siler: "  selin " -> "selin"
# .title() her kelimenin ilk harfini büyük yapar: "selin" -> "Selin"
# Sonuç "yeni_personel" değişkenine kaydedilir.
yeni_personel = input("Bugün işe başlayan personel: ").strip().title()

# kafe["personel"] bize sözlüğün içindeki personel LİSTESİNİ verir.
# .append(...) bu listenin SONUNA yeni bir eleman ekler.
# Sonuç: ["Ayla", "Murat", "Selin"]
kafe["personel"].append(yeni_personel)

# .update({...}) birden fazla anahtarı TEK SEFERDE günceller.
# Kahvenin fiyatı 55'ten 60'a, kurabiyenin fiyatı 30'dan 35'e çıkar.
# (Anahtar sözlükte yoksa update onu yeni olarak ekler.)
menu.update({"kahve": 60, "kurabiye": 35})

# "+= 5" demek "mevcut değerin üzerine 5 ekle" demektir.
# Yani menu["çay"] = menu["çay"] + 5 ile aynıdır: 20 -> 25
menu["çay"] += 5

# Kullanıcıdan yeni ürünü tek satırda "ad;fiyat;stok" biçiminde istiyoruz.
# .split(";") metni her ";" işaretinden böler ve parçalardan bir LİSTE yapar.
# Örnek: " sahlep ; 50 ; 30"  ->  [" sahlep ", " 50 ", " 30"]
parca = input("Yeni ürün (ad;fiyat;stok): ").split(";")

# parca[0] listenin ilk elemanıdır (Python saymaya 0'dan başlar): ürün adı.
# .strip() boşlukları siler, .lower() tüm harfleri küçük yapar: " Sahlep " -> "sahlep"
yeni_urun = parca[0].strip().lower()

# parca[1] ikinci parça: fiyat. input'tan gelen her şey metin olduğu için
# float() ile ondalıklı SAYIYA çeviriyoruz: " 50 " -> 50.0
# Sonra menu[yeni_urun] = ... ile sözlüğe YENİ bir anahtar-değer çifti ekliyoruz.
# (Köşeli parantezle olmayan bir anahtara değer atamak, onu sözlüğe ekler.)
menu[yeni_urun] = float(parca[1])

# parca[2] üçüncü parça: stok adedi. Adet tam sayı olduğu için int() kullanıyoruz.
# Yeni ürünü stok sözlüğüne de ekliyoruz.
stok[yeni_urun] = int(parca[2])

# .pop("limonata") limonatayı menüden SİLER ve silinen değeri (fiyatını) geri verir.
# Bu fiyatı raporda göstermek için "kaldirilan_fiyat" değişkeninde saklıyoruz (45).
kaldirilan_fiyat = menu.pop("limonata")

# del, bir anahtarı sözlükten siler ama değeri geri vermez.
# Limonatanın stok bilgisine artık ihtiyacımız olmadığı için del yeterli.
del stok["limonata"]

# satis sözlüğünde "limonata" YOK. Normalde olmayan bir anahtarı silmek hata verir.
# pop'a ikinci bir değer (0) verirsek, anahtar yoksa hata yerine bu değeri döndürür.
# Böylece program çökmez ve limonata_satis = 0 olur.
limonata_satis = satis.pop("limonata", 0)


# -----------------------------------------------------------------------------
# B) SATIŞLAR VE STOK
# -----------------------------------------------------------------------------

# "-=" mevcut değerden çıkarır. Çayın stoğundan satılan çay adedini düşüyoruz:
# stok["çay"] = 200 - 64 = 136
stok["çay"] -= satis["çay"]
# Kahvenin stoğundan satılan kahveyi düşüyoruz: 80 - 31 = 49
stok["kahve"] -= satis["kahve"]
# Tostun stoğundan satılan tostu düşüyoruz: 25 - 18 = 7
stok["tost"] -= satis["tost"]
# Kurabiyenin stoğundan satılan kurabiyeyi düşüyoruz: 60 - 22 = 38
stok["kurabiye"] -= satis["kurabiye"]

# Günlük ciro = her ürün için (satış adedi × güncel fiyat) toplamı.
# Uzun bir hesabı iki satıra bölmek için tamamını ( ) parantez içine aldık;
# parantez açık kaldığı sürece Python ifadenin bir sonraki satırda devam ettiğini anlar.
# 64×25 + 31×60 + 18×70 + 22×35 = 1600 + 1860 + 1260 + 770 = 5490
ciro = (satis["çay"] * menu["çay"] + satis["kahve"] * menu["kahve"]
        + satis["tost"] * menu["tost"] + satis["kurabiye"] * menu["kurabiye"])

# .values() sözlükteki tüm DEĞERLERİ verir: 64, 31, 18, 22
# sum() bunları toplar: 135 (bugün toplam satılan ürün adedi)
toplam_adet = sum(satis.values())

# max(satis) tek başına yazılsa ANAHTARLARI alfabetik karşılaştırırdı (yanlış olurdu).
# key=satis.get diyerek "her anahtarı, sözlükteki DEĞERİNE göre karşılaştır" diyoruz.
# Sonuç: en büyük satış değerine sahip ürünün ADI -> "çay"
en_cok_satan = max(satis, key=satis.get)

# Aynı mantıkla min(): stok değeri en küçük olan ürünün adını bulur -> "tost" (7 adet)
en_az_stok = min(stok, key=stok.get)

# Menüde fiyatı en yüksek olan ürünün adını bulur -> "tost" (70 TL)
en_pahali = max(menu, key=menu.get)

# Kullanıcıdan fiyatını öğrenmek istediği ürünün adını alıyoruz,
# boşlukları silip küçük harfe çeviriyoruz ki "Sahlep" ile "sahlep" aynı sayılsın.
sorgu = input("Fiyatı sorulan ürün: ").strip().lower()

# .get(anahtar, varsayılan): anahtar sözlükte VARSA değerini, YOKSA varsayılanı döndürür.
# menu["limonata"] yazsaydık hata alırdık; get sayesinde "menüde yok" yazısını alırız.
sorgu_fiyat = menu.get(sorgu, "menüde yok")


# -----------------------------------------------------------------------------
# C) MÜŞTERİLER (KÜMELER)
# -----------------------------------------------------------------------------

# set() bir listeyi KÜMEYE çevirir; küme tekrar eden elemanları otomatik siler.
# sabah listesindeki 7 isimden geriye 5 farklı isim kalır: Ece, Can, Ali, Deniz, Burak
s = set(sabah)
# Akşam listesindeki tekrarlar da silinir: Ali, Mert, Ece, Selin
a = set(aksam)

# "|" BİRLEŞİM işaretidir: iki kümedeki tüm elemanları (tekrarsız) bir araya getirir.
# Bugün kafeye gelen herkes: 7 farklı kişi
tum = s | a

# "&" KESİŞİM işaretidir: iki kümede de bulunan elemanları verir -> Ali, Ece
# sorted() sonucu alfabetik sıralı bir LİSTE olarak döndürür (kümelerin sırası yoktur).
iki_vardiya = sorted(s & a)

# "-" FARK işaretidir: s'de olup a'da OLMAYAN elemanlar -> yalnız sabah gelenler
# Sonuç: Burak, Can, Deniz
sadece_sabah = sorted(s - a)

# "^" SİMETRİK FARK işaretidir: iki kümeden yalnızca BİRİNDE olan elemanlar.
# (Hem sabah hem akşam gelenler hariç herkes.) len() ile kaç kişi olduğunu sayıyoruz: 5
tek_vardiya = len(s ^ a)

# Kart sahipleriyle bugün gelenlerin KESİŞİMİ: kartı olup bugün gelenler -> Ali, Burak, Ece
kartli_gelen = sorted(kart_sahipleri & tum)

# Kart sahiplerinden bugün gelenleri ÇIKARINCA: kartı olup bugün gelmeyenler -> Kerem, Zeynep
kartli_gelmeyen = sorted(kart_sahipleri - tum)

# Tost için gereken malzemeleri bir küme olarak yazıyoruz.
tost_malzeme = {"ekmek", "kaşar", "domates"}

# "<=" kümelerde ALT KÜME kontrolüdür: soldaki kümenin TÜM elemanları
# sağdaki kümede var mı? Depo listesini önce set() ile kümeye çeviriyoruz.
# Hepsi varsa True, en az biri eksikse False döner. Burada sonuç: True
tost_yapilir = tost_malzeme <= set(depo)


# -----------------------------------------------------------------------------
# D) KAMPANYA FİYAT LİSTESİ
# -----------------------------------------------------------------------------

# .copy() sözlüğün AYRI bir kopyasını oluşturur.
# Eğer "kampanya = menu" yazsaydık iki isim AYNI sözlüğü gösterirdi ve
# kampanyada yaptığımız değişiklik asıl menüyü de bozardı.
kampanya = menu.copy()

# Sadece kopyadaki kahve fiyatını 50 yapıyoruz; asıl menüde kahve 60 olarak kalır.
kampanya["kahve"] = 50


# -----------------------------------------------------------------------------
# RAPOR
# -----------------------------------------------------------------------------

# Raporun genişliğini bir değişkende tutuyoruz; değiştirmek istersek tek yerden değişir.
G = 48

# Boş bir print() ekrana boş bir satır yazar (girişlerle raporu ayırmak için).
print()

# Metni bir sayıyla çarpmak onu o kadar tekrar eder: "=" * 48 -> 48 tane "="
print("=" * G)

# f-string: başında f olan metinlerde { } içine yazılan ifadeler hesaplanıp yerine konur.
# kafe['ad'].upper() kafe adını büyük harfe çevirir: "KÖŞE KAFE"
# :^{G} ifadesi metni G (48) karakterlik alanın ORTASINA yerleştirir (^ = ortala).
print(f"{kafe['ad'].upper() + ' – GÜN SONU RAPORU':^{G}}")

# İç içe sözlükten değer almak için köşeli parantezleri art arda yazarız:
# kafe['adres'] adres sözlüğünü, kafe['adres']['ilce'] de onun içindeki ilçeyi verir.
# Sonuç "Kadıköy / İstanbul" yazısı ortalanarak yazdırılır.
print(f"{kafe['adres']['ilce'] + ' / ' + kafe['adres']['sehir']:^{G}}")

# Başlığın altına yine 48 tane "=" çiziyoruz.
print("=" * G)

# Bundan sonraki satırların hepsi aynı kalıbı kullanır:
#   {'Etiket':<20}  -> etiketi 20 karakterlik alana SOLA yaslar (< = sola)
#   {değer:>28}     -> değeri 28 karakterlik alana SAĞA yaslar  (> = sağa)
# 20 + 28 = 48, yani her satır raporun genişliğine tam oturur.

# ', '.join(liste) listedeki isimleri araya ", " koyarak tek bir metinde birleştirir:
# ["Ayla", "Murat", "Selin"] -> "Ayla, Murat, Selin"
print(f"{'Personel':<20}{', '.join(kafe['personel']):>28}")

# len(menu) sözlükteki anahtar (ürün) sayısını verir: 5
print(f"{'Menüdeki ürün sayısı':<20}{len(menu):>28}")

# Menüden kaldırılan ürünü ve daha önce pop ile sakladığımız eski fiyatını yazıyoruz.
# Dıştaki f-string'in içinde ikinci bir f-string kullandık; içteki önce hesaplanır.
print(f"{'Menüden kalkan':<20}{f'limonata ({kaldirilan_fiyat} TL)':>28}")

# Bugün satılan toplam ürün adedi: 135
print(f"{'Satılan ürün adedi':<20}{toplam_adet:>28}")

# :>25.2f -> sayıyı 25 karakterlik alana sağa yasla ve virgülden sonra 2 basamak göster.
# Ardından " TL" (3 karakter) gelir; 25 + 3 = 28 olduğu için hizalama bozulmaz.
print(f"{'Günlük ciro':<20}{ciro:>25.2f} TL")

# En çok satan ürünün adını ve yanına parantez içinde satış adedini yazıyoruz.
# satis[en_cok_satan] -> satis["çay"] -> 64. str() sayıyı metne çevirir ki
# "+" ile diğer metinlerle birleştirilebilsin: "çay (64)"
print(f"{'En çok satan':<20}{en_cok_satan + ' (' + str(satis[en_cok_satan]) + ')':>28}")

# Stoğu en az kalan ürün ve kalan adedi: "tost (7)"
print(f"{'En az stok':<20}{en_az_stok + ' (' + str(stok[en_az_stok]) + ')':>28}")

# Menüdeki en pahalı ürün ve fiyatı: "tost (70 TL)"
print(f"{'En pahalı':<20}{en_pahali + ' (' + str(menu[en_pahali]) + ' TL)':>28}")

# Kullanıcının sorduğu ürünün adı ve fiyatı (ya da "menüde yok" yazısı).
# sorgu_fiyat bazen sayı, bazen metin olabildiği için str() ile hep metne çeviriyoruz.
print(f"{'Sorgu: ' + sorgu:<20}{str(sorgu_fiyat):>28}")

# Müşteri bölümünü ayırmak için 48 tane "-" çiziyoruz.
print("-" * G)

# len(tum): bugün gelen farklı müşteri sayısı (birleşim kümesinin eleman sayısı): 7
print(f"{'Farklı müşteri':<20}{len(tum):>28}")

# Hem sabah hem akşam gelenler, virgülle birleştirilmiş: "Ali, Ece"
print(f"{'İki vardiyada da':<20}{', '.join(iki_vardiya):>28}")

# Yalnızca sabah gelenler: "Burak, Can, Deniz"
print(f"{'Yalnız sabah':<20}{', '.join(sadece_sabah):>28}")

# Vardiyalardan yalnızca birinde görünen kişi sayısı: 5
print(f"{'Tek vardiyada':<20}{tek_vardiya:>28}")

# Kartı olup bugün gelenler: "Ali, Burak, Ece"
print(f"{'Kartlı gelen':<20}{', '.join(kartli_gelen):>28}")

# Kartı olup bugün gelmeyenler: "Kerem, Zeynep"
print(f"{'Kartlı gelmeyen':<20}{', '.join(kartli_gelmeyen):>28}")

# True/False değerini hizalamak için str() ile metne çeviriyoruz: "True"
print(f"{'Tost yapılabilir mi?':<20}{str(tost_yapilir):>28}")

# Son bölümü ayıran çizgi.
print("-" * G)

# print'e virgülle ayrılmış birden fazla şey verince aralarına boşluk koyarak yazar.
# Kampanya kopyasında kahve 50, asıl menüde hâlâ 60: copy() sayesinde menü bozulmadı.
print("Kampanya kahve:", kampanya["kahve"], "| Normal kahve:", menu["kahve"])

# Güncel stok sözlüğünün tamamını yazdırıyoruz (satışlar düşülmüş, sahlep eklenmiş hali).
print("Stok:", stok)
