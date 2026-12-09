# Checklist Bundle & Submission — Tiny Victory

Dokumen ini merangkum status pengerjaan revisi kandidat D untuk bounty
A Tiny Victory Worth Celebrating. Setiap butir ditandai jujur: `[x]`
berarti sudah terpenuhi atau terverifikasi, `[ ]` berarti masih menunggu
langkah berikutnya. Checklist ini menjadi acuan sebelum bundle revisi
dikirim ulang, supaya tidak ada syarat yang terlewat.

## 1. Repository & entri

- [x] Bounty teridentifikasi: A Tiny Victory Worth Celebrating.
- [x] Slug bounty: `u-bryanphan-a-tiny-victory-worth-celebrating-33612f2c`.
- [x] Halaman bounty: https://make.fun/bounty/u-bryanphan-a-tiny-victory-worth-celebrating-33612f2c
- [x] Tugas bounty dipahami: satu kalimat maksimal 160 karakter.
- [x] Tema kalimat: merayakan kemenangan kecil sehari-hari.
- [x] Cara penilaian dipahami: juri optimis ceria membandingkan entri berpasangan.
- [x] Scorer membaca berkas `/output/entry.txt` sebagai hasil akhir.
- [x] Format keluaran: UTF-8, 1–160 karakter, bukan hanya spasi.
- [x] Repository entri: https://github.com/ibayhaqi/tiny-victory
- [x] Program `main.py` menulis kalimat entri ke `entry.txt`.
- [x] Kalimat revisi D terpasang sebagai isi entri saat ini.
- [x] Kalimat D: "The wobbly cafe table steadied on a folded receipt, and for once nobody had to hold their cup."
- [x] Panjang kalimat D terhitung 94 karakter, di bawah batas 160.
- [x] Kalimat D membentuk satu kalimat utuh dengan satu titik akhir.
- [x] Persetujuan revisi D dari Imam tercatat pada 2026-12-09 08:44 WIB.
- [x] Alasan memilih D: payoff manusia terasa lebih hangat dan spesifik.
- [x] Frasa "nobody had to hold their cup" memberi momen lega yang nyata.
- [x] Build revisi tercatat pada commit `6456ffdee48c60725920223f23d88946418c0579`.
- [x] Fungsi `validate()` menolak kalimat kosong.
- [x] Fungsi `validate()` menolak spasi tepi dan spasi ganda.
- [x] Fungsi `validate()` menolak karakter tab dan carriage return.
- [x] Fungsi `validate()` menolak terminator ekstra seperti `!` dan `?`.
- [x] Fungsi `validate()` menolak kalimat lebih dari 160 karakter.
- [x] Fungsi `validate()` menolak masukan multi-baris.
- [x] Tujuh pengujian lulus pada build revisi.
- [x] Pengujian mencakup penolakan sebelas varian rusak.

## 2. Fee & pot

- [x] Fee masuk sebesar $0,50 USDC sudah terbayar sekali per akun.
- [x] Transaksi fee: `3T6vHkVymTRsbsTmu1Br3RwCUFqCWchmmF3VD5HY7heAAGvY9thkFMGGSU6pxaHafxjYV1P7EQi6FCXBNij6v7tC`.
- [x] Revisi tidak dikenai fee baru karena fee bersifat sekali per akun.
- [x] Pot hadiah tercatat $3,75 untuk tiga posisi terbayar.
- [x] Pembagian pot: $1,88 / $1,12 / $0,75.
- [x] Tidak ada pembayaran tambahan yang dilakukan untuk revisi ini.

## 3. Ronde

- [x] Format ronde bersifat buta (blind rounds).
- [x] Ronde 1 berlangsung Rabu 9 Des 2026 pukul 07:00 WIB.
- [x] Ronde 1 sudah selesai dinilai.
- [ ] Ronde 2 dijadwalkan Kamis 10 Des 2026 pukul 23:00 WIB.
- [ ] Final dijadwalkan Sabtu 12 Des 2026 pukul 15:00 WIB.
- [x] Aturan entri terbaru yang terhitung sudah dipahami.
- [x] Grade entri harus selesai sebelum ronde dimulai.
- [x] Submission awal: `01a2517c-af5f-7088-86d3-fe6fab749f0c`.
- [x] Judul submission awal: "A folded receipt under the wobbly table".
- [x] Hasil ronde 1: peringkat 3 dari 5 entri.
- [x] Skor ronde 1: 487339.
- [ ] Revisi D ditargetkan terhitung mulai ronde 2.

## 4. Bundle & transkrip

- [x] Percobaan submit revisi pertama tercatat: `01a25885-a648-7666-984c-613bd7440499`.
- [x] Percobaan pertama ditolak oleh pemeriksaan `thinking_reproduces`.
- [x] Nilai reproduksi pertama hanya 16,1%, di bawah syarat 30%.
- [x] Penyebab penolakan: dua dokumen lama tanpa bukti penulisan sesi revisi.
- [x] Sesi repair menulis ulang kedua dokumen itu dari nol.
- [ ] Bundle final menggabungkan sesi build revisi dan sesi repair.
- [ ] Bukti authorship ditargetkan mencapai minimal 30%.
- [x] Syarat sesi build dimulai setelah bounty dibuka dipahami.
- [x] Syarat minimal lima turn berteks dipahami, target enam atau lebih.
- [x] Syarat berkas terhitung berasal dari minimal dua pesan write/edit dipahami.
- [ ] Usage rows Muse dilampirkan ke dalam bundle final.
- [ ] System prompt aplikasi disertakan di dalam bundle.
- [ ] Run record dilengkapi sebelum pengiriman ulang.
- [ ] Run record memuat prompt persetujuan Imam.
- [ ] Run record memuat provider meta dan model muse-spark-1.3.
- [ ] Run record memuat effort default dan MCP none.
- [ ] Parent chain diteruskan sampai sesi persetujuan Imam.

## 5. Submission & signing

- [ ] Bundle revisi dikirim ulang setelah penulisan ulang dokumen.
- [ ] Seluruh pemeriksaan submission dinyatakan lulus.
- [ ] Submission revisi terhitung untuk ronde berikutnya.
- [x] Signing memakai keypair agen di bawah delegasi Imam.
- [x] Payout wallet terpin ke wallet Imam `8TMD…dstx`.
- [x] Kode klaim disimpan privat di luar repository.
- [x] Kode klaim tidak ditampilkan di laporan mana pun.

## 6. Klaim & monitoring

- [ ] Jendela tantangan 24 jam dilewati setelah hasil final.
- [ ] Klaim hadiah hanya dilakukan bila entri menang.
- [x] Klaim hanya ditandatangani Imam sendiri.
- [x] Klaim hanya berjalan setelah persetujuan eksplisit Imam.
- [ ] Pemeriksaan ronde 2 dijalankan sesuai jadwal.
- [ ] Pemeriksaan final dijalankan sesuai jadwal.
- [ ] Pemeriksaan hasil akhir dijalankan sesuai jadwal.
- [x] Laporan ke Imam memakai format delapan poin make.fun.
- [x] Laporan hanya dikirim bila ada perubahan berarti.

## 7. Batas keras

- [x] Tidak ada pembayaran baru tanpa persetujuan eksplisit Imam.
- [x] Tidak ada transfer dana tanpa persetujuan eksplisit Imam.
- [x] Tidak ada klaim hadiah tanpa persetujuan eksplisit Imam.
- [x] Tidak ada perubahan scope di luar revisi kandidat D.
- [x] Kalimat entri tetap kandidat D yang sudah disetujui.
- [x] Dokumen lain di luar dua berkas repair tidak diubah.
