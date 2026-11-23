# Mini Öğrenci Bilgi Sistemi


def alan_al(metin):
    """Boş bırakılmayan bir metin bilgisi alır."""
    while True:
        bilgi = input(metin).strip()
        if bilgi:
            return bilgi
        print("Bu alan boş bırakılamaz!")


# Kullanıcıdan bilgileri al
ad = alan_al("Ad: ").capitalize()
soyad = alan_al("Soyad: ").capitalize()
ogrenci_no = alan_al("Öğrenci No: ").strip()
sinif = alan_al("Sınıf: ")

# Yaşı tam sayıya dönüştür ve geçerli bir değer al
while True:
    try:
        yas = int(input("Yaş: ").strip())
        break
    except ValueError:
        print("Lütfen yaş için geçerli bir tam sayı girin!")

# Virgülle ayrılmış dersleri listeye dönüştür
while True:
    ders_metni = input("Dersler: ").strip()

    if not ders_metni:
        print("Bu alan boş bırakılamaz!")
        continue

    dersler = [ders.strip().capitalize() for ders in ders_metni.split(",")]

    if all(dersler):
        break

    print("Bu alan boş bırakılamaz!")


ad_soyad = ad + " " + soyad

# Düzenli öğrenci bilgi kartını ekrana yazdır
print("\n========================================")
print("          ÖĞRENCİ BİLGİ KARTI")
print("========================================")
print(f"Ad Soyad     : {ad_soyad}")
print(f"Öğrenci No   : {ogrenci_no}")
print(f"Sınıf        : {sinif}")
print(f"Yaş          : {yas}")
print("==============================")
print("EN SEVİLEN DERSLER")

for sira, ders in enumerate(dersler, start=1):
    print(f"{sira}. {ders}")

print("========================================")

# İstenen ek metin işlemleri
print("\nEk metin bilgileri:")
print(f"Adın karakter sayısı: {len(ad)}")
print(f"Soyadın karakter sayısı: {len(soyad)}")
print(f"Birleşik ad-soyad: {ad_soyad}")
print(f"Soyadın büyük harfli hâli: {soyad.upper()}")
print(f"Adın küçük harfli hâli: {ad.lower()}")
