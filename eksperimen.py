"""Eksperimen Bagian V. Hasil disimpan di folder hasil/."""
import csv
import os
import statistics as st
import matplotlib.pyplot as plt
from search import Peta, cari
from ga import matriks, evaluasi, jalankan_ga, brute_force


def tulis(nama, baris):
    with open(f"hasil/{nama}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=baris[0].keys())
        w.writeheader()
        w.writerows(baris)
    print(f"\n== {nama} ==")
    for b in baris:
        print(b)


os.makedirs("hasil", exist_ok=True)
peta = Peta()

# 1. Pencarian jalur: 5 pasangan titik, waktu rata-rata 100 eksekusi
titik = [peta.awal] + peta.tujuan
tabel = []
for i, j in [(0, 1), (0, 8), (2, 5), (3, 7), (4, 6)]:
    for alg in ("bfs", "dfs"):
        h = cari(peta, alg, titik[i], titik[j], ulang=100)
        tabel.append({"pasangan": f"{titik[i]}-{titik[j]}", "algoritma": alg,
                      "langkah": h["langkah"], "biaya": h["biaya"],
                      "diperiksa": h["diperiksa"], "waktu_ms": round(h["waktu_ms"], 4)})
tulis("pencarian", tabel)

# 2. GA: 4 kombinasi parameter x 5 seed, lalu bandingkan dengan brute force
for alg in ("bfs", "dfs"):
    m = matriks(peta, alg)
    optimal = evaluasi(peta, m, brute_force(peta, m))[0]
    ringkas = []
    plt.figure(figsize=(8, 5))
    for k, variasi in enumerate(peta.cfg["eksperimen_ga"], 1):
        hasil, kurva = [], []
        for seed in range(1, 6):
            urutan, riwayat = jalankan_ga(peta, m, {**peta.cfg["ga"], **variasi, "seed": seed})
            hasil.append(evaluasi(peta, m, urutan)[0])
            kurva.append(riwayat)
        ringkas.append({"kombinasi": f"K{k}", **variasi, "terbaik": min(hasil),
                        "rata2": round(st.mean(hasil), 2), "std": round(st.stdev(hasil), 2),
                        "brute_force": optimal,
                        "selisih_rata2_%": round((st.mean(hasil) - optimal) / optimal * 100, 2)})
        plt.plot([st.mean(x) for x in zip(*kurva)], label=f"K{k}")
    tulis(f"ga_{alg}", ringkas)
    plt.axhline(optimal, color="black", ls="--", label="brute force")
    plt.xlabel("Generasi")
    plt.ylabel("Total biaya + penalti (rata-rata 5 seed)")
    plt.title(f"Konvergensi GA ({alg.upper()})")
    plt.legend()
    plt.savefig(f"hasil/konvergensi_{alg}.png", dpi=150)
    plt.close()
