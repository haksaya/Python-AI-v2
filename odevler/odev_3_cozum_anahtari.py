# Ödev 3 — Kafe Gün Sonu Raporu (örnek çözüm)

kafe = {
    "ad": "Köşe Kafe",
    "adres": {"ilce": "Kadıköy", "sehir": "İstanbul"},
    "personel": ["Ayla", "Murat"],
}
menu = {"çay": 20, "kahve": 55, "limonata": 45, "tost": 70, "kurabiye": 30}
stok = {"çay": 200, "kahve": 80, "limonata": 40, "tost": 25, "kurabiye": 60}
satis = {"çay": 64, "kahve": 31, "tost": 18, "kurabiye": 22}
sabah = ["Ece", "Can", "Ali", "Ece", "Deniz", "Can", "Burak"]
aksam = ["Ali", "Mert", "Ece", "Selin", "Mert", "Ali"]
kart_sahipleri = {"Ece", "Ali", "Burak", "Zeynep", "Kerem"}
depo = ["ekmek", "kaşar", "süt", "ekmek", "domates", "un", "kaşar"]

# A) Kafe bilgileri ve menü
yeni_personel = input("Bugün işe başlayan personel: ").strip().title()
kafe["personel"].append(yeni_personel)
menu.update({"kahve": 60, "kurabiye": 35})
menu["çay"] += 5

parca = input("Yeni ürün (ad;fiyat;stok): ").split(";")
yeni_urun = parca[0].strip().lower()
menu[yeni_urun] = float(parca[1])
stok[yeni_urun] = int(parca[2])

kaldirilan_fiyat = menu.pop("limonata")
del stok["limonata"]
limonata_satis = satis.pop("limonata", 0)

# B) Satışlar ve stok
stok["çay"] -= satis["çay"]
stok["kahve"] -= satis["kahve"]
stok["tost"] -= satis["tost"]
stok["kurabiye"] -= satis["kurabiye"]

ciro = (satis["çay"] * menu["çay"] + satis["kahve"] * menu["kahve"]
        + satis["tost"] * menu["tost"] + satis["kurabiye"] * menu["kurabiye"])
toplam_adet = sum(satis.values())
en_cok_satan = max(satis, key=satis.get)
en_az_stok = min(stok, key=stok.get)
en_pahali = max(menu, key=menu.get)

sorgu = input("Fiyatı sorulan ürün: ").strip().lower()
sorgu_fiyat = menu.get(sorgu, "menüde yok")

# C) Müşteriler (kümeler)
s = set(sabah)
a = set(aksam)
tum = s | a
iki_vardiya = sorted(s & a)
sadece_sabah = sorted(s - a)
tek_vardiya = len(s ^ a)
kartli_gelen = sorted(kart_sahipleri & tum)
kartli_gelmeyen = sorted(kart_sahipleri - tum)
tost_malzeme = {"ekmek", "kaşar", "domates"}
tost_yapilir = tost_malzeme <= set(depo)

# D) Kampanya fiyat listesi
kampanya = menu.copy()
kampanya["kahve"] = 50

# Rapor
G = 48
print()
print("=" * G)
print(f"{kafe['ad'].upper() + ' – GÜN SONU RAPORU':^{G}}")
print(f"{kafe['adres']['ilce'] + ' / ' + kafe['adres']['sehir']:^{G}}")
print("=" * G)
print(f"{'Personel':<20}{', '.join(kafe['personel']):>28}")
print(f"{'Menüdeki ürün sayısı':<20}{len(menu):>28}")
print(f"{'Menüden kalkan':<20}{f'limonata ({kaldirilan_fiyat} TL)':>28}")
print(f"{'Satılan ürün adedi':<20}{toplam_adet:>28}")
print(f"{'Günlük ciro':<20}{ciro:>25.2f} TL")
print(f"{'En çok satan':<20}{en_cok_satan + ' (' + str(satis[en_cok_satan]) + ')':>28}")
print(f"{'En az stok':<20}{en_az_stok + ' (' + str(stok[en_az_stok]) + ')':>28}")
print(f"{'En pahalı':<20}{en_pahali + ' (' + str(menu[en_pahali]) + ' TL)':>28}")
print(f"{'Sorgu: ' + sorgu:<20}{str(sorgu_fiyat):>28}")
print("-" * G)
print(f"{'Farklı müşteri':<20}{len(tum):>28}")
print(f"{'İki vardiyada da':<20}{', '.join(iki_vardiya):>28}")
print(f"{'Yalnız sabah':<20}{', '.join(sadece_sabah):>28}")
print(f"{'Tek vardiyada':<20}{tek_vardiya:>28}")
print(f"{'Kartlı gelen':<20}{', '.join(kartli_gelen):>28}")
print(f"{'Kartlı gelmeyen':<20}{', '.join(kartli_gelmeyen):>28}")
print(f"{'Tost yapılabilir mi?':<20}{str(tost_yapilir):>28}")
print("-" * G)
print("Kampanya kahve:", kampanya["kahve"], "| Normal kahve:", menu["kahve"])
print("Stok:", stok)
