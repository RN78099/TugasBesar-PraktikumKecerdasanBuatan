# Agen Pengantar pada Grid: BFS, DFS, dan Genetic Algorithm

## Cara menjalankan (Python 3.8+)
    pip install -r requirements.txt
    python main.py                     # memilih bfs/dfs saat diminta
    python main.py --algoritma bfs --simpan rute.png
    python eksperimen.py               # tabel CSV dan kurva di folder hasil/

## Berkas
- config.json : peta, biaya, urgensi, ambang, parameter GA
- search.py   : lingkungan, BFS, DFS
- ga.py       : GA (tournament, order crossover, swap mutation, elitism) dan brute force
- main.py     : program utama dan visualisasi
- eksperimen.py : pengujian

## Simbol peta
S awal, T tujuan, # rintangan, . mulus (1), L lumpur (3), B bahaya (5).
`urgensi` mengikuti urutan T dibaca per baris, dari kiri ke kanan.

## Aturan prioritas (ambang tegas, tanpa Fuzzy)
Tujuan dengan urgensi >= 70 adalah prioritas. Bila biaya kumulatif saat tiba > 60,
penalti = (biaya tiba - 60) x 2.

## Referensi dan bantuan AI
Kode disusun dengan bantuan Claude (Anthropic). Pustaka: Matplotlib.

## Video demo (opsional)
Tautan: -
