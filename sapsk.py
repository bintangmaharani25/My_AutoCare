import streamlit as st
import sqlite3
from datetime import datetime, timedelta

# ==========================
# Database
# ==========================
conn = sqlite3.connect("autocare.db", check_same_thread=False)
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS servis (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT,
    kendaraan TEXT,
    plat TEXT,
    servis_terakhir TEXT
)
""")
conn.commit()

# ==========================
# Tampilan
# ==========================
st.title("🚗 My AutoCare")
st.subheader("Pengingat Servis Kendaraan")

menu = st.sidebar.selectbox(
    "Menu",
    ["Tambah Data", "Lihat Data"]
)

# ==========================
# Tambah Data
# ==========================
if menu == "Tambah Data":

    nama = st.text_input("Nama Pemilik")
    kendaraan = st.text_input("Jenis/Merek Kendaraan")
    plat = st.text_input("Nomor Polisi")
    tanggal = st.date_input("Tanggal Servis Terakhir")

    if st.button("Simpan"):

        c.execute(
            "INSERT INTO servis(nama,kendaraan,plat,servis_terakhir) VALUES(?,?,?,?)",
            (nama, kendaraan, plat, str(tanggal))
        )

        conn.commit()

        st.success("Data berhasil disimpan!")

# ==========================
# Lihat Data
# ==========================
elif menu == "Lihat Data":

    data = c.execute("SELECT * FROM servis").fetchall()

    if data:

        for d in data:

            servis = datetime.strptime(d[4], "%Y-%m-%d")
            berikutnya = servis + timedelta(days=60)

            st.write("### 🚘", d[2])

            st.write("Nama :", d[1])
            st.write("Plat :", d[3])
            st.write("Servis Terakhir :", d[4])
            st.write("Servis Berikutnya :", berikutnya.date())

            if datetime.now().date() >= berikutnya.date():
                st.error("🔴 Sudah waktunya servis!")
            else:
                st.success("🟢 Kendaraan masih aman.")

            st.write("---")

    else:
        st.info("Belum ada data.")