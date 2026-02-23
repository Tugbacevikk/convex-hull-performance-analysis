import tkinter as tk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random
import time
import sys
import os
import math

# Aynı klasörü Python'a garanti tanıt
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from algoritmalar import kaba_kuvvet_convex_hull, graham_scan_convex_hull
from performanstesti import performans_testi_yap


class ConvexHullApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Convex Hull Performans Analizi")
        self.points = []

        # ----------------- KONTROL PANELİ -----------------
        frame = tk.Frame(root)
        frame.pack(pady=10)

        tk.Label(frame, text="Nokta Sayısı:").pack(side=tk.LEFT)

        self.point_entry = tk.Entry(frame, width=6)
        self.point_entry.insert(0, "100")
        self.point_entry.pack(side=tk.LEFT, padx=5)

        tk.Button(frame, text="Nokta Üret", command=self.generate_points)\
            .pack(side=tk.LEFT, padx=5)

        tk.Button(frame, text="Kaba Kuvvet", command=self.run_brute_force)\
            .pack(side=tk.LEFT, padx=5)

        tk.Button(frame, text="Graham Scan", command=self.run_graham_scan)\
            .pack(side=tk.LEFT, padx=5)

        tk.Button(frame, text="Performans Testi", command=self.run_performance)\
            .pack(side=tk.LEFT, padx=5)

        # ----------------- GRAFİK -----------------
        self.fig, self.ax = plt.subplots(figsize=(6, 5))
        self.canvas = FigureCanvasTkAgg(self.fig, master=root)
        self.canvas.get_tk_widget().pack()

    # ----------------- YARDIMCI -----------------
    def sort_clockwise(self, points):
        cx = sum(p[0] for p in points) / len(points)
        cy = sum(p[1] for p in points) / len(points)
        return sorted(points, key=lambda p: math.atan2(p[1] - cy, p[0] - cx))

    # ----------------- NOKTA ÜRET -----------------
    def generate_points(self):
        try:
            n = int(self.point_entry.get())
            if n < 3:
                raise ValueError
        except ValueError:
            self.draw_plot(title="Geçerli bir N (>=3) giriniz")
            return

        # Nokta sayısına göre ölçek dinamik ayarlanır
        max_coord = max(500, int(math.sqrt(n) * 50))

        self.points = [
            (random.randint(20, max_coord), random.randint(20, max_coord))
            for _ in range(n)
        ]

        self.draw_plot(title=f"Rastgele {n} Nokta")

    # ----------------- ÇİZİM -----------------
    def draw_plot(self, hull=None, title=""):
        self.ax.clear()

        if self.points:
            x, y = zip(*self.points)
            self.ax.scatter(x, y, color='black', s=15)

        if hull:
            hull = self.sort_clockwise(hull)
            hx, hy = zip(*(hull + [hull[0]]))
            self.ax.plot(hx, hy, 'r--', linewidth=2, label='Convex Hull')
            self.ax.legend()

        if self.points:
            xs, ys = zip(*self.points)
            margin = 20
            self.ax.set_xlim(min(xs) - margin, max(xs) + margin)
            self.ax.set_ylim(min(ys) - margin, max(ys) + margin)

        self.ax.set_title(title)
        self.canvas.draw()

    # ----------------- KABA KUVVET -----------------
    def run_brute_force(self):
        if not self.points:
            return

        start = time.perf_counter()
        hull = kaba_kuvvet_convex_hull(self.points)
        sure = time.perf_counter() - start

        self.draw_plot(
            hull,
            f"Kaba Kuvvet (O(N³)) | N={len(self.points)} | Süre: {sure:.6f} sn"
        )

    # ----------------- GRAHAM SCAN -----------------
    def run_graham_scan(self):
        if not self.points:
            return

        start = time.perf_counter()
        hull = graham_scan_convex_hull(self.points)
        sure = time.perf_counter() - start

        self.draw_plot(
            hull,
            f"Graham Scan (O(N log N)) | N={len(self.points)} | Süre: {sure:.6f} sn"
        )

    # ----------------- PERFORMANS -----------------
    def run_performance(self):
        performans_testi_yap()


if __name__ == "__main__":
    root = tk.Tk()
    app = ConvexHullApp(root)
    root.mainloop()
