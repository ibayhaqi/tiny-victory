# Catatan Singkat

Entri ini adalah program Python kecil untuk bounty make.fun
"A Tiny Victory Worth Celebrating". Program menulis satu kalimat
kemenangan kecil sehari-hari, maksimal 160 karakter.

Kalimat aktif saat ini adalah revisi kandidat D, disetujui Imam pada
9 Desember 2026 pukul 08.44 WIB setelah ronde 1 menempatkan kalimat
sebelumnya di peringkat 3/5 (skor 487339):

> The wobbly cafe table steadied on a folded receipt, and for once
> nobody had to hold their cup.

Kalimat sebelumnya (disetujui 7 Desember 2026): "The wobbly cafe table
steadied on a folded receipt, and our drinks stayed exactly where we
put them."

## Pilihan desain

- **Deterministik.** Setiap run menghasilkan kalimat yang sama persis,
  sesuai syarat grader yang menjalankan program dua kali dan membandingkan
  hasilnya.
- **Pustaka standar saja.** Tidak ada dependensi, tidak ada jaringan,
  tidak ada berkas masukan yang dibutuhkan.
- **Validasi bawaan.** Program memeriksa kalimatnya sendiri sebelum
  menulis: tidak kosong, tanpa whitespace di tepi atau spasi ganda,
  tepat satu kalimat berakhiran titik (tanpa `!`/`?` tambahan), satu
  baris, dan tidak lebih dari 160 karakter.
- **Keluaran ganda.** Kalimat dicetak ke stdout dan ditulis ke
  `entry.txt` di direktori `MAKEFUN_OUTPUT_DIR` (bawaan `output/`)
  dengan mode berkas 0644 agar dapat dibaca grader.
- **Detail spesifik, bukan slogan.** Meja kafe yang goyah dan struk
  yang dilipat memberi momen kecil yang konkret; bayarannya kini
  manusiawi — untuk sekali ini tidak ada yang perlu memegang cangkirnya
  — sehingga kehangatannya terasa, sesuai kriteria juri.

## Struktur repository

- `main.py` — entrypoint di root repository
- `LICENSE` — lisensi MIT (disetujui OSI)
- `README.md` — mengikuti template resmi make.fun; placeholder owner,
  repo, dan referral code diisi saat publikasi
- `docs/kandidat-kalimat.md` — kandidat kalimat dan catatan iterasi
- `docs/catatan.md` — catatan singkat ini
- `docs/checklist-bundle-submission.md` — checklist bundle dan submission
- `tests/test_main.py` — uji batas kalimat dan determinisme keluaran

## Menjalankan

```sh
python3 main.py
python3 -m unittest discover -s tests
```

Publikasi repository dan submission bounty ditunda sampai instruksi
berikutnya dari Imam.
