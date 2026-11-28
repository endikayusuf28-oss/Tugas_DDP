import streamlit as st

st.set_page_config(page_title="Kalkulator Biaya Kos")
st.title("Kalkulator Biaya Kos Bulanan Endika")

tarif_tambahan = {"Tidak ada": 0, "Laundry": 120000, "Parkir": 35000, "Laundry + Parkir": 155000}
biaya_tetap = [100000, 75000]  # Listrik/air dan kuota/wifi

sewa = st.number_input("Sewa kos / bulan (Rp)", 0, value=900000, step=50000)
makan = st.number_input("Makan / hari (Rp)", 0, value=35000, step=5000)
hari = st.slider("Jumlah hari", 28, 31, 30)
extra = st.selectbox("Tambahan", list(tarif_tambahan))


def hitung_total(sewa_kos, makan_hari, jml_hari, kunci_extra, daftar_tetap):
    total_makan = makan_hari * jml_hari
    return total_makan, sewa_kos + total_makan + tarif_tambahan[kunci_extra] + sum(daftar_tetap)


def rp(angka):
    return f"Rp {angka:,}".replace(",", ".")


if st.button("Hitung Estimasi"):
    total_makan, total = hitung_total(sewa, makan, hari, extra, biaya_tetap)
    st.metric("Total Biaya Kos / Bulan", rp(total), f"Makan: {rp(total_makan)}", delta_color="off")

    if total < 1500000:
        st.success("Pengeluaran tergolong hemat.")
    elif total <= 2500000:
        st.info("Pengeluaran masih wajar.")
    else:
        st.warning("Pengeluaran cukup tinggi, coba kurangi jajan/tambahan.")

    st.caption(
        f"Sewa {rp(sewa)} | Makan {rp(total_makan)} | "
        f"Tambahan {rp(tarif_tambahan[extra])} | Tetap {rp(sum(biaya_tetap))}"
    )
