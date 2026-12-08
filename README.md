# 📏 Kalkulator Pertidaksamaan: Linear, Harga Mutlak, dan Kuadrat

Aplikasi web berbasis **Python + Streamlit** untuk menyelesaikan pertidaksamaan
satu variabel, lengkap dengan **penjelasan langkah pengerjaan**, **himpunan
penyelesaian (HP)**, **selang (interval)**, dan **grafik**.

## Fitur

| Jenis | Bentuk | Contoh |
|---|---|---|
| Linear | `ax + b (tanda) c` | `2x - 1 < 3` |
| Harga Mutlak | `\|ax + b\| (tanda) c` | `\|x - 2\| <= 3` |
| Kuadrat | `ax² + bx + c (tanda) d` | `x² - 5x + 6 <= 0` |

Tanda yang didukung: `<`, `<=`, `>`, `>=`.

Setiap hasil menampilkan:

1. **Penjelasan pengerjaan** langkah demi langkah, ditutup dengan **uji titik**
   (satu titik di dalam HP dan satu di luar HP) untuk memeriksa jawaban.
2. **Hasil dalam tiga format:**
   - Himpunan Penyelesaian (notasi pembentuk himpunan), misalnya
     `{x | 2 ≤ x ≤ 3, x ∈ ℝ}`
   - Selang (interval), misalnya `[2, 3]` atau `(-∞, -5) ∪ (-3, ∞)`
   - Keterangan bulatan: **bulatan penuh (●)** untuk `<=` / `>=`,
     **bulatan kosong (○)** untuk `<` / `>`
3. **Grafik:**
   - Garis bilangan HP, dengan tanda `+` / `−` di tiap daerah
   - Grafik fungsi (garis, kurva harga mutlak, atau parabola) dengan arsiran
     hijau pada daerah HP

## Struktur File

```
pertidaksamaan_app/
├── app.py                    # Tampilan Streamlit (file utama)
├── interval_utils.py         # Utilitas interval & format HP / selang
├── solver.py                 # Logika penyelesaian: linear, mutlak, kuadrat
├── helper_teks.py            # Helper LaTeX, uji titik, pemilihan titik uji
├── langkah_linear_mutlak.py  # Langkah pengerjaan linear & harga mutlak
├── langkah_kuadrat.py        # Langkah pengerjaan kuadrat
├── penjelasan.py             # Gabungan langkah, keterangan, batas sumbu
├── visualisasi.py            # Garis bilangan & grafik
└── README.md
```

Semua file berada dalam **satu folder yang sama** (tanpa sub-folder).

## Persyaratan

- Python 3.9 atau lebih baru (disarankan 3.12)
- Streamlit 1.29 atau lebih baru
- NumPy
- Matplotlib

## Instalasi

```bash

# pasang dependensi
pip install streamlit numpy matplotlib
```

## Menjalankan Aplikasi

Buka terminal di dalam folder proyek, lalu jalankan:

```bash
python -m streamlit run app.py
```

Browser akan terbuka otomatis. Jika tidak, buka alamat
`http://localhost:8501`.

## Cara Memakai

1. **Pilih jenis pertidaksamaan** pada pilihan radio di bagian atas:
   *Linear*, *Harga Mutlak*, atau *Kuadrat*.
2. **Isi nilai koefisien**. Bentuk persamaan yang Anda masukkan langsung
   ditampilkan di bawah kolom input sebagai pratinjau.

   | Jenis | Kolom input | Arti |
   |---|---|---|
   | Linear | `a`, `b`, `Tanda`, `c` | `ax + b (tanda) c` |
   | Harga Mutlak | `a`, `b`, `Tanda`, `c` | `\|ax + b\| (tanda) c` |
   | Kuadrat | `a`, `b`, `c`, `Tanda`, `d` | `ax² + bx + c (tanda) d` |

   Pada **Kuadrat**, `c` adalah koefisien (suku konstanta) dan `d` adalah
   **ruas kanan** (bawaan `0`). Nilai `a` tidak boleh `0`; jika `a = 0`,
   aplikasi menampilkan pesan error. Gunakan jenis Linear untuk kasus itu.
3. **Baca hasilnya** dari atas ke bawah:
   - 📝 *Penjelasan Pengerjaan*: kotak-kotak langkah penyelesaian
   - *Hasil*: HP, selang, dan keterangan bulatan
   - *Keterangan*: catatan khusus (misalnya `D < 0`, atau harga mutlak tidak
     pernah negatif)
   - *Grafik*: garis bilangan dan grafik fungsi

Hasil diperbarui otomatis setiap kali nilai input diubah.

## Alur Penyelesaian

**Linear.** Pindahkan konstanta ke ruas kanan, lalu bagi dengan koefisien `x`.
Tanda pertidaksamaan **dibalik** bila dibagi bilangan negatif.

**Harga Mutlak** (`c > 0`):
- `<` atau `<=`: diubah ke bentuk ganda `-c < ax + b < c`.
- `>` atau `>=`: dipecah menjadi dua kasus (`ax + b < -c` **atau** `ax + b > c`),
  lalu digabung (∪).
- Kasus khusus ditangani eksplisit: `a = 0`, `c < 0`, dan `c = 0`.

**Kuadrat.**
1. **Bentuk umum:** pindahkan `d` ke ruas kiri, `c' = c - d`, sehingga
   `ax² + bx + c' (tanda) 0`.
2. **Pemfaktoran:** cari `p` dan `q` dengan `p × q = a·c'` dan `p + q = b`.
   Jika tidak ada bilangan bulat yang cocok, dipakai Rumus ABC dengan
   diskriminan `D = b² - 4ac'`. Jika `D < 0`, bentuknya definit positif atau
   negatif.
3. **Pembuat nol:** nilai `x₁` dan `x₂` yang membuat tiap faktor bernilai 0.
4. **Uji titik dan tanda (+ / −):** pembuat nol membagi garis bilangan menjadi
   daerah-daerah. Titik `x = 0` diprioritaskan sebagai titik uji bila bukan
   pembuat nol. Untuk `<` / `<=` dipilih daerah negatif (−), untuk `>` / `>=`
   dipilih daerah positif (+).

## Contoh Masukan

| Jenis | a | b | c | Tanda | d | Hasil (selang) |
|---|---|---|---|---|---|---|
| Linear | 2 | -1 | 3 | `<` | – | `(-∞, 2)` |
| Linear | -3 | 6 | 0 | `>=` | – | `(-∞, 2]` |
| Harga Mutlak | 1 | -2 | 3 | `<=` | – | `[-1, 5]` |
| Harga Mutlak | 2 | 1 | 5 | `>` | – | `(-∞, -3) ∪ (2, ∞)` |
| Kuadrat | 1 | -5 | 6 | `<=` | 0 | `[2, 3]` |
| Kuadrat | 1 | 8 | 15 | `>` | 0 | `(-∞, -5) ∪ (-3, ∞)` |
| Kuadrat | 2 | -7 | 3 | `<` | 0 | `(0.5, 3)` |
| Kuadrat | 1 | -2 | 1 | `>` | 0 | semua `x` kecuali `1` (`D = 0`) |
| Kuadrat | 1 | 1 | 1 | `<` | 0 | `∅` (`D < 0`) |
| Kuadrat | 1 | 0 | 0 | `>=` | 4 | `(-∞, -2] ∪ [2, ∞)` |
| Kuadrat | 1 | 1 | -1 | `>` | 0 | akar irasional, memakai Rumus ABC |

## Membaca Grafik

- **Garis bilangan:** garis biru tebal adalah HP. Bulatan penuh berarti titik
  ikut menjadi penyelesaian, bulatan kosong berarti tidak ikut. Panah berarti
  HP berlanjut tanpa batas. Tanda `+` / `−` menunjukkan tanda
  (ruas kiri − ruas kanan) di tiap daerah, dan daerah yang terpilih berwarna
  biru.
- **Grafik fungsi:**
  - Linear: garis `y = ax + b` dan garis batas `y = c`.
  - Harga mutlak: kurva `y = |ax + b|` dan garis batas `y = c`.
  - Kuadrat: parabola `y = ax² + bx + c'`, garis `y = 0`, titik puncak, dan
    titik potong sumbu-x.
  - Arsiran hijau menandai interval `x` yang memenuhi HP.

## Pemecahan Masalah

| Masalah | Solusi |
|---|---|
| `SyntaxError` di `interval_utils.py` (Python 3.11 atau lebih lama) | Ganti isi `_kondisi_interval` pada cabang `isneginf` dan `isposinf` agar tanda disimpan ke variabel dulu, bukan memakai backslash di dalam f-string. |
| `ModuleNotFoundError` | Pastikan semua file ada di satu folder dan `pip install streamlit numpy matplotlib` sudah dijalankan. |
| Rumus LaTeX tidak tampil | Perbarui Streamlit: `pip install -U streamlit`. |
| `TypeError` pada `st.container(border=True)` | Streamlit kurang dari 1.29, perbarui dengan perintah di atas. |
| Tampilan tidak berubah setelah mengedit kode | Klik **Rerun** di pojok kanan atas halaman Streamlit, atau tekan `R`. |

## Catatan

- Perhitungan memakai bilangan desimal (float) dengan toleransi kecil, sehingga
  akar irasional ditampilkan sebagai pendekatan desimal.
- Pembagian tanda `+` / `−` pada garis bilangan Linear dan Harga Mutlak dihitung
  dari (ruas kiri − ruas kanan). Misalnya `2x − 1 < 3` memakai `2x − 4`.

---
Dibuat menggunakan Python dan Streamlit.
