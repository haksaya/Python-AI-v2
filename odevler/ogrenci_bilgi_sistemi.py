# ============================================================
# MINI ÖĞRENCİ BİLGİ SİSTEMİ
# ============================================================
# Bu program kullanıcıdan öğrencinin temel bilgilerini alır.
# Daha sonra bu bilgileri düzenler ve ekrana yazdırır.


# ------------------------------------------------------------
# 1. AD BİLGİSİNİ ALMA
# ------------------------------------------------------------
# input() fonksiyonu klavyeden veri almaya yarar.
# strip() metodunun görevi, metnin başındaki ve sonundaki
# gereksiz boşlukları temizlemektir.
ad = input("Ad: ").strip()

# Ad boş bırakılırsa kullanıcıya uyarı yazdırılır.
if ad == "":
    print("Bu alan boş bırakılamaz!")
else:
    # capitalize() metodu ilk harfi büyük, kalan harfleri küçük yapar.
    ad = ad.capitalize()


# ------------------------------------------------------------
# 2. SOYAD BİLGİSİNİ ALMA
# ------------------------------------------------------------
soyad = input("Soyad: ").strip()

# Soyad boş bırakılırsa kullanıcıya uyarı yazdırılır.
if soyad == "":
    print("Bu alan boş bırakılamaz!")
else:
    # Soyadı uygun biçime getirir: örneğin YILMAZ -> Yılmaz
    soyad = soyad.capitalize()


# ------------------------------------------------------------
# 3. ÖĞRENCİ NUMARASI
# ------------------------------------------------------------
# Öğrenci numarası sayı gibi görünse de metin olarak saklanmalıdır.
# Bunun için int() kullanılmaz, str() çevirmeye de gerek yoktur.
ogrenci_no = input("Öğrenci No: ").strip()


# ------------------------------------------------------------
# 4. SINIF BİLGİSİNİ ALMA
# ------------------------------------------------------------
sinif = input("Sınıf: ").strip()


# ------------------------------------------------------------
# 5. YAŞ BİLGİSİNİ ALMA
# ------------------------------------------------------------
# Yaş bilgisi matematik işlemlerinde kullanılabileceği için
# input() ile alınan metin int() fonksiyonu ile tam sayıya çevrilir.
yas_metni = input("Yaş: ").strip()

# Boş değer girilmişse yaş olarak 0 atanır.
# Geçerli bir yaş girildiğinde bu bilgi tam sayıya çevrilir.
if yas_metni == "":
    yas = 0
else:
    yas = int(yas_metni)


# ------------------------------------------------------------
# 6. DERSLERİ ALMA VE AYRIŞTIRMA
# ------------------------------------------------------------
# Virgülle ayrılmış ders bilgisi tek bir metin olarak alınır.
ders_metni = input("Dersler: ").strip()

if ders_metni == "":
    print("Bu alan boş bırakılamaz!")
    dersler = []
else:
    # split(" ,") yerine split(",") virgüllerden ayırır.
    # Örneğin: "Matematik, Fizik, İngilizce"
    # listedeki dersler sırasıyla ayrılmış olur.
    dersler = ders_metni.split(",")

    # Her dersin başındaki ve sonundaki boşlukları temizle.
    # Ayrıca ilk harfi büyük, kalan harfleri küçük yap.
    if len(dersler) >= 1:
        dersler[0] = dersler[0].strip().capitalize()

    if len(dersler) >= 2:
        dersler[1] = dersler[1].strip().capitalize()

    if len(dersler) >= 3:
        dersler[2] = dersler[2].strip().capitalize()

    if len(dersler) >= 4:
        dersler[3] = dersler[3].strip().capitalize()

    if len(dersler) >= 5:
        dersler[4] = dersler[4].strip().capitalize()


# ------------------------------------------------------------
# 7. AD VE SOYADI BİRLEŞTİRME
# ------------------------------------------------------------
# İki metni birleştirmek için "+" operatörü kullanılabilir.
ad_soyad = ad + " " + soyad


# ------------------------------------------------------------
# 8. ÖĞRENCİ BİLGİ KARTINI YAZDIRMA
# ------------------------------------------------------------
print()
print("========================================")
print("          ÖĞRENCİ BİLGİ KARTI")
print("========================================")
print("Ad Soyad     : " + ad_soyad)
print("Öğrenci No   : " + ogrenci_no)
print("Sınıf        : " + sinif)
print("Yaş          : " + str(yas))
print("==============================")
print("EN SEVİLEN DERSLER")

# Örnek dersler ayrı ayrı yazdırılır.
# enumerate() ve for döngüsü kullanılmadığı için
# derslerin numaraları elle belirtilmiştir.
if len(dersler) >= 1:
    print("1. " + dersler[0])

if len(dersler) >= 2:
    print("2. " + dersler[1])

if len(dersler) >= 3:
    print("3. " + dersler[2])

if len(dersler) >= 4:
    print("4. " + dersler[3])

if len(dersler) >= 5:
    print("5. " + dersler[4])

print("========================================")


# ------------------------------------------------------------
# 9. İSTENEN EK METİN İŞLEMLERİ
# ------------------------------------------------------------
print()
print("Ek metin bilgileri:")

# len() fonksiyonu metindeki karakter sayısını verir.
print("Adın karakter sayısı: " + str(len(ad)))
print("Soyadın karakter sayısı: " + str(len(soyad)))

# Birleşik ad-soyad
print("Birleşik ad-soyad: " + ad_soyad)

# upper() bütün harfleri büyük yapar.
print("Soyadın büyük harfli hâli: " + soyad.upper())

# lower() bütün harfleri küçük yapar.
print("Adın küçük harfli hâli: " + ad.lower())
