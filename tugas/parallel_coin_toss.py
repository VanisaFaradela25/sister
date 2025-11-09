import streamlit as st
import random
import matplotlib.pyplot as plt

st.title("🎲 Simulasi Parallel Coin Toss (BSP)")

# Input jumlah lemparan & proses
total_tosses = st.number_input("Masukkan jumlah lemparan koin", min_value=10, value=1000, step=10)
num_processes = st.number_input("Masukkan jumlah proses simulasi", min_value=1, value=4, step=1)

if st.button("Jalankan Simulasi"):
    # Bagi tugas ke tiap "proses"
    tosses_per_process = total_tosses // num_processes

    total_heads = 0
    total_tails = 0

    # Simulasi tiap proses (seperti BSP)
    st.write("🔹 Proses perhitungan paralel dimulai...")
    for rank in range(num_processes):
        local_heads = 0
        local_tails = 0
        random.seed(rank + 1)

        for _ in range(tosses_per_process):
            if random.random() < 0.5:
                local_heads += 1
            else:
                local_tails += 1

        st.write(f"Proses {rank} ➜ Heads: {local_heads}, Tails: {local_tails}")
        total_heads += local_heads
        total_tails += local_tails

    # Hasil akhir (penggabungan)
    prop_heads = (total_heads / total_tosses) * 100
    prop_tails = (total_tails / total_tosses) * 100

    st.subheader("📊 Hasil Akhir")
    st.write(f"Total lemparan: {total_tosses}")
    st.write(f"Total Heads: {total_heads} ({prop_heads:.2f}%)")
    st.write(f"Total Tails: {total_tails} ({prop_tails:.2f}%)")

    # Pie chart visualisasi
    fig, ax = plt.subplots()
    ax.pie([total_heads, total_tails], labels=['Heads', 'Tails'], autopct='%1.1f%%', colors=['gold', 'lightblue'])
    ax.set_title("Hasil Lemparan Koin Paralel")
    st.pyplot(fig)
