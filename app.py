"""
app.py
Tampilan Streamlit: Pertidaksamaan Linear, Harga Mutlak, dan Kuadrat.
Jalankan dengan: streamlit run app.py
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import streamlit as st

from helper_teks import suku, suku_kuadrat, tex
from penjelasan import (
    hitung_batas,
    keterangan_hasil,
    langkah_penyelesaian,
    ringkasan_hasil,
)
from solver import selesaikan_kuadrat, selesaikan_linear, selesaikan_mutlak
from visualisasi import gambar_garis_bilangan, gambar_grafik


# ==========================================
# PENGATURAN HALAMAN
# ==========================================

st.set_page_config(
    page_title="Pertidaksamaan & Harga Mutlak",
    page_icon="📏",
    layout="centered",
)

st.title("📏 Pertidaksamaan: Linear, Harga Mutlak, dan Kuadrat")
st.write(
    "Selesaikan pertidaksamaan linear, harga mutlak, atau kuadrat, "
    "lengkap dengan penjelasan langkah dan grafik."
)
st.divider()


# ==========================================
# INPUT
# ==========================================

pilihan_jenis = st.radio(
    "Jenis pertidaksamaan:",
    ["Linear (ax + b)", "Harga Mutlak (|ax + b|)", "Kuadrat (ax² + bx + c)"],
    horizontal=True,
)

if pilihan_jenis.startswith("Linear"):
    jenis = "linear"
elif pilihan_jenis.startswith("Harga Mutlak"):
    jenis = "mutlak"
else:
    jenis = "kuadrat"

st.subheader("Masukkan Nilai")

d = 0.0  # ruas kanan khusus kuadrat

if jenis == "kuadrat":
    col1, col2, col3, col4, col5 = st.columns(5)
    a = col1.number_input("a", value=1.0, step=1.0, key="kuadrat_a")
    b = col2.number_input("b", value=-5.0, step=1.0, key="kuadrat_b")
    c = col3.number_input("c", value=6.0, step=1.0, key="kuadrat_c")
    tanda = col4.selectbox("Tanda", ["<", "<=", ">", ">="], key="kuadrat_tanda")
    d = col5.number_input("d (ruas kanan)", value=0.0, step=1.0, key="kuadrat_d")

    if a == 0:
        st.error("Koefisien a tidak boleh 0 pada pertidaksamaan kuadrat. "
                 "Ubah nilai a, atau pilih jenis Linear.")
        st.stop()

    st.latex(rf"{suku_kuadrat(a, b, c)} \;{tex(tanda)}\; {d:g}")
else:
    col1, col2, col3, col4 = st.columns(4)
    a = col1.number_input("a", value=2.0, step=1.0, key="lm_a")
    b = col2.number_input("b", value=-1.0, step=1.0, key="lm_b")
    tanda = col3.selectbox("Tanda", ["<", "<=", ">", ">="], key="lm_tanda")
    c = col4.number_input("c", value=3.0, step=1.0, key="lm_c")

    if jenis == "linear":
        st.latex(rf"{suku(a, b)} \;{tex(tanda)}\; {c:g}")
    else:
        st.latex(rf"|{suku(a, b)}| \;{tex(tanda)}\; {c:g}")


# ==========================================
# PENYELESAIAN
# ==========================================

if jenis == "linear":
    hp = selesaikan_linear(a, b, tanda, c)
elif jenis == "mutlak":
    hp = selesaikan_mutlak(a, b, tanda, c)
else:
    hp = selesaikan_kuadrat(a, b, c, tanda, d)

st.divider()


# ==========================================
# PENJELASAN PENGERJAAN
# ==========================================

st.subheader("📝 Penjelasan Pengerjaan")
for teks in langkah_penyelesaian(a, b, tanda, c, jenis, hp, d):
    with st.container(border=True):
        st.markdown(teks)


# ==========================================
# HASIL (tiga format, semua jenis)
# ==========================================

st.subheader("Hasil")

ringkas = ringkasan_hasil(hp)

if not hp:
    st.warning("Himpunan Penyelesaian: ∅ (tidak ada nilai x yang memenuhi)")
else:
    st.success(f"Selang (interval): {ringkas['selang']}")

st.markdown("**1. Himpunan Penyelesaian (notasi pembentuk himpunan)**")
st.latex(rf"HP = {ringkas['himpunan']}")

st.markdown("**2. Selang (interval)**")
st.markdown(f"`{ringkas['selang']}`")
st.caption("Kurung biasa ( ) untuk tanda < atau >, kurung siku [ ] untuk tanda ≤ atau ≥.")

st.markdown("**3. Keterangan bulatan**")
if ringkas["bulatan"]:
    st.markdown("\n".join(f"- {k}" for k in ringkas["bulatan"]))
else:
    st.markdown("- Tidak ada titik batas yang berhingga pada himpunan penyelesaian ini.")

ket = keterangan_hasil(a, b, tanda, c, jenis, hp, d)
if ket:
    st.info("**Keterangan:**\n" + "\n".join(f"- {k}" for k in ket))


# ==========================================
# VISUALISASI
# ==========================================

lim = hitung_batas(a, b, c, hp, jenis, d)

if hp:
    fig_garis = gambar_garis_bilangan(hp, lim, jenis, a, b, c, tanda, d)
    st.pyplot(fig_garis)
    plt.close(fig_garis)

fig_grafik = gambar_grafik(a, b, c, jenis, hp, lim, tanda, d)
st.pyplot(fig_grafik)
plt.close(fig_grafik)

st.divider()
st.caption("Dibuat menggunakan Python dan Streamlit")