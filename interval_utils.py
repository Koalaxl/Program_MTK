"""
interval_utils.py
Utilitas untuk interval (selang) dan format penulisan himpunan penyelesaian.
"""

import numpy as np

KEBALIK = {"<": ">", "<=": ">=", ">": "<", ">=": "<="}
SEMUA_R = [(-np.inf, np.inf, False, False)]


def gabung_interval(intervals):
    """Menggabungkan interval yang saling bersentuhan."""
    if not intervals:
        return []

    intervals = sorted(intervals, key=lambda z: z[0])
    hasil = [intervals[0]]

    for cur in intervals[1:]:
        prev = hasil[-1]
        overlap = cur[0] < prev[1] or (
            cur[0] == prev[1] and (cur[2] or prev[3])
        )

        if overlap:
            if cur[1] > prev[1]:
                hasil[-1] = (prev[0], cur[1], prev[2], cur[3])
            elif cur[1] == prev[1]:
                hasil[-1] = (prev[0], prev[1], prev[2], prev[3] or cur[3])
        else:
            hasil.append(cur)

    return hasil


def format_angka(x):
    """Menulis angka dengan rapi (tanpa nol berlebih, tanpa '-0')."""
    if np.isneginf(x):
        return "-∞"
    if np.isposinf(x):
        return "∞"
    if x == 0:
        return "0"
    return f"{x:g}"


def format_hp(intervals):
    """Format selang (interval), misalnya [2, 5] atau (-∞, -5) ∪ (-3, ∞)."""
    if not intervals:
        return "∅"
    if len(intervals) == 1 and np.isneginf(intervals[0][0]) and np.isposinf(intervals[0][1]):
        return "R (semua bilangan real)"

    hasil = []
    for kiri, kanan, kl, kr in intervals:
        if kiri == kanan and kl and kr:
            hasil.append("{" + format_angka(kiri) + "}")
            continue
        awal = "[" if kl else "("
        akhir = "]" if kr else ")"
        hasil.append(f"{awal}{format_angka(kiri)}, {format_angka(kanan)}{akhir}")

    return " ∪ ".join(hasil)


def _kondisi_interval(kiri, kanan, kl, kr):
    """Mengubah satu interval menjadi syarat x dalam LaTeX."""
    k = format_angka(kiri)
    r = format_angka(kanan)

    if kiri == kanan and kl and kr:
        return rf"x = {k}"
    if np.isneginf(kiri):
        return rf"x {'\\le' if kr else '<'} {r}"
    if np.isposinf(kanan):
        return rf"x {'\\ge' if kl else '>'} {k}"

    kiri_tanda = r"\le" if kl else "<"
    kanan_tanda = r"\le" if kr else "<"
    return rf"{k} {kiri_tanda} x {kanan_tanda} {r}"


def format_himpunan(intervals):
    """
    Notasi pembentuk himpunan dalam LaTeX, misalnya:
      {x | 2 <= x <= 5, x ∈ R}
      {x | x < -5 atau x > -3, x ∈ R}
    """
    if not intervals:
        return r"\varnothing"
    if len(intervals) == 1 and np.isneginf(intervals[0][0]) and np.isposinf(intervals[0][1]):
        return r"\{x \mid x \in \mathbb{R}\}"

    syarat = r" \text{ atau } ".join(_kondisi_interval(*iv) for iv in intervals)
    return rf"\{{x \mid {syarat}, \; x \in \mathbb{{R}}\}}"