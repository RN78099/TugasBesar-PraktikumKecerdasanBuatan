"""Program utama. Contoh: python main.py --algoritma bfs"""
import argparse
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from search import Peta
from ga import matriks, evaluasi, jalankan_ga


def gambar(peta, jalur, urutan, judul, simpan=None):
    kode = {"#": 0, "L": 2, "B": 3}
    plt.figure(figsize=(7, 7))
    plt.imshow([[kode.get(s, 1) for s in b] for b in peta.grid],
               cmap=ListedColormap(["#222222", "#ffffff", "#b98b56", "#e57373"]), vmin=0, vmax=3)
    plt.plot([c for _, c in jalur], [r for r, _ in jalur], color="#1565c0", lw=2, alpha=.7)
    plt.text(peta.awal[1], peta.awal[0], "S", ha="center", va="center", weight="bold")
    for no, gen in enumerate(urutan, 1):
        r, c = peta.tujuan[gen]
        plt.scatter(c, r, s=250, color="#ffd54f", zorder=3)
        plt.text(c, r, str(no), ha="center", va="center", zorder=4)
    plt.title(judul)
    plt.xticks([])
    plt.yticks([])
    plt.tight_layout()
    if simpan:
        plt.savefig(simpan, dpi=150)
    else:
        plt.show()
    plt.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--algoritma", choices=["bfs", "dfs"])
    ap.add_argument("--config", default="config.json")
    ap.add_argument("--simpan", help="simpan gambar ke berkas, mis. rute.png")
    args = ap.parse_args()
    nama = args.algoritma or input("Pilih algoritma (bfs/dfs): ").strip().lower()
    if nama not in ("bfs", "dfs"):
        raise SystemExit("Algoritma harus bfs atau dfs")

    peta = Peta(args.config)
    m = matriks(peta, nama)
    urutan, _ = jalankan_ga(peta, m, peta.cfg["ga"])

    jalur, posisi = [peta.awal], 0
    print(f"\nAlgoritma: {nama.upper()} + GA")
    for gen in urutan:
        h = m[posisi, gen + 1]
        print(f"-> T{gen + 1} {peta.tujuan[gen]} urgensi={peta.cfg['urgensi'][gen]} "
              f"langkah={h['langkah']} biaya={h['biaya']} diperiksa={h['diperiksa']} "
              f"waktu={h['waktu_ms']:.3f} ms")
        print("   jalur:", h["jalur"])
        jalur += h["jalur"][1:]
        posisi = gen + 1
    total, biaya, penalti = evaluasi(peta, m, urutan)
    print(f"Langkah={len(jalur) - 1} Biaya={biaya} Penalti={penalti} Total={total}")
    gambar(peta, jalur, urutan, f"{nama.upper()} + GA | total {total}", args.simpan)


if __name__ == "__main__":
    main()
