# Mini Öğrenci Bilgi Sistemi — Kısa Açıklama

Bu program, kullanıcıdan aldığı bilgileri düzenleyip öğrenci bilgi kartı hâlinde ekrana yazdırır.

## Kullanılan temel komutlar

- `input()`: Klavyeden bilgi almaya yarar.
- `strip()`: Metnin başındaki ve sonundaki boşlukları siler.
- `capitalize()`: Metnin ilk harfini büyük, kalan harflerini küçük yapar.
- `int()`: Yazı hâlindeki sayıyı tam sayıya dönüştürür.
- `str()`: Sayıyı ekranda yazdırılabilen metne dönüştürür.
- `split(",")`: Virgülle ayrılmış dersleri liste hâline getirir.
- `upper()`: Metindeki bütün harfleri büyük yapar.
- `lower()`: Metindeki bütün harfleri küçük yapar.
- `len()`: Metindeki karakter sayısını verir.
- `if`: Bir koşulun doğru olup olmadığını kontrol eder.

## Kodun çalışma sırası

1. Kullanıcıdan ad alınır ve düzenlenir.
2. Kullanıcıdan soyad alınır ve düzenlenir.
3. Öğrenci numarası metin olarak alınır.
4. Sınıf bilgisi alınır.
5. Yaş bilgisi alınır ve tam sayıya çevrilir.
6. Dersler virgüllerden ayrılır.
7. Her dersin ilk harfi büyük yapılır.
8. Bilgiler düzenli bir kart şeklinde ekrana yazdırılır.
9. Ad ve soyadla ilgili ek metin işlemleri gösterilir.

## Kısaltılmış ve anlaşılır sürüm

Bu sürümde tekrar eden işlem için `def` fonksiyonu kullanılmamıştır. Dersleri yazdırmak için `for` döngüsü yerine `if` kontrolleri kullanılmıştır. Böylece kod, konu henüz öğrenilmediyse daha kolay anlaşılır hâle gelir.

## Çalıştırma

```bash
python odevler/ogrenci_bilgi_sistemi.py
```
