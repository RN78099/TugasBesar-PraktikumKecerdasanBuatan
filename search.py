"""Lingkungan grid serta algoritma BFS dan DFS (ditulis sendiri)."""
import json
import time
from collections import deque


class Peta:
    def __init__(self, berkas="config.json"):
        with open(berkas) as f:
            self.cfg = json.load(f)
        self.grid = self.cfg["peta"]
        self.baris, self.kolom = len(self.grid), len(self.grid[0])
        if any(len(b) != self.kolom for b in self.grid):
            raise ValueError("Semua baris peta harus sama panjang")
        sel = [(r, c) for r in range(self.baris) for c in range(self.kolom)]
        self.awal = next(p for p in sel if self.grid[p[0]][p[1]] == "S")
        self.tujuan = [p for p in sel if self.grid[p[0]][p[1]] == "T"]
        if len(self.cfg["urgensi"]) != len(self.tujuan):
            raise ValueError("Jumlah urgensi harus sama dengan jumlah tujuan (T)")

    def tetangga(self, p):
        r, c = p
        for dr, dc in ((-1, 0), (0, 1), (1, 0), (0, -1)):  # atas, kanan, bawah, kiri
            a, b = r + dr, c + dc
            if 0 <= a < self.baris and 0 <= b < self.kolom and self.grid[a][b] != "#":
                yield (a, b)

    def biaya_jalur(self, jalur):
        # biaya dihitung saat MEMASUKI sel
        return sum(self.cfg["biaya"][self.grid[r][c]] for r, c in jalur[1:])


def susun_jalur(induk, akhir):
    jalur = []
    while akhir is not None:
        jalur.append(akhir)
        akhir = induk[akhir]
    return jalur[::-1]


def bfs(peta, mulai, target):
    antrean = deque([mulai])          # FIFO
    induk = {mulai: None}
    diperiksa = 0
    while antrean:
        p = antrean.popleft()
        diperiksa += 1
        if p == target:
            return susun_jalur(induk, p), diperiksa
        for q in peta.tetangga(p):
            if q not in induk:
                induk[q] = p
                antrean.append(q)
    return None, diperiksa


def dfs(peta, mulai, target):
    tumpukan = [(mulai, None)]        # LIFO
    induk = {}                        # berisi simpul yang sudah diperiksa
    while tumpukan:
        p, asal = tumpukan.pop()
        if p in induk:
            continue
        induk[p] = asal
        if p == target:
            return susun_jalur(induk, p), len(induk)
        # dibalik agar urutan eksplorasi tetap atas, kanan, bawah, kiri
        for q in reversed(list(peta.tetangga(p))):
            if q not in induk:
                tumpukan.append((q, p))
    return None, len(induk)


ALGORITMA = {"bfs": bfs, "dfs": dfs}


def cari(peta, nama, mulai, target, ulang=1):
    """Jalankan algoritma dan kembalikan laporan lengkap (waktu = rata-rata)."""
    t0 = time.perf_counter()
    for _ in range(ulang):
        jalur, diperiksa = ALGORITMA[nama](peta, mulai, target)
    waktu = (time.perf_counter() - t0) / ulang * 1000
    if jalur is None:
        raise ValueError(f"Tidak ada jalur dari {mulai} ke {target}")
    return {"jalur": jalur, "langkah": len(jalur) - 1, "biaya": peta.biaya_jalur(jalur),
            "diperiksa": diperiksa, "waktu_ms": waktu}
