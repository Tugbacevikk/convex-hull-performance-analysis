import time
import random
import matplotlib.pyplot as plt
import numpy as np

from algoritmalar import (
    kaba_kuvvet_convex_hull,
    graham_scan_convex_hull
)


def performans_testi_yap():
    """
    Convex Hull algoritmalarının deneysel performans analizi

    - Graham Scan : O(N log N)
    - Kaba Kuvvet : O(N^3)

    Aynı veri seti üzerinde,
    her N değeri için birden fazla tekrar alınarak
    ortalama çalışma süreleri ölçülür.
    """

    # Test edilecek nokta sayıları
    n_degerleri = [100, 500, 1000, 2000, 5000]

    # Her N için tekrar sayısı (ortalama almak için)
    tekrar_sayisi = 5

    graham_scan_sureleri = []
    kaba_kuvvet_sureleri = []

    # ----------------- DENEY -----------------
    for n in n_degerleri:
        graham_toplam = 0.0
        kaba_toplam = 0.0

        for _ in range(tekrar_sayisi):
            # AYNI noktalar her iki algoritma için kullanılır
            points = [
                (random.randint(0, 10000), random.randint(0, 10000))
                for _ in range(n)
            ]

            # ---- Graham Scan ----
            start = time.perf_counter()
            graham_scan_convex_hull(points)
            graham_toplam += time.perf_counter() - start

            # ---- Kaba Kuvvet ----
            # O(N^3) olduğu için büyük N'de çalıştırılmaz
            if n <= 1000:
                start = time.perf_counter()
                kaba_kuvvet_convex_hull(points)
                kaba_toplam += time.perf_counter() - start

        # Ortalama süreler
        graham_scan_sureleri.append(graham_toplam / tekrar_sayisi)

        if n <= 1000:
            kaba_kuvvet_sureleri.append(kaba_toplam / tekrar_sayisi)
        else:
            kaba_kuvvet_sureleri.append(None)

    # ----------------- GRAFİKLER -----------------
    fig = plt.figure(figsize=(12, 10))

    ax1 = plt.subplot2grid((2, 2), (0, 0), colspan=2)
    ax2 = plt.subplot2grid((2, 2), (1, 0))
    ax3 = plt.subplot2grid((2, 2), (1, 1))

    # Kaba kuvvet için None değerleri ayıkla
    kaba_n = [n for n, s in zip(n_degerleri, kaba_kuvvet_sureleri) if s is not None]
    kaba_s = [s for s in kaba_kuvvet_sureleri if s is not None]

    # ---- 1. Grafik: Genel Karşılaştırma ----
    ax1.plot(
        n_degerleri,
        graham_scan_sureleri,
        'o-',
        linewidth=2,
        label='Graham Scan  O(N log N)'
    )
    ax1.plot(
        kaba_n,
        kaba_s,
        's-',
        linewidth=2,
        label='Kaba Kuvvet  O(N³)'
    )
    ax1.set_title("Algoritmaların Ortalama Çalışma Süreleri")
    ax1.set_xlabel("Nokta Sayısı (N)")
    ax1.set_ylabel("Süre (saniye)")
    ax1.legend()
    ax1.grid(True, linestyle='--', alpha=0.7)

    # ---- 2. Grafik: Graham Scan Teorik vs Deneysel ----
    theoretical = [n * np.log2(n) for n in n_degerleri]
    scale = np.mean(graham_scan_sureleri) / np.mean(theoretical)

    ax2.plot(
        n_degerleri,
        graham_scan_sureleri,
        'o-',
        label='Deneysel Sonuç'
    )
    ax2.plot(
        n_degerleri,
        [t * scale for t in theoretical],
        '--',
        label='Teorik O(N log N)'
    )
    ax2.set_title("Graham Scan: Teorik ve Deneysel Karşılaştırma")
    ax2.legend()
    ax2.grid(True)

    # ---- 3. Grafik: Logaritmik Ölçek ----
    ax3.semilogy(
        n_degerleri,
        graham_scan_sureleri,
        'o-',
        label='Graham Scan'
    )
    ax3.semilogy(
        kaba_n,
        kaba_s,
        's-',
        label='Kaba Kuvvet'
    )
    ax3.set_title("Logaritmik Ölçekte Performans Analizi")
    ax3.legend()
    ax3.grid(True)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    performans_testi_yap()

