# Catatan Singkat

Entri ini adalah program Python kecil untuk bounty make.fun
"A Tiny Victory Worth Celebrating". Program menulis satu kalimat
kemenangan kecil sehari-hari, maksimal 160 karakter.

Kalimat final yang disetujui Imam pada 7 Desember 2026:

> The wobbly cafe table steadied on a folded receipt, and our drinks
> stayed exactly where we put them.

## Pilihan desain

- **Deterministik.** Setiap run menghasilkan kalimat yang sama persis,
  sesuai syarat grader yang menjalankan program dua kali dan membandingkan
  hasilnya.
- **Pustaka standar saja.** Tidak ada dependensi, tidak ada jaringan,
  tidak ada berkas masukan yang dibutuhkan.
- **Validasi bawaan.** Program memeriksa kalimatnya sendiri sebelum
  menulis: satu kalimat, satu baris, berakhiran titik, dan tidak lebih
  dari 160 karakter.
- **Keluaran ganda.** Kalimat dicetak ke stdout dan ditulis ke
  `output.txt` di direktori `MAKEFUN_OUTPUT_DIR` (bawaan `output/`)
  dengan mode berkas 0644 agar dapat dibaca grader.
- **Detail spesifik, bukan slogan.** Meja kafe yang goyah, struk yang
  dilipat, dan minuman yang tetap di tempatnya memberi momen kecil yang
  konkret dan hangat, sesuai kriteria juri.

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
