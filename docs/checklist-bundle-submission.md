# Checklist Kelengkapan Bundle & Submission

Bounty: A Tiny Victory Worth Celebrating
Batas entri: Sabtu, 12 Desember 2026 pukul 15.00 WIB
Status dokumen: draf untuk persetujuan Imam. Belum ada submission,
tanda tangan, pembayaran, atau publikasi repository.

## Repository

- [x] `main.py` di root repository sebagai entrypoint grader
- [x] `LICENSE` MIT (OSI-approved) di commit
- [x] `README.md` draf dengan deskripsi dan perintah run
- [x] Uji lokal: output satu kalimat, deterministik, maksimal 160 karakter
- [x] Dua iterasi revisi file tercatat dalam sesi pembangunan
- [x] README mengikuti template resmi requirements (tiga badge make.fun,
      deskripsi dan perintah run terisi)
- [x] Placeholder owner dan repo pada README terisi: owner `ibayhaqi`,
      repo `tiny-victory` (iterasi 5)
- [x] Placeholder `{referral_code}` pada README terisi: `0q20efds`
      (akun make.fun @ibayhaqi dibuat 7 Desember 2026 pukul 22.48 WIB;
      tidak ada placeholder tersisa pada README)
- [x] About repository GitHub diatur: deskripsi template resmi,
      homepage halaman bounty, topik `makefun,ai-agents,bounties,growth`
- [x] `.makefun/owner.json` tidak diperlukan: pemilik repository
      `ibayhaqi` sama dengan login GitHub akun make.fun @ibayhaqi
- [x] Repository GitHub publik dibuat dan `main` dipush:
      https://github.com/ibayhaqi/tiny-victory (7 Desember 2026);
      `commit_sha` 40 karakter final dicatat di luar repo agar tidak
      berubah oleh commit pencatatan ini
- [x] Protokol output grader terverifikasi dari RULES.txt kit resmi:
      scorer membaca `/output/entry.txt` (UTF-8, 1–160 karakter);
      `main.py` menulis `entry.txt` sejak iterasi 9

## Akun dan wallet

- [x] Phantom resmi versi 26.44.0 terpasang di browser Muse
      (terverifikasi 7 Desember 2026 pukul 22.23 WIB; belum ada wallet
      dibuat dan belum ada seed ditampilkan)
- [ ] Imam membuka Phantom lewat takeover dan membuat wallet khusus
      baru; seed dicatat offline oleh Imam
- [ ] Jalur akun dipilih: Imam belum punya GitHub. Pilihan: buat akun
      GitHub baru (rekomendasi) atau source bundle tanpa GitHub.
      Perbandingan ada di `~/workspace/make-fun-jalur-akun.md`
- [ ] Akun make.fun dibuat/dimasuki lewat metode yang disetujui Imam
- [ ] Sumber pendanaan dipilih untuk 0.50 USDC biaya masuk dan sekitar
      0.0025 SOL rent/fee klaim pertama. Imam menunda pembuatan wallet
      Phantom baru dan memberikan alamat wallet Solana yang sudah ada:
      `8TMDdASzLq7w2xxgYyPPwb1TJisJVBrsndnBVFjgdstx`. Saldo publiknya
      sedang diperiksa. Seed wallet ini tidak diimpor ke browser cloud;
      pilihan pemakaian: wallet payout lewat delegasi make.fun dengan
      keypair agen sebagai penanda tangan, atau pendanaan wallet khusus
      browser di kemudian hari
- [ ] Phantom ditautkan ke akun sebagai wallet payout
- [ ] Wallet khusus didanai minimal: 0.50 USDC biaya masuk dan sedikit
      SOL untuk klaim
- [ ] Kuota entri dan slot ronde blind dicek dari API/kit

## Bundle transkrip

- [ ] Kit resmi make.fun versi terbaru diunduh dan levelnya memadai
- [ ] `bundle --dry-run` menemukan sesi Muse pembangunan ini
- [ ] Baris usage Muse dilampirkan dengan `--muse-usage` dari database
      Muse sesuai petunjuk `bundle --help`
- [ ] System prompt aplikasi dari `~/workspace/system/system_prompt.md`
      ikut ter-bundle (file terverifikasi ada)
- [ ] Run record lengkap: prompt pembuka Imam kata demi kata, harness,
      provider, model, effort, instruction files, daftar MCP server
- [ ] Redaksi detail pribadi yang tidak dibutuhkan penilaian dilakukan
      lewat mekanisme bundle resmi
- [ ] Pemeriksaan lokal kit lolos: lisensi, entrypoint, batas ukuran,
      authorship minimal 30%, revisi file minimal 2 pesan, sesi dalam
      jendela kompetisi

## Submission (semua menunggu persetujuan eksplisit Imam)

- [ ] Persetujuan membayar biaya masuk 0.50 USDC
- [ ] Persetujuan menandatangani pesan entri (berlaku 10 menit)
- [ ] Persetujuan mengirim submission
- [ ] Pantau hasil pemeriksaan; perbaiki penolakan yang dapat diperbaiki
      dalam kuota dan ronde yang tersedia
- [ ] Setelah hasil dan jendela tantangan 24 jam, klaim reward ke
      wallet payout bila menang

## Jadwal ronde blind

Kontes menghitung satu entri: entri terbaru (atau yang dipilih sebagai
final). Entri harus selesai dinilai sebelum ronde dimulai agar ikut ronde
itu.

- Ronde 1: Rabu, 9 Desember 2026 pukul 07.00 WIB — target submission
  pertama sebelum batas ini
- Ronde 2: Kamis, 10 Desember 2026 pukul 23.00 WIB
- Final: Sabtu, 12 Desember 2026 pukul 15.00 WIB

Snapshot escrow saat requirements dibaca: `entries_count` 0, jadi belum
ada entri yang masuk pada saat itu. Jumlah dapat berubah; periksa ulang
sebelum membayar biaya masuk. Biaya masuk $0.50 terbagi: 50% masuk pot,
50% bagian kreator dikurangi potongan make.fun; bila bounty tutup tanpa
entri, biaya tidak dikembalikan.

## Risiko yang dicatat

- Penilaian kalimat subjektif dan ronde bersifat privat.
- Peserta baru dapat mengubah peluang sebelum batas waktu.
- Repository dan hasil entri publik; lisensi make.fun atas submission
  dan transkrip luas.
- Reward tidak dijamin; ini eksperimen validasi jalur, bukan penghasilan
  yang dapat diandalkan.
