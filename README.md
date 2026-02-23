# Convex Hull Performans Analizi

Bu proje, **Convex Hull (Kapalı Çevrim)** problemini çözmek için iki farklı algoritmanın implementasyonunu ve performans karşılaştırmasını içermektedir:

- Kaba Kuvvet (Brute Force) Algoritması — O(N³)
- Graham Scan Algoritması — O(N log N)

Proje kapsamında:

- Grafiksel görselleştirme (Tkinter + Matplotlib)
- Deneysel performans analizi
- Teorik ve pratik zaman karmaşıklığı karşılaştırması
- Logaritmik ölçekte performans grafikleri

yer almaktadır.

---

## Problem Tanımı

Convex Hull (Kapalı Çevrim), düzlemde verilen bir nokta kümesini tamamen içine alan en küçük dışbükey çokgendir.

Bu proje, Algoritma Analizi ve Tasarımı dersi kapsamında:

- Big-O notasyonu ile teorik karmaşıklık analizi yapmak
- Algoritmaların gerçek çalışma sürelerini ölçmek
- Girdi boyutu arttıkça performans değişimini gözlemlemek

amacıyla geliştirilmiştir.

---

## Gerçekleştirilen Algoritmalar

### 1) Kaba Kuvvet (Brute Force) Algoritması

- Her nokta çifti potansiyel kenar olarak değerlendirilir.
- Diğer tüm noktaların doğruya göre aynı tarafta olup olmadığı kontrol edilir.
- Zaman Karmaşıklığı: **O(N³)**

---

### 2) Graham Scan Algoritması

- En küçük Y koordinatlı nokta pivot seçilir.
- Diğer noktalar kutupsal açıya göre sıralanır.
- Yığın (stack) yapısı kullanılarak sağa dönüşler elenir.
- Zaman Karmaşıklığı: **O(N log N)**

---

## Proje Yapısı

```
.
├── main.py
├── algoritmalar.py
├── performanstesti.py
└── README.md
```

- main.py → Grafik arayüz uygulaması
- algoritmalar.py → Convex Hull algoritmaları
- performanstesti.py → Performans analizi ve grafikler

---

## Özellikler

- Rastgele N adet nokta üretme
- Convex Hull görselleştirme
- Kaba Kuvvet ve Graham Scan karşılaştırması
- Çalışma süresi ölçümü
- Teorik ve deneysel karmaşıklık karşılaştırması
- Logaritmik performans analizi grafiği

---

## Performans Testi

Test edilen nokta sayıları:

- 100
- 500
- 1000
- 2000
- 5000

Her N değeri için:

- Birden fazla tekrar yapılır
- Ortalama süre alınır
- Teorik karmaşıklık ile karşılaştırılır
- Grafiksel olarak gösterilir

---

## Kullanılan Teknolojiler

- Python
- Tkinter
- Matplotlib
- NumPy

---

## Kurulum

Gerekli kütüphaneleri yükleyin:

```bash
pip install matplotlib numpy
```

Uygulamayı çalıştırın:

```bash
python main.py
```

---

## Kazanımlar

- Big-O zaman karmaşıklığı analizi
- Deneysel performans ölçümü
- Hesaplamalı geometri temelleri
- Algoritma optimizasyonu karşılaştırması
- Teorik ve pratik performans değerlendirmesi

---

## Yazar

Algoritma Analizi ve Tasarımı dersi kapsamında geliştirilmiştir.
