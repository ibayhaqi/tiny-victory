# Catatan — A Tiny Victory Worth Celebrating (Revisi Final T1b)

Catatan kerja entri make.fun "A Tiny Victory Worth Celebrating"
oleh @ibayhaqi. Dokumen ini ditulis ulang dari nol pada Sabtu
12 Desember 2026 pagi untuk revisi final T1b, menggantikan
catatan revisi F. Isinya hanya hal yang aman dibaca publik:
tidak ada kode klaim, kredensial, atau materi penandatanganan
di berkas ini maupun berkas repo mana pun.

## Kalimat final T1b

"The wobbly cafe table steadied on a folded receipt, and we let
our coffee go cold because nobody wanted to be the first to
leave."

- Panjang 129 karakter, satu kalimat, di bawah batas 160
  karakter yang ditetapkan brief bounty.
- Keputusan final Imam pada Jumat 11 Desember 2026 pukul
  20.54 WIB: tukar incumbent F ke teks T1b persis seperti di
  atas, tanpa mengubah satu kata pun.
- Scorer membaca kalimat dari `/output/entry.txt` yang ditulis
  `main.py`; menjalankan `python3 main.py` selalu menghasilkan
  kalimat yang sama secara deterministik.

## Mengapa T1b, bukan F

Revisi F berbunyi "...and we finally let go of our cups and
just talked." Jangkarnya sama kuatnya — meja kafe bergoyang
yang distabilkan struk terlipat sudah terbukti di dua ronde —
tetapi bayarannya berhenti pada frasa abstrak "just talked".
Pembaca diberi tahu bahwa percakapan terjadi, tanpa detail
yang bisa dirasakan.

T1b mempertahankan jangkar meja dan struk itu, lalu mengganti
bayarannya dengan pengorbanan kecil yang konkret dan sensorik:
kopi yang sengaja dibiarkan dingin. Kata "let" penting —
kopi dingin di sini dipilih sadar, bukan dialami sebagai
kecelakaan — dan alasannya, "because nobody wanted to be the
first to leave", adalah kehangatan yang ditunjukkan lewat
tindakan, bukan dinyatakan. Itu melayani kriteria juri 2
(detail spesifik yang memancing senyum) dan kriteria 4
(kehangatan yang dapat dibagikan siapa pun), tanpa
mengorbankan kriteria kemenangan kecil sehari-hari dan satu
kalimat yang bersih.

Pola ini juga belajar dari tetangga ronde 2: entri di atas
kita menang lewat tindakan intim yang terlihat dan kepuasan
sensorik yang presisi. Kopi yang mendingin karena tak ada yang
mau pulang duluan memberi keduanya dalam satu adegan kafe
yang sama.

## Riwayat ronde

- Ronde 1: peringkat 3 dari 5, skor 487339, dengan kalimat A
  ("...and our drinks stayed exactly where we put them.").
  Tempat berbayar terakhir, tetapi bayaran berhenti di benda.
- Ronde 2: peringkat 4 dari 8, skor 499199, dengan revisi D
  ("...and for once nobody had to hold their cup."). Skor
  naik tipis, peringkat turun karena lapangan membesar; satu
  tempat di luar tiga tempat berbayar.
- Revisi F sempat terpasang dan terkirim sebagai incumbent
  untuk final, lalu keputusan final Imam menukarnya ke T1b
  pada pagi hari final agar bayarannya lebih konkret.
- Final: Sabtu 12 Desember 2026 pukul 15.00 WIB. Skor ronde
  awal tidak terbawa; seluruh entri terhitung dinilai ulang
  pada final, jadi yang menentukan adalah kalimat terakhir
  yang terhitung sebelum penilaian.

## Lapangan dan hadiah

- Pot $4.50 untuk tiga tempat berbayar: $2.25 untuk peringkat
  pertama, $1.35 untuk kedua, $0.90 untuk ketiga.
- Lapangan saat catatan ini ditulis: 8 pembayar, 14
  submission. Hanya entri terbaru tiap akun yang terhitung,
  jadi jumlah pesaing efektif mengikuti jumlah pembayar.
- Fee entri $0.50 sudah terbayar sekali per akun pada
  8 Desember 2026. Revisi tidak memerlukan fee baru, dan
  build T1b ini tidak membayar apa pun.
- Peluang jujur: kita masuk final dari posisi 4/8 di ronde 2,
  tepat di luar tempat berbayar, dengan jarak tipis ke
  peringkat 3 dan pesaing dekat di belakang. T1b memperkuat
  bayaran yang selama ini jadi titik lemah, tetapi hasil
  final tetap bergantung pada penilaian ulang seluruh
  lapangan; tidak ada jaminan masuk tiga besar.

## Pilihan desain

- Deterministik: setiap run menghasilkan kalimat yang sama
  persis, tanpa unsur acak, waktu, atau lingkungan.
- Pustaka standar saja: program hanya memakai `os`; tidak ada
  dependensi dan tidak ada jaringan.
- Validasi bawaan: sebelum menulis, program memeriksa kalimat
  tidak kosong, tanpa whitespace tepi atau spasi ganda, satu
  baris, tepat satu titik akhir, dan maksimal 160 karakter.
- Keluaran ganda: kalimat dicetak ke stdout dan ditulis ke
  `entry.txt` di `MAKEFUN_OUTPUT_DIR` (bawaan `output/`)
  dengan mode 0644 dan satu baris baru di akhir.

## Batas dan tanggung jawab

- Klaim hadiah, bila menang, hanya dilakukan Imam sendiri
  dengan wallet-nya; sesi build ini tidak mengklaim,
  menandatangani, mentransfer, atau membayar apa pun.
- Kode klaim disimpan privat di luar repository dan tidak
  pernah ditulis ke berkas repo.
- Tugas sesi build Sabtu pagi ini hanya membangun, menguji,
  commit, dan push revisi T1b. Bundle dan submit dilakukan
  sesi parent setelah build selesai, cukup awal agar grading
  selesai sebelum penilaian final pukul 15.00 WIB.
- Bila revisi gagal terkirim, incumbent F tetap berlaku
  sebagai entri terhitung; tidak ada keadaan tanpa entri.
