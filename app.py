import streamlit as st

st.set_page_config(
    page_title="Kalkulator ARKL",
    page_icon="🌿",
    layout="centered"
)

st.title("Kalkulator ARKL Sederhana")
st.write("Aplikasi sederhana untuk menghitung Intake dan Risk Quotient.")

st.header("Input Parameter")

C = st.number_input("Konsentrasi agen risiko", value=0.5)
R = st.number_input("Laju inhalasi", value=0.83)
tE = st.number_input("Waktu pajanan (jam/hari)", value=8.0)
fE = st.number_input("Frekuensi pajanan (hari/tahun)", value=250)
Dt = st.number_input("Durasi pajanan (tahun)", value=30)
Wb = st.number_input("Berat badan (kg)", value=55.0)
tavg = st.number_input("Periode waktu rata-rata (hari)", value=10950.0)
RfC = st.number_input("RfC", value=0.02)

if Wb > 0 and tavg > 0 and RfC > 0:
    intake = (C * R * tE * fE * Dt) / (Wb * tavg)
    RQ = intake / RfC

    st.header("Hasil Perhitungan")
    st.write("Intake =", intake)
    st.write("RQ =", RQ)

    if RQ <= 1:
        st.success("RQ ≤ 1: Risiko masih aman.")
    else:
        st.error("RQ > 1: Risiko tidak aman.")
else:
    st.warning("Pastikan Wb, tavg, dan RfC lebih dari 0.")
