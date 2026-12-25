"""Genetic Algorithm untuk urutan kunjungan. Kromosom = permutasi indeks tujuan."""
import random
from itertools import permutations
from search import cari


def matriks(peta, algoritma):
    """Hasil pencarian antar semua titik. Indeks 0 = awal, 1..n = tujuan."""
    titik = [peta.awal] + peta.tujuan
    return {(i, j): cari(peta, algoritma, a, b)
            for i, a in enumerate(titik) for j, b in enumerate(titik) if i != j}


def evaluasi(peta, m, urutan):
    """Total = biaya jalur + penalti ambang tegas (lebih kecil lebih baik)."""
    aturan = peta.cfg["aturan"]
    biaya = penalti = posisi = 0
    for gen in urutan:
        biaya += m[posisi, gen + 1]["biaya"]
        posisi = gen + 1
        penting = peta.cfg["urgensi"][gen] >= aturan["ambang_prioritas"]
        if penting and biaya > aturan["batas_biaya_tiba"]:
            penalti += (biaya - aturan["batas_biaya_tiba"]) * aturan["penalti_per_biaya"]
    return biaya + penalti, biaya, penalti


def order_crossover(a, b, rng):
    """OX: salin potongan dari a, sisanya diisi sesuai urutan di b."""
    i, j = sorted(rng.sample(range(len(a) + 1), 2))
    potongan = a[i:j]
    sisa = [g for g in b if g not in potongan]
    return sisa[:i] + potongan + sisa[i:]


def mutasi(anak, p, rng):
    """Tukar dua gen dengan peluang p."""
    if rng.random() < p:
        i, j = rng.sample(range(len(anak)), 2)
        anak[i], anak[j] = anak[j], anak[i]
    return anak


def jalankan_ga(peta, m, par):
    rng = random.Random(par["seed"])
    n = len(peta.tujuan)

    def fitness(k):               # fitness besar = solusi baik
        return 1 / (1 + evaluasi(peta, m, k)[0])

    def seleksi(pop):             # tournament selection
        return max(rng.sample(pop, par["turnamen"]), key=fitness)

    pop = [rng.sample(range(n), n) for _ in range(par["populasi"])]
    riwayat = []
    for _ in range(par["generasi"]):
        pop.sort(key=fitness, reverse=True)
        baru = [k[:] for k in pop[:par["elit"]]]      # elitism
        while len(baru) < par["populasi"]:
            a, b = seleksi(pop), seleksi(pop)
            anak = order_crossover(a, b, rng) if rng.random() < par["p_crossover"] else a[:]
            baru.append(mutasi(anak, par["p_mutasi"], rng))
        pop = baru
        riwayat.append(evaluasi(peta, m, max(pop, key=fitness))[0])
    return max(pop, key=fitness), riwayat


def brute_force(peta, m):
    return min(permutations(range(len(peta.tujuan))), key=lambda u: evaluasi(peta, m, u)[0])
