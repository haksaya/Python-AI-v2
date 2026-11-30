# Ödev 2 — Kitap Kulübü Aylık Raporu (örnek çözüm)

kulup = input("Kulüp adı: ").strip().title()
ay = input("Ay: ").strip().title()

kitaplar = [
    ("Sefiller", "Victor Hugo", 1724),
    ("Nutuk", "Mustafa Kemal Atatürk", 640),
    ("Simyacı", "Paulo Coelho", 188),
    ("Kürk Mantolu Madonna", "Sabahattin Ali", 160),
]

# 2) Yeni kitap: "Ad;Yazar;Sayfa"
satir = input("Yeni kitap (Ad;Yazar;Sayfa): ")
parca = satir.split(";")
yeni = (parca[0].strip().title(), parca[1].strip().title(), int(parca[2]))
kitaplar.append(yeni)
kitaplar.insert(0, ("Beyaz Diş", "Jack London", 280))

# 3) Ödünç
odunc = kitaplar.pop(2)

# 4) Hatalı sayfa düzeltme (son kitap 16 sayfa eksik girilmiş)
ad_s, yazar_s, sayfa_s = kitaplar[-1]
kitaplar[-1] = (ad_s, yazar_s, sayfa_s + 16)

# 5) Sayfa listesi ve istatistikler
sayfalar = [kitaplar[0][2], kitaplar[1][2], kitaplar[2][2], kitaplar[3][2], kitaplar[4][2]]
toplam = sum(sayfalar)
ortalama = toplam / len(sayfalar)
en_kalin = kitaplar[sayfalar.index(max(sayfalar))]
en_ince = kitaplar[sayfalar.index(min(sayfalar))]
hafta, kalan = divmod(toplam, 150)
alfabetik = sorted(kitaplar)
ilk_ad, ilk_yazar, ilk_sayfa = alfabetik[0]
yazar_kisa = ilk_yazar.split()[0][0] + ". " + ilk_yazar.split()[-1]
uc_kalin = sorted(sayfalar, reverse=True)[:3]
kod = f"{(kulup[:3] + ay[:3]).upper()}-{len(kitaplar):02d}"

print()
print("=" * 48)
print(f"{kulup.upper() + ' – ' + ay.upper():^48}")
print(f"{'Aylık Okuma Raporu':^48}")
print("=" * 48)
print(f"{'Rapor kodu':<20}{kod:>28}")
print(f"{'Kitap sayısı':<20}{len(kitaplar):>28}")
print(f"{'Ödünç verilen':<20}{odunc[0]:>28}")
print(f"{'Toplam sayfa':<20}{toplam:>28}")
print(f"{'Ortalama sayfa':<20}{ortalama:>28.1f}")
print(f"{'En kalın':<20}{en_kalin[0] + ' (' + str(en_kalin[2]) + ')':>28}")
print(f"{'En ince':<20}{en_ince[0] + ' (' + str(en_ince[2]) + ')':>28}")
print(f"{'En kalın 3 (sayfa)':<20}{str(uc_kalin):>28}")
print(f"{'Alfabetik ilk':<20}{ilk_ad + ' / ' + yazar_kisa:>28}")
print(f"{'150 sayfa/hafta ile':<20}{f'{hafta} hafta {kalan} sayfa':>28}")
print("-" * 48)
print("Son eklenen:", kitaplar[-1])
print("Listede 'Nutuk' var mı?", "Nutuk" in [kitaplar[0][0], kitaplar[1][0], kitaplar[2][0], kitaplar[3][0], kitaplar[4][0]])
