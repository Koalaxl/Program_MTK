"""
langkah_linear_mutlak.py
Langkah pengerjaan untuk pertidaksamaan linear dan harga mutlak.
Setiap fungsi menerima callback `tambah(judul, isi)` untuk mencatat langkah.
"""

from helper_teks import bandingkan, suku, tex
from interval_utils import KEBALIK


# ==========================================
# LINEAR
# ==========================================

def langkah_linear(a, b, tanda, c, tambah):
    T = tex(tanda)
    tambah("Tulis bentuk awal", rf"$${suku(a, b)} \; {T} \; {c:g}$$")

    if a == 0:
        benar = bandingkan(b, tanda, c)
        tambah(
            "Sederhanakan",
            rf"Koefisien $x$ adalah 0, jadi $x$ hilang dan tersisa pernyataan "
            rf"${b:g} \; {T} \; {c:g}$. Pernyataan ini bernilai **{'benar' if benar else 'salah'}**, "
            + ("sehingga **semua** bilangan real memenuhi." if benar
               else "sehingga **tidak ada** x yang memenuhi."),
        )
        return

    hasil_kanan = c - b
    if b != 0:
        tambah(
            "Pindahkan konstanta ke ruas kanan",
            rf"Kurangi kedua ruas dengan ${b:g}$. Tanda pertidaksamaan **tidak berubah** "
            rf"karena hanya menjumlah/mengurang.\n\n$${suku(a, 0)} \; {T} \; {c:g} - ({b:g}) = {hasil_kanan:g}$$".replace(r"\n", "\n"),
        )
    else:
        tambah("Periksa konstanta", "Karena $b = 0$, tidak ada konstanta yang perlu dipindahkan.")

    x = hasil_kanan / a
    if a == 1:
        tambah("Koefisien x", rf"Koefisien $x$ sudah 1, jadi $$x \; {T} \; {x:g}$$")
    elif a > 0:
        tambah(
            "Bagi kedua ruas dengan koefisien x",
            rf"Dibagi ${a:g}$ (bilangan **positif**), maka tanda **tetap**.\n\n$$x \; {T} \; \frac{{{hasil_kanan:g}}}{{{a:g}}} = {x:g}$$".replace(r"\n", "\n"),
        )
    else:
        T2 = tex(KEBALIK[tanda])
        tambah(
            "Bagi kedua ruas dengan koefisien x",
            rf"Dibagi ${a:g}$ (bilangan **negatif**), maka tanda **dibalik** "
            rf"dari ${T}$ menjadi ${T2}$.\n\n$$x \; {T2} \; \frac{{{hasil_kanan:g}}}{{{a:g}}} = {x:g}$$".replace(r"\n", "\n"),
        )


# ==========================================
# HARGA MUTLAK
# ==========================================

def langkah_mutlak(a, b, tanda, c, tambah):
    T = tex(tanda)
    u = suku(a, b)
    tambah("Tulis bentuk awal", rf"$$|{u}| \; {T} \; {c:g}$$")

    if a == 0:
        benar = bandingkan(abs(b), tanda, c)
        tambah(
            "Sederhanakan",
            rf"Koefisien $x$ adalah 0, jadi $|{b:g}| = {abs(b):g}$. Pernyataan "
            rf"${abs(b):g} \; {T} \; {c:g}$ bernilai **{'benar' if benar else 'salah'}**, "
            + ("sehingga **semua** bilangan real memenuhi." if benar
               else "sehingga **tidak ada** x yang memenuhi."),
        )
        return

    nol = -b / a

    # ---------- Kasus "kurang dari" ----------
    if tanda in ("<", "<="):
        tambah(
            "Ingat sifat harga mutlak",
            r"Untuk $c > 0$: $|u| < c \iff -c < u < c$, dan $|u| \le c \iff -c \le u \le c$. "
            "Artinya nilai di dalam harga mutlak berada **di antara** $-c$ dan $c$.",
        )
        if c < 0 or (c == 0 and tanda == "<"):
            tambah(
                "Periksa nilai c",
                f"Harga mutlak selalu bernilai $\\ge 0$, sehingga tidak mungkin "
                f"$|{u}|$ {('lebih kecil dari' if tanda == '<' else 'kurang dari atau sama dengan')} ${c:g}$. "
                "**Tidak ada solusi.**",
            )
            return
        if c == 0:
            tambah(
                "Periksa nilai c",
                rf"Karena $c = 0$, maka $|{u}| \le 0$ hanya benar jika ${u} = 0$.\n\n"
                rf"$$x = {nol:g}$$".replace(r"\n", "\n"),
            )
            return

        tambah("Ubah ke pertidaksamaan ganda", rf"$$-{c:g} \; {T} \; {u} \; {T} \; {c:g}$$")
        tambah(
            "Kurangi semua ruas dengan b",
            rf"Kurangi ketiga bagian dengan ${b:g}$ agar suku $x$ berdiri sendiri.\n\n"
            rf"$${-c - b:g} \; {T} \; {suku(a, 0)} \; {T} \; {c - b:g}$$".replace(r"\n", "\n"),
        )
        x1, x2 = (-c - b) / a, (c - b) / a
        kiri, kanan = sorted([x1, x2])
        if a > 0:
            tambah(
                "Bagi semua ruas dengan koefisien x",
                rf"Dibagi ${a:g}$ (**positif**), tanda dan urutan **tetap**.\n\n"
                rf"$${kiri:g} \; {T} \; x \; {T} \; {kanan:g}$$".replace(r"\n", "\n"),
            )
        else:
            tambah(
                "Bagi semua ruas dengan koefisien x",
                rf"Dibagi ${a:g}$ (**negatif**), tanda **dibalik** dan batas kiri-kanan **ditukar**. "
                rf"Setelah dirapikan:\n\n$${kiri:g} \; {T} \; x \; {T} \; {kanan:g}$$".replace(r"\n", "\n"),
            )
        return

    # ---------- Kasus "lebih dari" ----------
    tambah(
        "Ingat sifat harga mutlak",
        r"Untuk $c > 0$: $|u| > c \iff u < -c \text{ atau } u > c$, dan "
        r"$|u| \ge c \iff u \le -c \text{ atau } u \ge c$. "
        "Artinya nilai di dalam harga mutlak berada **di luar** $-c$ dan $c$, "
        "sehingga hasilnya berupa dua bagian yang **digabung**.",
    )
    if c < 0:
        tambah(
            "Periksa nilai c",
            f"Harga mutlak selalu bernilai $\\ge 0$, sedangkan $c = {c:g} < 0$. "
            "Jadi pertidaksamaan ini **selalu benar** untuk setiap x.",
        )
        return
    if c == 0:
        if tanda == ">":
            tambah(
                "Periksa nilai c",
                rf"$|{u}| > 0$ benar untuk semua x **kecuali** saat ${u} = 0$, yaitu $x = {nol:g}$. "
                rf"Jadi $x \ne {nol:g}$.",
            )
        else:
            tambah(
                "Periksa nilai c",
                f"$|{u}| \\ge 0$ selalu benar karena harga mutlak tidak pernah negatif. "
                "Jadi semua bilangan real memenuhi.",
            )
        return

    s1 = "<" if tanda == ">" else "<="
    s2 = ">" if tanda == ">" else ">="
    tambah(
        "Pecah menjadi dua kasus",
        rf"$$\text{{Kasus 1: }} {u} \; {tex(s1)} \; -{c:g} \qquad "
        rf"\text{{Kasus 2: }} {u} \; {tex(s2)} \; {c:g}$$",
    )
    tambah(
        "Kurangi kedua kasus dengan b",
        rf"$$\text{{Kasus 1: }} {suku(a, 0)} \; {tex(s1)} \; {-c - b:g} \qquad "
        rf"\text{{Kasus 2: }} {suku(a, 0)} \; {tex(s2)} \; {c - b:g}$$",
    )
    x1, x2 = (-c - b) / a, (c - b) / a
    if a > 0:
        t1, t2 = s1, s2
        ket = rf"Dibagi ${a:g}$ (**positif**), tanda **tetap**."
    else:
        t1, t2 = KEBALIK[s1], KEBALIK[s2]
        ket = rf"Dibagi ${a:g}$ (**negatif**), tanda pada **kedua kasus dibalik**."
    tambah(
        "Bagi dengan koefisien x",
        ket + "\n\n"
        + rf"$$\text{{Kasus 1: }} x \; {tex(t1)} \; {x1:g} \qquad "
        + rf"\text{{Kasus 2: }} x \; {tex(t2)} \; {x2:g}$$",
    )
    tambah(
        "Gabungkan kedua kasus",
        "Karena bentuknya \"**atau**\", himpunan penyelesaian kedua kasus **digabungkan** (∪).",
    )