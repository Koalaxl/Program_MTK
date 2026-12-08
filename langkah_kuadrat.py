"""
langkah_kuadrat.py
Langkah pengerjaan pertidaksamaan kuadrat ax^2 + bx + c (tanda) d.
Setiap fungsi menerima callback `tambah(judul, isi)` untuk mencatat langkah.
"""

import numpy as np

from helper_teks import (
    TOLERANSI,
    angka_tex,
    cari_pq,
    kurung,
    suku,
    suku_kuadrat,
    tanda_polinom,
    tex,
    titik_uji_daerah,
)
from solver import akar_kuadrat, diskriminan


# ==========================================
# PENULISAN FAKTOR
# ==========================================

def _faktor(t):
    """Faktor (x + t), misalnya (x + 2), (x - 3), atau x bila t = 0."""
    if abs(t) < TOLERANSI:
        return "x"
    if t > 0:
        return f"(x + {angka_tex(t)})"
    return f"(x - {angka_tex(-t)})"


def _koef(a):
    """Koefisien di depan faktor: kosong untuk 1, '-' untuk -1."""
    if a == 1:
        return ""
    if a == -1:
        return "-"
    return f"{a:g}"


def _daerah_tex(kiri, kanan):
    """Menulis daerah pada garis bilangan sebagai syarat x (LaTeX)."""
    if np.isneginf(kiri) and np.isposinf(kanan):
        return r"x \in \mathbb{R}"
    if np.isneginf(kiri):
        return rf"x < {angka_tex(kanan)}"
    if np.isposinf(kanan):
        return rf"x > {angka_tex(kiri)}"
    return rf"{angka_tex(kiri)} < x < {angka_tex(kanan)}"


# ==========================================
# LANGKAH 1 - BENTUK UMUM
# ==========================================

def _bentuk_umum(a, b, c, tanda, d, tambah):
    T = tex(tanda)
    c_aksen = c - d + 0.0

    if d != 0:
        tambah(
            "Bentuk umum (ruas kanan = 0)",
            rf"$${suku_kuadrat(a, b, c)} \; {T} \; {d:g}$$" "\n\n"
            rf"Pindahkan ${d:g}$ ke ruas kiri dengan mengurangi kedua ruas. "
            "Tanda pertidaksamaan **tidak berubah**.\n\n"
            rf"$${suku_kuadrat(a, b, c)} - {kurung(d)} \; {T} \; {d:g} - {kurung(d)}$$" "\n\n"
            rf"$c' = c - d = {c:g} - {kurung(d)} = {c_aksen:g}$" "\n\n"
            rf"$${suku_kuadrat(a, b, c_aksen)} \; {T} \; 0$$",
        )
    else:
        tambah(
            "Bentuk umum (ruas kanan = 0)",
            rf"$${suku_kuadrat(a, b, c)} \; {T} \; 0$$" "\n\n"
            "Ruas kanan sudah bernilai 0, sehingga $c' = c$.",
        )
    return c_aksen


# ==========================================
# LANGKAH 2 - PEMFAKTORAN
# ==========================================

def _pemfaktoran(a, b, c_aksen, tambah):
    D = diskriminan(a, b, c_aksen)
    pq = cari_pq(a, b, c_aksen)
    rumus_D = rf"D = b^2 - 4ac' = ({b:g})^2 - 4({a:g})({c_aksen:g}) = {D:g}"

    # ---------- D < 0 ----------
    if D < 0:
        arah = "positif" if a > 0 else "negatif"
        tambah(
            "Pemfaktoran (cek diskriminan)",
            "Tidak ada dua bilangan bulat $p, q$ dengan $p \\times q = a \\cdot c'$ dan "
            "$p + q = b$. Periksa dengan diskriminan:\n\n"
            rf"$${rumus_D}$$" "\n\n"
            r"Karena $D < 0$, persamaan $ax^2 + bx + c' = 0$ **tidak punya akar real** "
            "sehingga tidak bisa difaktorkan. Parabola tidak memotong sumbu-x, dan bentuknya "
            f"**definit {arah}** (tanda selalu sama dengan tanda $a$, yaitu {arah}).",
        )
        return

    # ---------- Pemfaktoran dengan p dan q ----------
    if pq is not None:
        p, q = pq
        ac = a * c_aksen
        isi = (
            "Cari dua bilangan $p$ dan $q$ sehingga:\n\n"
            rf"$$p \times q = a \cdot c' = {a:g} \times {kurung(c_aksen)} = {ac:g}$$" "\n\n"
            rf"$$p + q = b = {b:g}$$" "\n\n"
            rf"Bilangan yang memenuhi: $p = {p}$ dan $q = {q}$ "
            rf"(cek: ${p} \times {kurung(q)} = {p * q}$ dan ${p} + {kurung(q)} = {p + q}$).\n\n"
        )

        akar = akar_kuadrat(a, b, c_aksen)
        if a == 1:
            isi += (
                r"Karena $a = 1$, bentuk faktornya $(x + p)(x + q)$:" "\n\n"
                rf"$${suku_kuadrat(a, b, c_aksen)} = {_faktor(p)}{_faktor(q)}$$"
            )
        else:
            f1, f2 = f"({suku(a, p)})", f"({suku(a, q)})"
            faktor_akhir = "".join(_faktor(-r) for r in akar) if len(akar) == 2 \
                else _faktor(-akar[0]) + _faktor(-akar[0])
            isi += (
                r"Karena $a \ne 1$, dipakai rumus $\frac{(ax + p)(ax + q)}{a}$:" "\n\n"
                rf"$${suku_kuadrat(a, b, c_aksen)} = \frac{{{f1}{f2}}}{{{a:g}}}$$" "\n\n"
                "Sederhanakan dengan membagi tiap faktor dengan $a$:\n\n"
                rf"$$= {_koef(a)}{faktor_akhir}$$"
            )
        if D == 0:
            isi += "\n\nKedua faktor sama, jadi ini **kuadrat sempurna** (parabola menyinggung sumbu-x)."
        tambah("Pemfaktoran", isi)
        return

    # ---------- Rumus ABC ----------
    akar = akar_kuadrat(a, b, c_aksen)
    isi = (
        "Tidak ada dua bilangan bulat $p, q$ yang memenuhi $p \\times q = a \\cdot c'$ "
        "dan $p + q = b$ (akar bukan bilangan bulat/rasional), sehingga dipakai "
        "**Rumus ABC** dengan diskriminan:\n\n"
        rf"$${rumus_D}$$" "\n\n"
        r"Karena $D > 0$, ada dua akar real berbeda." "\n\n"
        rf"$$x_{{1,2}} = \frac{{-b \pm \sqrt{{D}}}}{{2a}} "
        rf"= \frac{{-{kurung(b)} \pm \sqrt{{{D:g}}}}}{{2({a:g})}}$$"
    ) if D > 0 else (
        "Tidak ada dua bilangan bulat $p, q$ yang memenuhi syarat, sehingga dipakai "
        "**diskriminan**:\n\n"
        rf"$${rumus_D}$$" "\n\n"
        r"Karena $D = 0$, hanya ada satu akar (akar kembar): "
        rf"$x_0 = \frac{{-b}}{{2a}} = \frac{{-{kurung(b)}}}{{2({a:g})}}$"
    )
    tambah("Pemfaktoran (Rumus ABC / Diskriminan)", isi)


# ==========================================
# LANGKAH 3 - PEMBUAT NOL
# ==========================================

def _pembuat_nol(a, b, c_aksen, tambah):
    akar = akar_kuadrat(a, b, c_aksen)

    if not akar:
        tambah(
            "Menentukan pembuat nol",
            "Karena $D < 0$, **tidak ada pembuat nol real**. Garis bilangan tidak terbagi "
            "menjadi beberapa daerah, jadi cukup satu titik uji untuk seluruh bilangan real.",
        )
        return akar

    if len(akar) == 1:
        x0 = akar[0]
        tambah(
            "Menentukan pembuat nol",
            "Tiap faktor dibuat sama dengan 0:\n\n"
            rf"$${_faktor(-x0)} = 0 \;\Rightarrow\; x_0 = {angka_tex(x0)}$$" "\n\n"
            "Hanya ada **satu** pembuat nol (akar kembar), yang membagi garis bilangan "
            "menjadi dua daerah.",
        )
        return akar

    x1, x2 = akar
    tambah(
        "Menentukan pembuat nol",
        "Tiap faktor dibuat sama dengan 0:\n\n"
        rf"$${_faktor(-x1)} = 0 \;\Rightarrow\; x_1 = {angka_tex(x1)}$$" "\n\n"
        rf"$${_faktor(-x2)} = 0 \;\Rightarrow\; x_2 = {angka_tex(x2)}$$" "\n\n"
        rf"Urutan dari kecil ke besar: $x_1 < x_2$, yaitu ${angka_tex(x1)} < {angka_tex(x2)}$.",
    )
    return akar


# ==========================================
# LANGKAH 4 - UJI TITIK & TANDA DAERAH
# ==========================================

def _uji_tanda(a, b, c_aksen, tanda, akar, tambah):
    T = tex(tanda)
    ingin_positif = tanda in (">", ">=")
    tertutup = tanda in ("<=", ">=")
    tanda_dicari = "+" if ingin_positif else "-"

    daerah = titik_uji_daerah(akar)
    baris = [
        "| Daerah | Titik uji | Nilai $ax^2 + bx + c'$ | Tanda |",
        "|:--|:--|:--|:--:|",
    ]
    urutan, terpilih = [], []
    pakai_nol = False

    for kiri, kanan, t in daerah:
        nilai = round(a * t * t + b * t + c_aksen, 10) + 0.0
        tnd = tanda_polinom(a, b, c_aksen, t)
        pakai_nol = pakai_nol or t == 0
        ekspr = rf"{a:g}({t:g})^2 + ({b:g})({t:g}) + ({c_aksen:g}) = {nilai:g}"
        baris.append(f"| ${_daerah_tex(kiri, kanan)}$ | $x = {t:g}$ | ${ekspr}$ | **{tnd}** |")
        urutan.append(tnd)
        if tnd == tanda_dicari:
            terpilih.append(_daerah_tex(kiri, kanan))

    isi = "Pembuat nol membagi garis bilangan menjadi beberapa daerah. "
    if pakai_nol:
        isi += ("Titik $x = 0$ dipakai sebagai titik uji pada daerah yang memuatnya "
                "(karena $0$ bukan pembuat nol); daerah lain memakai titik sampel.")
    else:
        isi += "Pada tiap daerah dipilih satu titik sampel untuk diuji."
    isi += "\n\n" + "\n".join(baris)

    if len(urutan) > 1:
        isi += "\n\nTanda pada garis bilangan (kiri ke kanan): **" + "  |  ".join(urutan) + "**"
        if akar:
            titik_batas = ", ".join(angka_tex(r) for r in akar)
            isi += rf" (dipisahkan oleh pembuat nol ${titik_batas}$)"

    isi += "\n\n"
    if ingin_positif:
        isi += rf"Tanda pertidaksamaan adalah ${T}$, maka dipilih daerah **positif (+)**."
    else:
        isi += rf"Tanda pertidaksamaan adalah ${T}$, maka dipilih daerah **negatif (−)**."

    if terpilih:
        isi += "\n\nDaerah terpilih: " + " dan ".join(f"${z}$" for z in terpilih) + "."
    else:
        isi += f"\n\nTidak ada daerah bertanda ({tanda_dicari})."

    if akar:
        if tertutup:
            isi += (f"Karena tanda ${T}$ memuat sama dengan, pembuat nol **ikut** menjadi "
                    "penyelesaian (**bulatan penuh**).")
            if not terpilih:
                isi += " Jadi yang memenuhi hanya titik-titik pembuat nol."
        else:
            isi += (f"Karena tanda ${T}$ tidak memuat sama dengan, pembuat nol **tidak ikut** "
                    "(**bulatan kosong**).")
    elif not terpilih:
        isi += "\n\nJadi tidak ada x yang memenuhi."
    else:
        isi += "\n\nJadi semua bilangan real memenuhi."

    tambah("Uji titik dan tanda (+ / −) pada garis bilangan", isi)


# ==========================================
# FUNGSI UTAMA
# ==========================================

def langkah_kuadrat(a, b, c, tanda, d, tambah):
    """Menyusun langkah 1-4 penyelesaian ax^2 + bx + c (tanda) d."""
    if a == 0:
        tambah(
            "Periksa koefisien a",
            "Koefisien $a = 0$, sehingga bentuk ini **bukan** pertidaksamaan kuadrat. "
            "Gunakan pilihan Linear.",
        )
        return

    c_aksen = _bentuk_umum(a, b, c, tanda, d, tambah)
    _pemfaktoran(a, b, c_aksen, tambah)
    akar = _pembuat_nol(a, b, c_aksen, tambah)
    _uji_tanda(a, b, c_aksen, tanda, akar, tambah)