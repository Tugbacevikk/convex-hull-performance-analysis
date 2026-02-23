import math

# =================================================
# KABA KUVVET (BRUTE FORCE) CONVEX HULL
# Zaman Karmaşıklığı: O(N^3)
# =================================================
def kaba_kuvvet_convex_hull(points):
    """
    Kaba Kuvvet (Brute Force) Convex Hull Algoritması

    Tüm nokta çiftleri (p, q) bir kenar adayı olarak seçilir.
    Diğer tüm noktaların bu doğruya göre konumu kontrol edilir.
    Eğer tüm noktalar doğrunun aynı tarafında kalıyorsa,
    (p, q) convex hull kenarıdır.

    Zaman Karmaşıklığı: O(N^3)
    """

    n = len(points)
    if n < 3:
        return points  # O(1)

    hull_points = set()  # Convex hull üzerinde olduğu tespit edilen noktalar

    # Her nokta çifti için kenar testi yapılır → O(N^2)
    for i in range(n):
        for j in range(i + 1, n):
            p, q = points[i], points[j]
            has_pos = False
            has_neg = False

            # Diğer tüm noktaların p-q doğrusuna göre konumu kontrol edilir → O(N)
            for k in range(n):
                if k == i or k == j:
                    continue

                # Cross product (yön testi)
                val = (q[0] - p[0]) * (points[k][1] - p[1]) - \
                      (q[1] - p[1]) * (points[k][0] - p[0])

                if val > 0:
                    has_pos = True
                elif val < 0:
                    has_neg = True

                # Eğer her iki tarafta da nokta varsa kenar olamaz
                if has_pos and has_neg:
                    break

            # Tüm noktalar aynı taraftaysa p ve q hull üzerindedir
            if not (has_pos and has_neg):
                hull_points.add(p)
                hull_points.add(q)

    hull = list(hull_points)

    # Görselleştirme için saat yönünde sıralama → O(H log H)
    if hull:
        cx = sum(p[0] for p in hull) / len(hull)
        cy = sum(p[1] for p in hull) / len(hull)
        hull.sort(key=lambda p: math.atan2(p[1] - cy, p[0] - cx))

    return hull


# =================================================
# GRAHAM SCAN CONVEX HULL
# Zaman Karmaşıklığı: O(N log N)
# =================================================
def graham_scan_convex_hull(points):
    """
    Graham Scan Convex Hull Algoritması

    1. En küçük y (eşitse x) koordinatlı nokta pivot olarak seçilir.
    2. Diğer noktalar pivot etrafında açısal olarak sıralanır.
    3. Stack (yığın) yapısı kullanılarak sağa dönüşler elenir.

    Zaman Karmaşıklığı:
    - Açısal sıralama: O(N log N)
    - Tarama ve eleme: O(N)
    - Toplam: O(N log N)
    """

    n = len(points)
    if n < 3:
        return points  # O(1)

    # Pivot seçimi → O(N)
    pivot = min(points, key=lambda p: (p[1], p[0]))

    # Pivot etrafında açısal sıralama → O(N log N)
    sorted_points = sorted(
        [p for p in points if p != pivot],
        key=lambda p: (
            math.atan2(p[1] - pivot[1], p[0] - pivot[0]),
            -((p[0] - pivot[0]) ** 2 + (p[1] - pivot[1]) ** 2)
        )
    )

    # Stack (yığın) başlangıcı
    hull = [pivot]

    # CCW (Counter-Clockwise) testi ile sağa dönüşleri eleme → O(N)
    for p in sorted_points:
        while len(hull) >= 2:
            o = hull[-2]
            a = hull[-1]

            val = (a[0] - o[0]) * (p[1] - o[1]) - \
                  (a[1] - o[1]) * (p[0] - o[0])

            # Saat yönü veya doğrusal dönüş varsa ele
            if val <= 0:
                hull.pop()
            else:
                break

        hull.append(p)

    return hull
