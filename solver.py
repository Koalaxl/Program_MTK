"""
solver.py
Logika penyelesaian pertidaksamaan linear, harga mutlak, dan kuadrat.
Semua fungsi mengembalikan daftar interval (kiri, kanan, tertutup_kiri, tertutup_kanan).
"""

import math

import numpy as np

from interval_utils import KEBALIK, SEMUA_R, gabung_interval

EPS = 1e-12


# ==========================================
# LINEAR
# ==========================================

def selesaikan_linear(a, b, tanda, c):
    """Menyelesaikan ax + b (tanda) c."""
    if a == 0:
        benar = {"<": b < c, "<=": b <= c, ">": b > c, ">=": b >= c}[tanda]
        return list(SEMUA_R) if benar else []

    x = (c - b) / a
    if a < 0:
        tanda = KEBALIK[tanda]

    if tanda == "<":
        return [(-np.inf, x, False, False)]
    if tanda == "<=":
        return [(-np.inf, x, False, True)]
    if tanda == ">":
        return [(x, np.inf, False, False)]
    return [(x, np.inf, True, False)]


# ==========================================
# HARGA MUTLAK
# ==========================================

def selesaikan_mutlak(a, b, tanda, c):
    """Menyelesaikan |ax + b| (tanda) c."""
    if a == 0:
        benar = {
            "<": abs(b) < c, "<=": abs(b) <= c,
            ">": abs(b) > c, ">=": abs(b) >= c,
        }[tanda]
        return list(SEMUA_R) if benar else []

    x1 = (-c - b) / a
    x2 = (c - b) / a
    kiri, kanan = sorted([x1, x2])

    if tanda in ("<", "<="):
        if c < 0 or (c == 0 and tanda == "<"):
            return []
        tertutup = tanda == "<="
        return [(kiri, kanan, tertutup, tertutup)]

    # tanda > atau >=
    if c < 0:
        return list(SEMUA_R)

    if tanda == ">":
        return gabung_interval([
            (-np.inf, kiri, False, False),
            (kanan, np.inf, False, False),
        ])

    return gabung_interval([
        (-np.inf, kiri, False, True),
        (kanan, np.inf, True, False),
    ])


# ==========================================
# KUADRAT
# ==========================================

def _bersihkan(x):
    """Membulatkan galat floating point kecil dan menghilangkan -0.0."""
    x = round(float(x), 12)
    return 0.0 if x == 0 else x


def diskriminan(a, b, c_aksen):
    """D = b^2 - 4ac' (dengan c' = c - d)."""
    D = b * b - 4 * a * c_aksen
    return 0.0 if abs(D) < EPS else D


def akar_kuadrat(a, b, c_aksen):
    """
    Mengembalikan akar-akar ax^2 + bx + c' = 0 dalam urutan naik.
      D < 0  -> []
      D = 0  -> [x0]
      D > 0  -> [x1, x2] dengan x1 < x2
    """
    D = diskriminan(a, b, c_aksen)
    if D < 0:
        return []
    if D == 0:
        return [_bersihkan(-b / (2 * a))]

    akar_D = math.sqrt(D)
    x1 = (-b - akar_D) / (2 * a)
    x2 = (-b + akar_D) / (2 * a)
    x1, x2 = sorted([x1, x2])
    return [_bersihkan(x1), _bersihkan(x2)]


def selesaikan_kuadrat(a, b, c, tanda, d=0.0):
    """
    Menyelesaikan ax^2 + bx + c (tanda) d,
    yaitu ax^2 + bx + c' (tanda) 0 dengan c' = c - d.
    """
    c_aksen = c - d

    # Pengaman: bukan kuadrat lagi, turun menjadi linear bx + c' (tanda) 0
    if a == 0:
        return selesaikan_linear(b, c_aksen, tanda, 0)

    D = diskriminan(a, b, c_aksen)
    ingin_positif = tanda in (">", ">=")   # > / >= -> daerah (+), < / <= -> daerah (-)
    tertutup = tanda in ("<=", ">=")

    # --- D < 0: parabola tidak memotong sumbu-x, tanda sama dengan tanda a ---
    if D < 0:
        selalu_positif = a > 0
        if ingin_positif == selalu_positif:
            return list(SEMUA_R)
        return []

    # --- D = 0: parabola menyinggung sumbu-x di x0 (definit semi) ---
    if D == 0:
        x0 = akar_kuadrat(a, b, c_aksen)[0]
        semi_positif = a > 0               # a(x - x0)^2 >= 0 bila a > 0
        if ingin_positif == semi_positif:
            # Daerah yang diminta searah dengan tanda parabola
            if tertutup:
                return list(SEMUA_R)                       # >= 0 (a>0) atau <= 0 (a<0)
            return [(-np.inf, x0, False, False),
                    (x0, np.inf, False, False)]            # semua x kecuali x0
        # Daerah yang diminta berlawanan dengan tanda parabola
        if tertutup:
            return [(x0, x0, True, True)]                  # hanya titik singgung
        return []

    # --- D > 0: dua akar berbeda x1 < x2 ---
    x1, x2 = akar_kuadrat(a, b, c_aksen)
    daerah_luar_positif = a > 0            # di luar akar bertanda sama dengan a

    if ingin_positif == daerah_luar_positif:
        # Pilih daerah luar: x < x1 atau x > x2
        return gabung_interval([
            (-np.inf, x1, False, tertutup),
            (x2, np.inf, tertutup, False),
        ])

    # Pilih daerah dalam: x1 < x < x2
    return [(x1, x2, tertutup, tertutup)]