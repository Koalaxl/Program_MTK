"""
helper_teks.py
Helper penulisan LaTeX, pembanding tanda, pencarian faktor p dan q,
serta pemilihan titik uji untuk pertidaksamaan linear, mutlak, dan kuadrat.
"""

import math
from fractions import Fraction

import numpy as np

from interval_utils import format_angka

TOLERANSI = 1e-9


# ==========================================
# PENULISAN LATEX
# ==========================================

def tex(t):
    """Tanda pertidaksamaan dalam format LaTeX."""
    return {"<": "<", "<=": r"\le", ">": ">", ">=": r"\ge"}[t]


def kurung(x):
    """Angka negatif dibungkus kurung, misalnya -3 menjadi (-3)."""
    return f"({x:g})" if x < 0 else f"{x:g}"


def suku(a, b):
    """Menulis ax + b dengan rapi, misalnya 2x - 1, -x + 3, atau x."""
    if a == 0:
        return f"{b:g}"
    s = "x" if a == 1 else "-x" if a == -1 else f"{a:g}x"
    if b > 0:
        s += f" + {b:g}"
    elif b < 0:
        s += f" - {abs(b):g}"
    return s


def suku_kuadrat(a, b, c):
    """Menulis ax^2 + bx + c dengan rapi, misalnya x^2 - 5x + 6 atau -2x^2 + 8."""
    bagian = []
    for koef, variabel in ((a, "x^2"), (b, "x"), (c, "")):
        if koef == 0:
            continue
        if variabel and abs(koef) == 1:
            teks = variabel
        else:
            teks = f"{abs(koef):g}{variabel}"
        bagian.append((koef < 0, teks))

    if not bagian:
        return "0"

    negatif, teks = bagian[0]
    hasil = ("-" if negatif else "") + teks
    for negatif, teks in bagian[1:]:
        hasil += (" - " if negatif else " + ") + teks
    return hasil


def angka_tex(x):
    """
    Angka dalam LaTeX: bilangan bulat ditulis biasa, pecahan sederhana
    ditulis \\frac{p}{q}, selain itu dibulatkan (untuk akar irasional).
    """
    if abs(x - round(x)) < TOLERANSI:
        n = int(round(x))
        return "0" if n == 0 else str(n)

    pecahan = Fraction(x).limit_denominator(1000)
    if abs(float(pecahan) - x) < TOLERANSI:
        tanda = "-" if pecahan < 0 else ""
        return rf"{tanda}\frac{{{abs(pecahan.numerator)}}}{{{pecahan.denominator}}}"

    return f"{x:.4g}"


# ==========================================
# PEMBANDING TANDA
# ==========================================

def bandingkan(p, tanda, q):
    """Membandingkan p dan q, dengan toleransi kecil untuk galat floating point."""
    if abs(p - q) < TOLERANSI:
        return tanda in ("<=", ">=")
    if tanda in ("<", "<="):
        return p < q
    return p > q


def nilai_ruas_kiri(a, b, c, jenis, x):
    """Nilai ruas kiri pertidaksamaan pada titik x."""
    if jenis == "kuadrat":
        nilai = a * x * x + b * x + c
    else:
        nilai = a * x + b
        if jenis == "mutlak":
            nilai = abs(nilai)
    return round(nilai, 10) + 0.0   # + 0.0 menghilangkan -0.0


def memenuhi(a, b, tanda, c, jenis, x, d=0.0):
    """
    Memeriksa apakah x memenuhi pertidaksamaan awal.
      linear  : ax + b (tanda) c
      mutlak  : |ax + b| (tanda) c
      kuadrat : ax^2 + bx + c (tanda) d   (b dan c di sini adalah koefisien)
    """
    if jenis == "kuadrat":
        return bandingkan(nilai_ruas_kiri(a, b, c, jenis, x), tanda, d)
    return bandingkan(nilai_ruas_kiri(a, b, 0, jenis, x), tanda, c) if False else \
        bandingkan(nilai_ruas_kiri(a, b, c, jenis, x), tanda, c)


# ==========================================
# PENCARIAN FAKTOR p DAN q
# ==========================================

def _bulat(x):
    return abs(x - round(x)) < TOLERANSI


def cari_pq(a, b, c_aksen):
    """
    Mencari bilangan bulat p, q dengan p * q = a * c' dan p + q = b.
    p dan q adalah akar dari t^2 - b t + a c' = 0, sehingga ada jawaban bulat
    hanya jika D = b^2 - 4 a c' adalah kuadrat sempurna.

    Mengembalikan (p, q) dengan p <= q, atau None bila tidak ada
    (akar tidak rasional, D < 0, atau koefisien bukan bilangan bulat).
    """
    if not (_bulat(a) and _bulat(b) and _bulat(c_aksen)):
        return None

    a, b, c_aksen = int(round(a)), int(round(b)), int(round(c_aksen))
    D = b * b - 4 * a * c_aksen
    if D < 0:
        return None

    akar_D = math.isqrt(D)
    if akar_D * akar_D != D:
        return None

    p = (b - akar_D) // 2
    q = (b + akar_D) // 2
    if p + q != b or p * q != a * c_aksen:
        return None
    return p, q


# ==========================================
# TITIK UJI DAERAH (KUADRAT)
# ==========================================

def tanda_polinom(a, b, c_aksen, x):
    """Tanda ax^2 + bx + c' di titik x: '+', '-', atau '0'."""
    nilai = a * x * x + b * x + c_aksen
    if abs(nilai) < TOLERANSI:
        return "0"
    return "+" if nilai > 0 else "-"


def titik_uji_daerah(akar):
    """
    Membagi garis bilangan menjadi daerah-daerah oleh pembuat nol, lalu memilih
    satu titik uji tiap daerah. Titik x = 0 diprioritaskan bila berada di dalam
    daerah tersebut.

    Mengembalikan daftar (kiri, kanan, titik_uji).
    """
    batas = [-np.inf] + list(akar) + [np.inf]
    hasil = []
    for kiri, kanan in zip(batas[:-1], batas[1:]):
        if kiri < 0 < kanan:
            titik = 0.0
        elif np.isneginf(kiri) and np.isposinf(kanan):
            titik = 0.0
        elif np.isneginf(kiri):
            titik = float(np.floor(kanan)) - 1 if _bulat(kanan) else float(np.floor(kanan))
        elif np.isposinf(kanan):
            titik = float(np.ceil(kiri)) + 1 if _bulat(kiri) else float(np.ceil(kiri))
        else:
            titik = (kiri + kanan) / 2
        hasil.append((kiri, kanan, titik))
    return hasil


# ==========================================
# UJI TITIK (PEMERIKSAAN JAWABAN)
# ==========================================

def titik_dalam(intervals):
    """Satu titik yang pasti berada di dalam HP (dari interval pertama)."""
    kiri, kanan, _, _ = intervals[0]
    if np.isinf(kiri) and np.isinf(kanan):
        return 0.0
    if np.isinf(kiri):
        return kanan - 1
    if np.isinf(kanan):
        return kiri + 1
    if kiri == kanan:
        return kiri
    return (kiri + kanan) / 2


def titik_luar(a, b, tanda, c, jenis, intervals, d=0.0):
    """Satu titik yang berada di luar HP, atau None bila HP = semua bilangan real."""
    kandidat = []
    for kiri, kanan, _, _ in intervals:
        for t in (kiri, kanan):
            if np.isfinite(t):
                kandidat += [t, t - 1, t + 1]
    for x in kandidat:
        if not memenuhi(a, b, tanda, c, jenis, x, d):
            return x
    return None


def uji(a, b, tanda, c, jenis, x, d=0.0):
    """Teks LaTeX hasil substitusi titik x ke pertidaksamaan awal."""
    nilai = nilai_ruas_kiri(a, b, c, jenis, x)
    kanan = d if jenis == "kuadrat" else c
    xs = f"{x:g}"

    if jenis == "kuadrat":
        ekspresi = rf"{a:g}({xs})^2 + ({b:g})({xs}) + ({c:g}) = {nilai:g}"
    elif jenis == "mutlak":
        dalam = a * x + b
        ekspresi = rf"|{a:g}({xs}) + ({b:g})| = |{dalam:g}| = {nilai:g}"
    else:
        ekspresi = rf"{a:g}({xs}) + ({b:g}) = {nilai:g}"

    ok = bandingkan(nilai, tanda, kanan)
    return (
        rf"Untuk $x = {xs}$: ${ekspresi}$, lalu ${nilai:g} \; {tex(tanda)} \; {kanan:g}$ → "
        + ("**benar** ✅" if ok else "**salah** ❌")
    )