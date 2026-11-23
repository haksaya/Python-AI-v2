# Mini Öğrenci Bilgi Sistemi — Kısa Açıklama

Program, kullanıcıdan ad, soyad, öğrenci numarası, sınıf, yaş ve ders bilgilerini `input()` fonksiyonu ile alır.

- Yaş `int()` ile tam sayıya dönüştürülür.
- Ad ve soyad `capitalize()` ile biçimlendirilir.
- Öğrenci numarası `strip()` ile başındaki ve sonundaki boşluklardan temizlenir.
- Dersler virgüllerden ayrılır; her dersin başındaki ve sonundaki boşluklar temizlenir ve ilk harf büyük yapılır.
- Öğrenci bilgileri düzenli bir kart biçiminde ekrana yazdırılır.
- Ad ve soyadın karakter sayıları, birleşik ad-soyad, büyük/küçük harf hâlleri gösterilir.
- Boş bırakılan ad, soyad veya ders için kullanıcıya tekrar giriş yapılması söylenir.

Çalıştırmak için:

```bash
python odevler/ogrenci_bilgi_sistemi.py
```
