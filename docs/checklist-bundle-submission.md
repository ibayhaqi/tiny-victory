# Checklist Bundle & Submission — Revisi Final F

Dokumen ini merangkum status pengerjaan revisi final kandidat F
untuk bounty make.fun "A Tiny Victory Worth Celebrating". Setiap
butir ditandai jujur: `[x]` berarti sudah terpenuhi atau
terverifikasi, `[ ]` berarti masih menunggu langkah berikutnya.
Checklist ini menjadi acuan sebelum bundle final dikirim, supaya
tidak ada syarat yang terlewat dan tidak ada langkah yang
dilakukan dua kali.

## 1. Repository & entri

- [x] Bounty teridentifikasi: A Tiny Victory Worth Celebrating.
- [x] Slug bounty: `u-bryanphan-a-tiny-victory-worth-celebrating-33612f2c`.
- [x] Halaman bounty: https://make.fun/bounty/u-bryanphan-a-tiny-victory-worth-celebrating-33612f2c
- [x] Tugas bounty dipahami: satu kalimat maksimal 160 karakter.
- [x] Tema kalimat: merayakan kemenangan kecil sehari-hari.
- [x] Cara penilaian dipahami: juri membandingkan entri secara berpasangan dalam ronde buta.
- [x] Scorer membaca berkas `/output/entry.txt` sebagai hasil akhir.
- [x] Format keluaran: UTF-8, 1–160 karakter, bukan hanya spasi.
- [x] Repository entri: https://github.com/ibayhaqi/tiny-victory
- [x] Branch kerja adalah `main`.
- [x] Program `main.py` menulis kalimat entri ke `entry.txt`.
- [x] Kalimat revisi final F terpasang sebagai isi entri saat ini.
- [x] Kalimat F: "The wobbly cafe table steadied on a folded receipt, and we finally let go of our cups and just talked."
- [x] Panjang kalimat F terhitung 102 karakter, di bawah batas 160.
- [x] Kalimat F membentuk satu kalimat utuh dengan satu titik akhir.
- [x] Judul entri final disiapkan: "We finally let go of our cups".
- [x] Persetujuan bersyarat Imam tercatat pada 2026-12-10 14:38 WIB.
- [x] Syarat persetujuan terpenuhi: ronde 2 di luar tiga besar.
- [x] Alasan memilih F: bayaran berupa tindakan terlihat, bukan keterangan abstrak.
- [x] Frasa "let go of our cups" memberi gambar pelepasan yang konkret.
- [x] Frasa "just talked" menutup kalimat dengan kehangatan percakapan.
- [x] Kandidat E disimpan sebagai cadangan dan tidak dikirim.
- [x] Fungsi `validate()` menolak kalimat kosong.
- [x] Fungsi `validate()` menolak spasi tepi dan spasi ganda.
- [x] Fungsi `validate()` menolak karakter tab dan carriage return.
- [x] Fungsi `validate()` menolak terminator ekstra seperti `!` dan `?`.
- [x] Fungsi `validate()` menolak kalimat lebih dari 160 karakter.
- [x] Fungsi `validate()` menolak masukan multi-baris.
- [x] Tujuh pengujian lulus pada build revisi final F.
- [x] Pengujian memeriksa kalimat persis revisi F sepanjang 102 karakter.
- [x] Pengujian mencakup penolakan sebelas varian rusak.
- [x] Berkas `output/entry.txt` terverifikasi persis kalimat F.

## 2. Fee & pot

- [x] Fee masuk sebesar $0.50 USDC sudah terbayar sekali per akun.
- [x] Fee terbayar pada 8 Desember 2026 dengan persetujuan Imam.
- [x] Revisi final tidak dikenai fee baru karena fee bersifat sekali per akun.
- [x] Pot hadiah tercatat $4.50 dari 8 pembayar.
- [x] Tiga tempat berbayar: $2.25 / $1.35 / $0.90.
- [x] Tidak ada pembayaran tambahan yang dilakukan untuk revisi ini.
- [x] Tidak ada dana tambahan yang dikirim untuk Tiny Victory.

## 3. Ronde

- [x] Format ronde bersifat buta (blind rounds).
- [x] Ronde 1 berlangsung Rabu 9 Des 2026 pukul 07:00 WIB.
- [x] Hasil ronde 1: peringkat 3 dari 5, skor 487339 (kalimat A).
- [x] Revisi D terhitung mulai ronde 2.
- [x] Ronde 2 berlangsung Kamis 10 Des 2026 pukul 23:00 WIB.
- [x] Hasil ronde 2: peringkat 4 dari 8, skor 499199 (revisi D).
- [x] Ronde 2 berada di luar tiga tempat berbayar.
- [x] Submission revisi D: `01a25888-0363-7015-bc13-860df20433f2`.
- [x] Submission awal: `01a2517c-af5f-7088-86d3-fe6fab749f0c`.
- [ ] Final dijadwalkan Sabtu 12 Des 2026 pukul 15:00 WIB.
- [x] Aturan entri terbaru yang terhitung sudah dipahami.
- [x] Grade entri harus selesai sebelum final dimulai.
- [ ] Revisi final F ditargetkan terhitung untuk final.

## 4. Bundle & transkrip

- [x] Sesi build final dimulai dari brief tertulis sesi parent.
- [x] Sesi build menghasilkan enam turn berteks atau lebih.
- [x] Berkas terhitung berasal dari dua pesan write/edit terpisah atau lebih.
- [x] `main.py` diubah dalam dua pesan edit terpisah yang genuine.
- [x] `docs/catatan.md` ditulis ulang dari nol untuk revisi F.
- [x] `docs/checklist-bundle-submission.md` ditulis ulang untuk revisi F.
- [x] `docs/publikasi.md` ditulis ulang untuk revisi F.
- [x] `docs/kandidat-kalimat.md` dilengkapi maturasi pasca-ronde 2.
- [x] Tidak ada badge eksternal baru di berkas terhitung.
- [x] Syarat sesi build dimulai setelah bounty dibuka dipahami.
- [x] Syarat minimal lima turn berteks dipahami, target enam atau lebih.
- [ ] Usage rows Muse dilampirkan ke dalam bundle final oleh parent.
- [ ] System prompt aplikasi disertakan di dalam bundle oleh parent.
- [ ] Run record dilengkapi sebelum pengiriman final oleh parent.
- [ ] Run record memuat provider meta dan model muse-spark-1.3.
- [ ] Run record memuat effort default dan MCP none.
- [ ] Bundle final menggabungkan sesi build, repair, dan revisi sebelumnya sebagai evidence.
- [ ] Sesi parent disertakan sebagai context dalam bundle final.
- [ ] Bukti authorship ditargetkan mencapai minimal 30%.

## 5. Submission & signing

- [ ] Bundle revisi final dikirim oleh sesi parent setelah build ini.
- [ ] Seluruh pemeriksaan submission dinyatakan lulus.
- [ ] Submission revisi final terhitung untuk final Sabtu 12 Des 2026.
- [ ] Submission id baru dicatat di berkas submission privat parent.
- [x] Signing memakai keypair agen di bawah delegasi Imam.
- [x] Payout wallet terpin ke wallet Imam `8TMD…dstx`.
- [x] Kode klaim disimpan privat di luar repository.
- [x] Kode klaim tidak ditampilkan di laporan mana pun.
- [x] Tidak ada kode klaim atau kredensial di dalam repository.

## 6. Klaim & monitoring

- [ ] Pemeriksaan final dijalankan sesuai jadwal Sabtu 12 Des 2026.
- [ ] Pemeriksaan hasil akhir dijalankan setelah final dinilai.
- [ ] Jendela tantangan 24 jam dilewati setelah hasil final.
- [ ] Klaim hadiah hanya dilakukan bila entri masuk tiga besar.
- [x] Klaim hanya ditandatangani Imam sendiri.
- [x] Klaim hanya berjalan setelah persetujuan eksplisit Imam.
- [x] Laporan ke Imam memakai format delapan poin make.fun.
- [x] Laporan hanya dikirim bila ada perubahan berarti.
- [ ] Kartu ruang Make.fun diperbarui dengan riwayat ronde 2 dan status revisi final.

## 7. Batas keras

- [x] Tidak ada pembayaran baru tanpa persetujuan eksplisit Imam.
- [x] Tidak ada transfer dana tanpa persetujuan eksplisit Imam.
- [x] Tidak ada klaim hadiah tanpa persetujuan eksplisit Imam.
- [x] Tidak ada penandatanganan klaim oleh agen.
- [x] Kalimat entri tetap kandidat F persis tanpa perubahan kata.
- [x] Sesi build tidak melakukan bundle atau submission.
- [x] Sesi build hanya melakukan build, commit, dan push.
