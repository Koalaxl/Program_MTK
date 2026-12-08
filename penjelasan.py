"""
penjelasan.py
Menggabungkan langkah pengerjaan (linear, mutlak, kuadrat), uji titik akhir,
keterangan hasil, ringkasan format hasil, dan batas sumbu grafik.
"""

import numpy as np

from helper_teks import titik_dalam, titik_luar, uji
from interval_utils import format_angka, format_himpunan, format_hp
from langkah_kuadrat import langkah_kuadrat
from langkah_linear_mutlak import langkah_linear, langkah_mutlak
from solver import akar_kuadrat, diskriminan


def _semua_bilangan_real(hp):
    return len(hp) == 1 and np.isneginf(hp[0][0]) and np.isposinf(hp[0][1])


# ==========================================
# LANGKAH PENYELESAIAN
# ==========================================

def langkah_penyelesaian(a, b, tanda, c, jenis, hp, d=0.0):
    """
    Mengembalikan daftar langkah pengerjaan (teks markdown + LaTeX).
    Untuk jenis 'kuadrat': ax^2 + bx + c (tanda) d.
    """
    langkah = []

    def tambah(judul, isi):
        langkah.append(f"**Langkah {len(langkah) + 1} – {judul}**\n\n{isi}")

    if jenis == "linear":
        langkah_linear(a, b, tanda, c, tambah)
    elif jenis == "mutlak":
        langkah_mutlak(a, b, tanda, c, tambah)
    else:
        langkah_kuadrat(a, b, c, tanda, d, tambah)

    # ---------- Himpunan penyelesaian (tiga format, semua jenis) ----------
    ket_bulatan = _ket_bulatan(hp)
    isi = (
        "**Notasi pembentuk himpunan:**\n\n"
        rf"$$HP = {format_himpunan(hp)}$$" "\n\n"
        f"**Selang (interval):** {format_hp(hp)}"
    )
    if ket_bulatan:
        isi += "\n\n**Keterangan bulatan:**\n\n" + "\n".join(f"- {k}" for k in ket_bulatan)
    tambah("Tulis himpunan penyelesaian", isi)

    # ---------- Uji titik (pemeriksaan jawaban) ----------
    if hp:
        dalam = titik_dalam(hp)
        isi = "Substitusikan titik uji ke pertidaksamaan awal.\n\n"
        isi += "- Titik di dalam HP: " + uji(a, b, tanda, c, jenis, dalam, d)
        luar = titik_luar(a, b, tanda, c, jenis, hp, d)
        if luar is not None:
            isi += "\n- Titik di luar HP: " + uji(a, b, tanda, c, jenis, luar, d)
        tambah("Uji titik (pemeriksaan jawaban)", isi)

    return langkah


# ==========================================
# KETERANGAN HASIL
# ==========================================

def _ket_bulatan(hp):
    """Keterangan bulatan penuh / kosong untuk setiap titik batas HP."""
    ket = []
    dicatat = set()
    for kiri, kanan, kl, kr in hp:
        for t, tertutup in ((kiri, kl), (kanan, kr)):
            if np.isfinite(t) and (t, tertutup) not in dicatat:
                dicatat.add((t, tertutup))
                if tertutup:
                    ket.append(f"**Bulatan penuh (●)** di x = {format_angka(t)} "
                               "(nilai ini termasuk penyelesaian)")
                else:
                    ket.append(f"**Bulatan kosong (○)** di x = {format_angka(t)} "
                               "(nilai ini tidak termasuk penyelesaian)")
    return ket


def _keterangan_kuadrat(a, b, tanda, c, d, hp):
    """Keterangan khusus pertidaksamaan kuadrat."""
    ket = []
    c_aksen = c - d
    tertutup = tanda in ("<=", ">=")

    if a == 0:
        ket.append("Koefisien a = 0, sehingga bentuk ini bukan kuadrat melainkan linear")
        return ket

    D = diskriminan(a, b, c_aksen)
    arah = "positif" if a > 0 else "negatif"

    if D < 0:
        ket.append(
            f"D < 0: parabola tidak memotong sumbu-x, sehingga bentuknya definit {arah} "
            f"(tanda selalu sama dengan tanda a)"
        )
        if not hp:
            ket.append("Daerah yang diminta berlawanan dengan tanda parabola, sehingga tidak ada x yang memenuhi")
        else:
            ket.append("Daerah yang diminta searah dengan tanda parabola, sehingga berlaku untuk semua x")
        return ket

    if D == 0:
        x0 = akar_kuadrat(a, b, c_aksen)[0]
        ket.append(f"D = 0: parabola hanya menyinggung sumbu-x di x = {format_angka(x0)} (akar kembar)")
        if not hp:
            ket.append("Daerah yang diminta tidak pernah tercapai di luar titik singgung, sehingga HP kosong")
        elif _semua_bilangan_real(hp):
            ket.append("Nilai parabola tidak pernah berlawanan dengan tanda yang diminta, sehingga berlaku untuk semua x")
        elif len(hp) == 1 and hp[0][0] == hp[0][1]:
            ket.append("Hanya titik singgung yang memenuhi, karena tanda memuat sama dengan")
        else:
            ket.append(f"Semua x memenuhi kecuali x = {format_angka(x0)}")
    else:
        if len(hp) == 2:
            ket.append("D > 0: dua daerah di luar pembuat nol digabung dengan gabungan (∪)")
        else:
            ket.append("D > 0: HP berada di antara kedua pembuat nol")

    ket.append(
        "Tanda ≤ atau ≥ memakai bulatan penuh dan kurung siku; "
        "tanda < atau > memakai bulatan kosong dan kurung biasa"
    )
    return ket


def keterangan_hasil(a, b, tanda, c, jenis, hp, d=0.0):
    """Keterangan singkat tentang himpunan penyelesaian (daftar teks)."""
    ket = []

    if jenis == "kuadrat":
        ket += _keterangan_kuadrat(a, b, tanda, c, d, hp)
        if hp and not _semua_bilangan_real(hp):
            if any(np.isinf(k) or np.isinf(r) for k, r, _, _ in hp):
                ket.append("Tanda panah (∞) berarti himpunan penyelesaian terus berlanjut tanpa batas")
        return ket

    semua = _semua_bilangan_real(hp) if hp else False

    if not hp:
        if a == 0:
            ket.append("Koefisien x = 0, sehingga pernyataan yang tersisa bernilai salah untuk setiap x")
        elif jenis == "mutlak" and c < 0:
            ket.append("Harga mutlak tidak pernah negatif")
        elif jenis == "mutlak":
            ket.append("Harga mutlak tidak pernah lebih kecil dari 0")
        return ket

    if semua:
        if a == 0:
            ket.append("Koefisien x = 0, sehingga pernyataan yang tersisa bernilai benar untuk setiap x")
        elif jenis == "mutlak" and c < 0:
            ket.append("Harga mutlak tidak pernah negatif, jadi selalu lebih besar dari c yang negatif")
        elif jenis == "mutlak":
            ket.append("Harga mutlak selalu bernilai ≥ 0, jadi berlaku untuk semua x")
        return ket

    if jenis == "mutlak" and a != 0:
        if tanda in ("<", "<="):
            ket.append("Dua kasus digabung dengan irisan")
        else:
            ket.append("Dua kasus digabung dengan gabungan")

    if len(hp) == 1 and hp[0][0] == hp[0][1]:
        ket.append(f"Hanya satu nilai x yang memenuhi, yaitu x = {format_angka(hp[0][0])}")

    if any(np.isinf(k) or np.isinf(r) for k, r, _, _ in hp):
        ket.append("Tanda panah (∞) berarti himpunan penyelesaian terus berlanjut tanpa batas")
    return ket


# ==========================================
# RINGKASAN TIGA FORMAT HASIL (untuk bagian Hasil di app.py)
# ==========================================

def ringkasan_hasil(hp):
    """
    Mengembalikan dict berisi tiga format hasil:
      'himpunan' : LaTeX notasi pembentuk himpunan  {x | ... , x ∈ R}
      'selang'   : teks selang (interval), misalnya [2, 5]
      'bulatan'  : daftar keterangan bulatan penuh / kosong
    """
    return {
        "himpunan": format_himpunan(hp),
        "selang": format_hp(hp),
        "bulatan": _ket_bulatan(hp),
    }


# ==========================================
# BATAS SUMBU
# ==========================================

def hitung_batas(a, b, c, intervals, jenis="linear", d=0.0):
    """
    Menentukan batas sumbu x agar semua titik penting terlihat.
    Untuk kuadrat, akar dan titik puncak parabola ikut diperhitungkan.
    """
    titik = [0.0]
    for kiri, kanan, _, _ in intervals:
        for t in (kiri, kanan):
            if np.isfinite(t):
                titik.append(t)

    if jenis == "kuadrat":
        if a != 0:
            titik.append(-b / (2 * a))                 
            titik += akar_kuadrat(a, b, c - d)         
        elif b != 0:
            titik.append(-(c - d) / b)
    elif a != 0:
        titik.append(-b / a)

    m = max(abs(t) for t in titik)
    return max(m + 3, 5)