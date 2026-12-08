"""
visualisasi.py
Garis bilangan (dengan tanda + / - untuk semua jenis) dan grafik fungsi
(linear, harga mutlak, parabola).
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from helper_teks import titik_uji_daerah
from interval_utils import format_angka
from solver import akar_kuadrat

BIRU = "blue"
HIJAU = "green"
ABU = "gray"


# ==========================================
# BANTUAN
# ==========================================

def titik_ujung(ax, x, tertutup):
    """Bulatan penuh (tertutup) atau bulatan kosong (terbuka) di sumbu."""
    ax.plot(
        x, 0, "o", markersize=9, zorder=5,
        markerfacecolor=BIRU if tertutup else "white",
        markeredgecolor=BIRU, markeredgewidth=2,
    )


def _tampil_tanda(tnd):
    return "−" if tnd == "-" else tnd


# ==========================================
# GARIS BILANGAN
# ==========================================

def _akar_batas(a, b, c, d, jenis):
    """Pembuat nol dari (ruas kiri - ruas kanan), urut naik."""
    if jenis == "kuadrat":
        return akar_kuadrat(a, b, c - d)
    if a == 0:
        return []
    if jenis == "linear":
        return [(c - b) / a]
    # harga mutlak
    if c < 0:
        return []
    if c == 0:
        return [-b / a]
    return sorted([(-c - b) / a, (c - b) / a])


def _tanda_selisih(a, b, c, d, jenis, x):
    """Tanda (ruas kiri - ruas kanan) di titik x: '+', '-', atau '0'."""
    if jenis == "kuadrat":
        nilai = a * x * x + b * x + (c - d)
    elif jenis == "linear":
        nilai = a * x + b - c
    else:
        nilai = abs(a * x + b) - c
    if abs(nilai) < 1e-9:
        return "0"
    return "+" if nilai > 0 else "-"


def _tanda_daerah(ax, a, b, c, d, tanda, jenis, lim):
    """Garis pemisah, label pembuat nol, dan tanda + / - tiap daerah."""
    akar = _akar_batas(a, b, c, d, jenis)
    tanda_dicari = "+" if tanda in (">", ">=") else "-"

    for r in akar:
        ax.axvline(r, color=ABU, linestyle=":", linewidth=1.2, zorder=1)
        ax.text(r, -0.38, f"{format_angka(r)}", ha="center", va="top",
                fontsize=10, color="black")

    for kiri, kanan, titik in titik_uji_daerah(akar):
        kp = max(kiri, -lim)
        rp = min(kanan, lim)
        xm = (kp + rp) / 2
        tnd = _tanda_selisih(a, b, c, d, jenis, titik)
        terpilih = tnd == tanda_dicari
        ax.text(
            xm, 0.42, _tampil_tanda(tnd), ha="center", va="center",
            fontsize=18, fontweight="bold",
            color=BIRU if terpilih else ABU,
        )


def gambar_garis_bilangan(intervals, lim, jenis="linear", a=0.0, b=0.0,
                          c=0.0, tanda=None, d=0.0):
    """
    Garis bilangan himpunan penyelesaian.
    Untuk semua jenis ditambah tanda + / - di atas tiap daerah,
    pembuat nol, dan garis pemisah antardaerah.
    """
    fig, ax = plt.subplots(figsize=(9, 2.6))
    ax.axhline(0, color="black", linewidth=1.5)
    ax.set_ylim(-1, 1)
    ax.set_xlim(-lim, lim)
    ax.set_yticks([])
    ax.set_xlabel("Nilai x")
    ax.set_title("Garis Bilangan Himpunan Penyelesaian")
    for sisi in ("left", "right", "top"):
        ax.spines[sisi].set_visible(False)
    ax.spines["bottom"].set_position(("data", 0))

    if tanda is not None and not (jenis == "kuadrat" and a == 0):
        _tanda_daerah(ax, a, b, c, d, tanda, jenis, lim)

    for kiri, kanan, kl, kr in intervals:
        kiri_plot = -lim if np.isneginf(kiri) else kiri
        kanan_plot = lim if np.isposinf(kanan) else kanan

        # Arsiran tipis dan garis tebal pada daerah HP
        if kiri_plot < kanan_plot:
            ax.axvspan(kiri_plot, kanan_plot, ymin=0.42, ymax=0.58,
                       color=BIRU, alpha=0.12, zorder=1)
        ax.plot([kiri_plot, kanan_plot], [0, 0], color=BIRU,
                linewidth=5, solid_capstyle="butt", zorder=3)

        if np.isneginf(kiri):
            ax.annotate("", xy=(-lim, 0), xytext=(-lim + lim * 0.1, 0),
                        arrowprops=dict(arrowstyle="->", color=BIRU, lw=2))
        else:
            titik_ujung(ax, kiri, kl)

        if np.isposinf(kanan):
            ax.annotate("", xy=(lim, 0), xytext=(lim - lim * 0.1, 0),
                        arrowprops=dict(arrowstyle="->", color=BIRU, lw=2))
        else:
            titik_ujung(ax, kanan, kr)

    ax.grid(axis="x", linestyle="--", alpha=0.4)
    fig.tight_layout()
    return fig


# ==========================================
# GRAFIK FUNGSI
# ==========================================

def _batas_y_parabola(a, b, c_aksen, x):
    """Batas sumbu-y agar parabola yang sangat curam tidak membuat grafik gepeng."""
    puncak_x = -b / (2 * a)
    puncak_y = a * puncak_x ** 2 + b * puncak_x + c_aksen
    tinggi = max(abs(puncak_y), 5.0) * 1.5

    if a > 0:
        bawah = min(puncak_y, 0) - 0.15 * tinggi
        atas = max(puncak_y, 0) + tinggi
    else:
        bawah = min(puncak_y, 0) - tinggi
        atas = max(puncak_y, 0) + 0.15 * tinggi
    return bawah, atas


def _gambar_parabola(ax, a, b, c, d, tanda, x):
    c_aksen = c - d
    y = a * x ** 2 + b * x + c_aksen
    label = f"y = {a:g}x² + ({b:g})x + ({c_aksen:g})"
    ax.plot(x, y, label=label, linewidth=2, color="tab:blue")
    ax.axhline(0, color="red", linestyle="--", linewidth=1.5, label="y = 0")

    # Titik puncak
    puncak_x = -b / (2 * a)
    puncak_y = a * puncak_x ** 2 + b * puncak_x + c_aksen
    ax.plot(puncak_x, puncak_y, "s", color="tab:purple", markersize=6, zorder=5,
            label=f"Puncak ({format_angka(round(puncak_x, 6))}, {format_angka(round(puncak_y, 6))})")

    # Titik potong sumbu-x (bulatan penuh bila tanda memuat sama dengan)
    tertutup = tanda in ("<=", ">=")
    akar = akar_kuadrat(a, b, c_aksen)
    for i, r in enumerate(akar):
        ax.plot(
            r, 0, "o", markersize=9, zorder=6,
            markerfacecolor="red" if tertutup else "white",
            markeredgecolor="red", markeredgewidth=2,
            label="Titik potong sumbu-x" if i == 0 else None,
        )
        ax.annotate(f"x = {format_angka(r)}", (r, 0), textcoords="offset points",
                    xytext=(0, -18), ha="center", fontsize=9, color="red")

    bawah, atas = _batas_y_parabola(a, b, c_aksen, x)
    ax.set_ylim(bawah, atas)


def gambar_grafik(a, b, c, jenis, intervals, lim, tanda=None, d=0.0):
    """
    Grafik fungsi dengan daerah HP diarsir hijau.
      linear  : y = ax + b dan garis y = c
      mutlak  : y = |ax + b| dan garis y = c
      kuadrat : y = ax^2 + bx + c' dan garis y = 0   (c' = c - d)
    """
    fig, ax = plt.subplots(figsize=(9, 5))
    x = np.linspace(-lim, lim, 1000)

    if jenis == "kuadrat" and a != 0:
        judul = "Grafik Pertidaksamaan Kuadrat (Parabola)"
        _gambar_parabola(ax, a, b, c, d, tanda, x)
    else:
        if jenis == "linear":
            y = a * x + b
            judul = "Grafik Pertidaksamaan Linear"
            label = f"y = {a:g}x + ({b:g})"
            garis = c
        elif jenis == "mutlak":
            y = np.abs(a * x + b)
            judul = "Grafik Pertidaksamaan Harga Mutlak"
            label = f"y = |{a:g}x + ({b:g})|"
            garis = c
        else:
            # Kuadrat dengan a = 0 turun menjadi linear bx + c'
            y = b * x + (c - d)
            judul = "Grafik (a = 0, menjadi linear)"
            label = f"y = {b:g}x + ({c - d:g})"
            garis = 0.0
        ax.plot(x, y, label=label, linewidth=2)
        ax.axhline(garis, color="red", linestyle="--", label=f"y = {garis:g}")

    # Arsiran hijau pada interval HP
    for kiri, kanan, _, _ in intervals:
        kiri_plot = -lim if np.isneginf(kiri) else kiri
        kanan_plot = lim if np.isposinf(kanan) else kanan
        if kiri_plot < kanan_plot:
            ax.axvspan(kiri_plot, kanan_plot, color=HIJAU, alpha=0.15)
        else:
            ax.axvline(kiri_plot, color=HIJAU, alpha=0.5, linewidth=2)

    ax.axhline(0, color="black", linewidth=0.8)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_xlim(-lim, lim)
    ax.set_title(judul)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True, alpha=0.3)
    ax.legend(loc="best", fontsize=9)
    fig.tight_layout()
    return fig