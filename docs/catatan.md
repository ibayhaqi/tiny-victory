# Catatan Singkat — Revisi Final F

Entri ini adalah program Python kecil untuk bounty make.fun
"A Tiny Victory Worth Celebrating". Tugas programnya sederhana dan
sengaja dibuat sempit: menulis satu kalimat kemenangan kecil
sehari-hari, maksimal 160 karakter, lalu menyerahkannya ke grader
lewat berkas `entry.txt`. Tidak ada jaringan, tidak ada masukan
dari luar, dan tidak ada hasil yang berubah antar-run.

## Kalimat aktif

Kalimat aktif saat ini adalah revisi final kandidat F, dipasang
pada 11 Desember 2026 setelah ronde 2 menempatkan revisi D di
peringkat 4 dari 8 (skor 499199), di luar tiga tempat berbayar.
Persetujuan bersyarat Imam tertanggal 10 Desember 2026 pukul
14.38 WIB ("Setujui ketiganya") mengizinkan revisi final ini
dikirim tanpa menunggu persetujuan baru bila ronde 2 berada di
luar tiga besar.

> The wobbly cafe table steadied on a folded receipt, and we
> finally let go of our cups and just talked.

Kalimat F panjangnya 102 karakter dan terbaca sebagai satu
kalimat utuh yang berakhiran titik.

Riwayat singkat kalimat aktif sebelumnya:

- Kalimat A (disetujui 7 Desember 2026) berakhir dengan bayaran
  benda: minuman tetap di tempatnya. Ronde 1: peringkat 3/5,
  skor 487339.
- Revisi D (disetujui 9 Desember 2026) memindahkan bayaran ke
  orang: untuk sekali ini tidak ada yang perlu memegang
  cangkirnya. Ronde 2: peringkat 4/8, skor 499199.

## Mengapa F

F mempertahankan detail yang sudah terbukti di dua ronde — meja
kafe yang goyah distabilkan struk terlipat — karena detail itu
spesifik, mudah dibayangkan, dan kemenangannya benar-benar
kecil. Yang berubah hanyalah bayarannya, dan perubahan itu
menjawab kelemahan D secara langsung.

D menyatakan kelegaan dalam bentuk negatif: tidak ada yang
*harus* memegang cangkir. Kalimat berhenti sebelum orang
melakukan apa pun. F menunjukkan tindakannya: kami akhirnya
melepas cangkir, lalu cukup berbincang. Pelepasan cangkir adalah
gambar yang terlihat, dan "just talked" adalah bayaran
percabangan yang hangat tanpa perlu dijelaskan lebih jauh.

Alternatif E ("our hands were free for the conversation again")
mengarah ke percakapan yang sama, tetapi menyampaikannya secara
abstrak. Tangan yang bebas adalah keterangan, bukan adegan. F
memilih adegan: tangan melepas, orang berbicara. Terhadap
tetangga ronde 2, pilihan ini penting — pemenang teratas
menang lewat keintiman manusiawi yang konkret, bukan lewat
keterangan tentang perasaan. F mengejar kualitas yang sama
dengan caranya sendiri, tanpa meniru isi entri siapa pun.

## Pilihan desain

- **Deterministik.** Setiap run menghasilkan kalimat yang sama
  persis. Grader menjalankan program lebih dari sekali dan
  membandingkan hasilnya, jadi tidak boleh ada unsur acak,
  waktu, atau lingkungan yang mengubah keluaran.
- **Pustaka standar saja.** Program hanya memakai `os` dari
  pustaka standar Python. Tidak ada dependensi yang perlu
  dipasang dan tidak ada jaringan yang disentuh.
- **Validasi bawaan.** Sebelum menulis apa pun, program
  memeriksa kalimatnya sendiri: tidak kosong, tanpa whitespace
  di tepi, tanpa spasi ganda, satu baris tanpa tab atau baris
  baru, tepat satu tanda akhir kalimat berupa titik, dan tidak
  lebih dari 160 karakter. Bila pemeriksaan gagal, program
  berhenti dengan galat yang jelas alih-alih menulis entri yang
  cacat.
- **Keluaran ganda.** Kalimat dicetak ke stdout untuk dibaca
  manusia dan ditulis ke `entry.txt` di direktori
  `MAKEFUN_OUTPUT_DIR` (bawaan `output/`) dengan mode berkas
  0644 agar dapat dibaca grader. Berkas keluaran selalu diakhiri
  satu baris baru.
- **Detail spesifik, bukan slogan.** Kemenangan kecilnya lahir
  dari kejadian: struk dilipat, meja berhenti goyah, cangkir
  dilepas. Tidak ada kata sifat perayaan yang ditempelkan dari
  luar; rasa senangnya muncul dari adegannya sendiri.

## Struktur repository

- `main.py` — entrypoint di root repository; memuat kalimat F,
  validasi, dan penulisan `entry.txt`
- `LICENSE` — lisensi MIT
- `README.md` — mengikuti template resmi make.fun
- `docs/kandidat-kalimat.md` — kandidat kalimat, kritik, dan
  catatan maturasi tiap ronde
- `docs/catatan.md` — catatan singkat ini
- `docs/checklist-bundle-submission.md` — checklist bundle dan
  submission untuk revisi final
- `docs/publikasi.md` — judul entri final dan batas publikasi
- `tests/test_main.py` — uji batas kalimat, validasi, dan
  determinisme keluaran

## Menjalankan

```sh
python3 main.py
python3 -m unittest discover -s tests
```

Perintah pertama mencetak kalimat F dan menulis
`output/entry.txt`. Perintah kedua menjalankan tujuh test:
kalimat persis revisi F sepanjang 102 karakter, batas 160
karakter, bentuk satu kalimat, penerimaan validasi, penolakan
kalimat terlalu panjang, penolakan varian rusak, serta
determinisme dan keterbacaan berkas keluaran.

## Status

Build revisi final F selesai dan teruji lokal. Bundle dan
submission ke make.fun dilakukan oleh sesi parent setelah build
ini; final bounty berlangsung Sabtu 12 Desember 2026 pukul
15.00 WIB. Fee masuk satu kali sebesar $0.50 sudah terbayar
pada 8 Desember 2026 dengan persetujuan Imam, dan revisi ini
tidak menimbulkan biaya tambahan apa pun.
