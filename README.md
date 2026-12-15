# Bit Maskeleme Paneli

## 1. Proje Hakkında

Bu proje Python programlama dili kullanılarak hazırlanmış basit bir bit maskeleme uygulamasıdır.

Programda 8 farklı özelliğin açık veya kapalı olması bit işlemleri kullanılarak kontrol edilmektedir. Her özellik 1 bit ile temsil edilir.

Program gerçek donanımları kontrol etmez. Bit işlemlerinin çalışma mantığını göstermek amacıyla hazırlanmıştır.

## 2. Kullanılan Değişkenler

Programda `isimler` adında bir liste bulunmaktadır.

Bu listede kontrol edilecek özelliklerin isimleri tutulur:

- Güç
- Wi-Fi
- Bluetooth
- Kamera
- Mikrofon
- Hoparlör
- Klavye
- Fare

`sayi` değişkeni ise özelliklerin açık veya kapalı durumlarını tutar.

Program başlangıcında `sayi = 0` olduğu için bütün özellikler kapalıdır.

## 3. Kullanılan Fonksiyonlar

### goster(sayi)

Bu fonksiyon özelliklerin mevcut durumunu ekrana yazdırır.

`format(sayi, "08b")` komutu sayıyı 8 bitlik ikilik sistemde gösterir.

Daha sonra `for` döngüsü ile bütün bitler kontrol edilir.

`if sayi & (1 << i)` işlemi ile ilgili bitin açık mı kapalı mı olduğu anlaşılır.

### ac(sayi, no)

Bu fonksiyon seçilen özelliği açar.

`1 << no` işlemi seçilen bitin konumunu belirler.

Daha sonra OR (`|`) işlemi kullanılarak ilgili bit 1 yapılır.

### kapat(sayi, no)

Bu fonksiyon seçilen özelliği kapatır.

Önce `1 << no` ile ilgili bit belirlenir.

Ardından NOT (`~`) ve AND (`&`) işlemleri kullanılarak seçilen bit 0 yapılır.

### degistir(sayi, no)

Bu fonksiyon seçilen özelliğin durumunu değiştirir.

XOR (`^`) işlemi kullanılır.

Bit 0 ise 1, bit 1 ise 0 olur.

## 4. Kullanılan Bit İşlemleri

- **AND (&):** İki bit de 1 ise sonuç 1 olur.
- **OR (|):** Bitlerden en az biri 1 ise sonuç 1 olur.
- **XOR (^):** Bitler farklıysa sonuç 1 olur.
- **NOT (~):** Bitlerin tersini alır.
- **Shift (<<):** Bitleri sola kaydırır.

## 5. Programın Çalışma Mantığı

Programda `while True` döngüsü kullanılarak sürekli bir menü gösterilir.

Kullanıcı aşağıdaki seçeneklerden birini seçer:

1. Durumları göster
2. Özellik aç
3. Özellik kapat
4. Durumu değiştir
5. Çıkış

Kullanıcının seçimine göre ilgili fonksiyon çalıştırılır.

Özellik numarası 0 ile 7 arasında kontrol edilir. Geçersiz bir numara girilirse hata mesajı gösterilir.

Kullanıcı 5 seçeneğini seçtiğinde `break` komutu ile döngü sonlandırılır ve program kapanır.

## 6. Program Nasıl Çalıştırılır?

Bilgisayarda Python kurulu olmalıdır.

Programın bulunduğu klasörde terminal açılır ve şu komut yazılır:

`python bitmaskeleme.py`

## 7. Sonuç

Bu projede Python kullanılarak bit maskeleme yöntemi uygulanmıştır.

AND, OR, XOR ve NOT işlemleri kullanılarak 8 farklı özelliğin durumu kontrol edilmiştir.

Proje sayesinde bit düzeyindeki işlemlerin programlama içerisinde nasıl kullanılabildiği gösterilmiştir.
