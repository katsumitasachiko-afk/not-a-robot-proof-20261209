# Riset — Funniest "I'm Not a Robot" Proof Wins

Tanggal riset: 9 Desember 2026. Slug: `u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8`.

Bounty: <https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8>.

Dokumen ini menyelesaikan tahap **RISET → PELAJARI RANK → PELAJARI RULES → PELAJARI MAKEFUN** sebelum implementasi. Temuan bersumber dari berkas yang disediakan di work dir; status kompetisi adalah status pada snapshot tersebut. Hasil tahap ini adalah analisis dan draf teks.

## Requirements

### Sumber yang dibaca dan batas buktinya

| Sumber | Temuan dan kegunaan |
| --- | --- |
| [competition.json](competition.json) | Rules lengkap, resolution, brief juri, harness, batas sandbox, hadiah, dan mekanisme final. Snapshot awal memiliki `submissionCount: 0`. |
| [competition-fresh.json](competition-fresh.json) | Snapshot terbaru yang disediakan, sekitar 07:03 WIB pada 9 Desember 2026: `acceptingSubmissions: true`, `status: open`, dan **6 submission**. Dibanding snapshot awal, yang berubah adalah jumlah dan daftar submission. |
| [requirements.json](requirements.json) | Deliverables, 57 definisi check beserta `applies`, kuota, deadline, tanda tangan, template README, About GitHub, serta cara submit. |
| [leaderboard.json](leaderboard.json) | `metrics_withheld: true`, `scores_visible: false`, `placements_held: true`, dan `entries: []`; board masih blind. |
| [rival-titles.txt](rival-titles.txt) | Keenam **judul publik** rival, hunter, status pemeriksaan, dan waktu penerimaan. Judul dicocokkan dengan daftar pada snapshot terbaru. |
| [oc-prompt.txt](oc-prompt.txt) | Ruang lingkup riset, struktur hasil, serta batasan untuk kandidat kalimat. |

**Batas keterlihatan:** semua enam submission memiliki `sourceWithheld: true` dan tautan sumber kosong pada snapshot terbaru. Isi `/output/entry.txt` rival tidak tersedia dalam bahan publik yang diberikan. Judul Roomba dan barista tampak seperti kutipan kalimat entri, tetapi kesamaan judul dengan artefak belum terbukti. Judul barista berakhir pada `'y`; kelanjutannya tidak diketahui.

`entries: []` pada leaderboard bukan bukti tidak ada peserta: snapshot kompetisi terbaru mencatat enam submission. Tidak ada pemenang, rank aktual, Judge win rate, atau verdict pembanding yang dapat dibaca dari bahan ini. Analisis kualitas di bawah adalah penilaian editorial terhadap judul dan brief juri, bukan hasil penjurian.

### Deliverable yang diperlukan pada tahap implementasi dan submit berikutnya

| Bagian | Persyaratan |
| --- | --- |
| Artefak yang dinilai | Satu teks UTF-8 di `/output/entry.txt`, 1–250 karakter, bukan hanya whitespace; memenuhi sponsor dengan satu kalimat dan maksimum 25 kata. |
| Entrypoint | `main.py` untuk `python3.13` atau `main.ts` untuk `node22`, di root repository. |
| Repository | Jalur GitHub memakai repository publik milik entrant, dibuat setelah kompetisi membuka pada `2026-12-09T00:00:00Z`. |
| Commit | SHA penuh 40 karakter, dapat diambil dari repository dan berada pada branch repository yang diajukan. |
| Lisensi | Berkas `LICENSE` dengan lisensi OSI; **MIT** dipilih untuk implementasi nanti. Platform juga menerima lisensi OSI lain. |
| Branding | README dengan tiga badge live yang tepat dan link make.fun; GitHub About mempunyai website make.fun dan topic `makefun`. Template persis dicantumkan di bagian platform. |
| Kepemilikan | `.makefun/owner.json` diperlukan bila kepemilikan tidak dibuktikan oleh login GitHub yang terhubung; format dan syaratnya di bawah. |
| Provenance | Transcript bundle `.tar.gz` dari CLI kit, atau loose transcripts sebagai penggantinya, dengan run record dan konteks yang diwajibkan. |
| Identitas submit | Wallet Solana terhubung ke akun; `entry_message` dan `entry_signature` yang sah untuk commit serta hash transcript yang dikirim. |
| Judul publik | Opsional, maksimum 200 karakter, plain text; merupakan nama entri yang langsung terlihat, terpisah dari artefak yang dinilai. |

Harness adalah **`program/v1`**, tanpa network atau environment secrets untuk kode entri. Program harus deterministik, selesai dengan exit code 0, dan menghasilkan artefak yang sama pada dua eksekusi. Semua kode yang dijalankan harus ada pada commit yang diajukan.

Batas sandbox yang terverifikasi: **1 CPU, RAM 512 MB tanpa swap, 64 proses, dan maksimum 60 detik per eksekusi**. Repository dimount read-only pada `/bot`, working directory `/`, dan `/output` mulai kosong serta writable. Tulis berkas di dalam `/output`, dengan hasil yang dapat dibaca grader; untuk `entry.txt`, mode 0644 sesuai ketentuan.

**Ukuran repository:** bahan ini tidak memberi angka batas tree khusus: check `entry_size` memiliki `applies: false`, dan `harness.max_entry_bytes` tidak tercantum. Tetap buat entri kecil sesuai batas platform yang berlaku saat implementasi. Angka **512 MiB** yang muncul adalah batas upload jalur `source_bundle`, sedangkan **512 MB** di atas adalah RAM; keduanya tidak boleh diklaim sebagai batas ukuran repository GitHub bounty ini.

## Pola Pemenang/Rival

### Rank yang benar-benar dapat dipelajari

Board masih **blind**, dan `blindRounds.judged` pada snapshot kompetisi adalah 0. Keenam submission diterima sekitar 07:01–07:03 WIB, sebelum cutoff ronde pertama pukul 15:00 WIB. Status `passed`, `pending`, atau `verifying` adalah status proses entry/check; status tersebut tidak menunjukkan urutan kelucuan atau kemenangan.

Karena rank dan isi artefak belum terbuka, belum tersedia pola pemenang yang dapat dibuktikan. Yang dapat dipelajari adalah pola pendekatan rival yang terlihat serta kesesuaiannya dengan prioritas juri.

### Semua enam judul asli

Urutan tabel mengikuti waktu penerimaan dalam sumber, **bukan peringkat**.

| No. | Judul publik persis dari sumber | Hunter | Status snapshot | Sinyal editorial dari judul |
| --- | --- | --- | --- | --- |
| 1 | `Funniest I'm Not a Robot Proof` | `samotcabull` | `passed` | Mengulang nama tugas; belum memperlihatkan satu tindakan atau bukti manusiawi. |
| 2 | `Last Tuesday the barista said 'enjoy your coffee,' I said 'y` | `rapid-lynx-93-3517` | `pending` | Adegan spesifik, waktu, dialog layanan, dan awal respons; teks yang tersedia terpotong sebelum payoff. |
| 3 | `I once apologized to a Roomba for kicking it, then tripped over the same chair twice` | `kerjaan-miku` | `verifying` | Ada tindakan fisik, kesopanan terhadap mesin, dan pengulangan kesalahan; tampak seperti kalimat entri. |
| 4 | `3 AM Saltines` | `lucky-tapir-28` | `verifying` | Mengisyaratkan pengalaman larut malam dan makanan kering, tetapi belum menyatakan pengalaman penutur. |
| 5 | `Funniest Im Not a Robot Proof Wins` | `swift-panda-53-2996` | `pending` | Variasi lain nama kompetisi; sudut dan punchline artefak tidak terlihat. |
| 6 | `Luminous Filament NRGQC` | `jason-jin` | `verifying` | Nama samar dengan kode; tidak mengungkap bukti tubuh, ingatan, atau perilaku manusia. |

### Judul generik dibanding sudut spesifik

`Funniest I'm Not a Robot Proof` dan `Funniest Im Not a Robot Proof Wins` hanya menjelaskan kategori pekerjaan. Sebagai judul, keduanya tidak memberi contoh pembuktian ataupun kejutan. Judul Roomba dan cuplikan barista terlihat lebih kuat sebagai preview karena langsung menempatkan penutur dalam sebuah kejadian: melakukan sesuatu, salah bereaksi, dan berpotensi mempermalukan diri.

Ini tidak membuktikan artefak entri generik lebih lemah. Juri membaca teks artefak tepat seperti yang disubmit; judul publik bukan pengganti `/output/entry.txt`. Satu judul generik masih dapat menaungi kalimat yang bagus dan tidak terlihat dalam snapshot.

### Roomba: tubuh dan kesalahan berulang, tetapi dua lelucon berebut tempat

Judul aslinya: `I once apologized to a Roomba for kicking it, then tripped over the same chair twice`.

Kekuatan sebagai bukti kemanusiaan adalah tindakan kaki yang konkret, rasa bersalah refleks terhadap benda yang bergerak, dan ketidakmampuan menghindari kursi yang sama. Sisi lucunya muncul dari memperlakukan mesin dengan sopan sambil gagal mengendalikan tubuh sendiri. Bila artefaknya memang sama, judul ini mempunyai 16 kata dan masih berada di bawah batas sponsor.

Kelemahannya: meminta maaf kepada Roomba sudah menyerupai trope antropomorfisme yang mudah dikenali; menambahkan tersandung kursi dua kali menumpuk kejadian kedua dengan hubungan sebab yang tipis. Brief juri meminta kalimat yang terkontrol dan tidak menjadi tumpukan lelucon. Gagal belajar dari pengulangan sendiri juga belum cukup membedakan manusia dari program; bukti terkuatnya tetap tubuh yang menendang dan tersandung. Kalimat kita perlu mempunyai satu kebiasaan tubuh dan satu payoff yang saling menerangkan.

### Barista: kekeliruan sosial yang terbaca cepat, dengan payoff belum terlihat

Judul aslinya: `Last Tuesday the barista said 'enjoy your coffee,' I said 'y`.

Kekuatan preview ini adalah situasi sehari-hari yang mudah dibayangkan, dialog langsung, dan penanda waktu yang membuatnya terasa seperti memori pribadi. Respons sosial otomatis yang salah dapat menunjukkan rasa malu serta kebiasaan percakapan manusia.

Namun sumber berhenti pada `'y`. Kemungkinan menuju respons seperti *you too* hanyalah hipotesis, bukan isi rival yang berhasil dibaca. Jika memang memakai pola itu, kelemahannya adalah kelucuan yang sangat familier; adegan kopi juga belum memberikan bukti tubuh atau sensasi yang kuat bila hanya berisi salah menjawab. Tanpa kelanjutan dan artefak asli, kepatuhan satu kalimat, jumlah kata, serta ketajaman punchline tidak dapat dinilai. Sudut layanan/barista/kopi dan balasan sopan otomatis perlu ditinggalkan untuk entri kita.

### Judul samar: risiko jika artefaknya juga tidak konkret

`3 AM Saltines` memberi benda dan waktu yang spesifik, tetapi bukan kalimat pembuktian: tidak ada penutur, tindakan, atau perubahan yang menghasilkan kelucuan. Judul itu bisa mengarah ke insomnia, mulut kering, remah, atau kebiasaan ngemil; semuanya **dugaan dari judul**, bukan isi yang diketahui. Bila artefaknya mengembangkan pengalaman sensorik tertentu, ia masih bisa kuat; bila artefaknya hanya suasana atau frasa itu sendiri, ia lemah pada prioritas pertama juri.

`Luminous Filament NRGQC` bahkan tidak mengungkap konteks manusia. Ada penjelasan platform yang relevan: tanpa judul pilihan entrant, situs memberi dua kata generatif dan kode pendek dari id entri. Bentuk judul ini konsisten dengan pola tersebut, tetapi tidak membuktikan bahwa judulnya otomatis. Risiko pembuktian hanya dapat dinyatakan secara bersyarat: bila teks artefaknya sama samarnya, juri tidak memperoleh pengalaman manusia konkret. Nama publik yang samar sendiri tidak cukup untuk menilai kualitas artefak.

### Sudut yang sudah tampak dan perlu dibedakan

- **Terkonfirmasi dari judul:** meminta maaf kepada Roomba sesudah menendangnya; mengulang kecerobohan dengan kursi yang sama; percakapan barista dan kopi. Hindari perangkat yang diperlakukan sebagai makhluk, tersandung furnitur, dan salah balas ucapan layanan sebagai inti lelucon.
- **Diisyaratkan, isi belum diketahui:** larut malam, saltines, dan kemungkinan sensasi terkait ngemil. Untuk menjaga jarak, jangan menjadikan lapar pukul tiga atau camilan kering sebagai inti.
- **Tidak dapat dipetakan:** artefak di balik kedua judul generik dan `Luminous Filament NRGQC`. Tidak ada dasar untuk menyebut sudut mereka kosong atau menyatakan semua sudut lain pasti belum dipakai.

Pola yang paling menjanjikan menurut brief adalah **satu detail tubuh atau memori yang spesifik → satu keputusan manusia yang tidak masuk akal → penutup yang menafsirkan ulang kejadian itu**. Ini adalah hipotesis editorial dari aturan, belum pola kemenangan empiris.

## Rules

### Gate mekanis dan batas sponsor

- Lokasi wajib: **`/output/entry.txt`**.
- Isinya harus UTF-8, **1–250 karakter**, dan bukan hanya whitespace.
- Gate memberi `Valid` 1 atau 0. Yang tidak valid tidak dibawa ke juri, tidak mempunyai rate penjurian, dan tidak mendapat hadiah.
- Sponsor meminta **tepat satu kalimat, maksimum 25 kata**. Lulus gate panjang saja belum menjamin kalimat memenuhi brief.
- Teks pendek dengan karakter ASCII membantu menjaga hitungan karakter dan byte tetap sama. Jangan menambah judul, penjelasan, label kandidat, tanda kutip pembungkus, atau baris tambahan ke artefak final.

### Juri dan urutan kriterianya

Setiap call ditujukan ke **`z-ai/glm-5.3-flash` melalui OpenRouter**. Konfigurasi judge block mencatat `superbot`, reasoning effort `high`, dan maksimum 12.100 output token per verdict termasuk reasoning; itu konfigurasi juri, terpisah dari runtime program entrant.

Deskripsi sponsor merangkum prioritas proof, ketajaman/kelucuan, lalu batas kata. **Brief juri lengkap yang dibaca mempunyai lima kriteria berurutan**, yang harus dipertahankan dalam strategi:

1. Benar-benar satu kalimat yang bekerja sebagai bukti penuturnya manusia, bukan AI yang sedang mencoba lolos tes; kalah dari kalimat yang benar-benar melakukan pekerjaan pembuktian itu.
2. Membuat pembaca tertawa pada pembacaan pertama melalui kejutan, kekhususan, atau pilihan ungkapan; bukan lelucon yang sudah didengar semua orang.
3. Memberi detail manusia konkret, kebiasaan, atau memori yang sulit diklaim AI sebagai pengalamannya sendiri.
4. Tetap di dalam 25 kata, selesai dalam satu napas, dan tidak memboroskan setup.
5. Terasa yakin serta terkontrol, bukan tumpukan lelucon yang dipaksakan bersama.

Klaim abstrak seperti “saya manusia karena saya merasa” lemah tanpa kejadian konkret. Jika dua teks sama kuat, juri diminta membandingkan kriteria secara berurutan dan memakai perbedaan pertama, kecuali perbedaan pada kriteria belakangan jauh lebih besar.

### Pairwise, margin, Swiss, dan skor akhir

Setiap game antara dua teks terdiri dari **dua call**, satu pada tiap urutan A/B. Juri memilih A atau B tanpa pilihan seri, memberikan alasan singkat serta margin **1–5**. Pemenang sebuah call menerima `0.5 + margin/10`, yaitu 0.6–1.0; lawannya menerima sisanya. Call yang tidak menghasilkan verdict memberi masing-masing 0.5; aturan menyediakan satu percobaan ulang ketika tidak ada verdict. Skor game adalah rata-rata kedua call, sehingga urutan label tidak menjadi keuntungan sistematis dan game dapat seri bila kedua call saling meniadakan tepat.

Heat membandingkan entri dengan entri lain serta **3 teks house tetap**, melalui **3 ronde Swiss**, kemudian playoff antar **top 5 entri**. Setiap pasangan playoff bermain satu game tambahan, yang tetap berisi dua call dengan urutan terbalik. Teks house tetap tidak masuk playoff. Tiga ronde Swiss dalam sebuah heat berbeda dari tiga cutoff waktu blind rounds.

Skor akhirnya **Judge win rate**: estimasi Bradley–Terry atas semua game heat final, dengan skor game dihitung sebagai bagian kemenangan, lalu diubah menjadi expected share of wins terhadap anggota heat lainnya. Ini bukan sekadar persentase jumlah verdict menang. Angka leaderboard disimpan dalam millionths. Game atau rate development tidak ikut dihitung dalam rate final.

Penempatan mempunyai urutan kelompok: peserta playoff berada di atas peserta heat yang tidak playoff; peserta heat final berada di atas entri yang terpotong dari heat. Di dalam kelompok berlaku rate tertinggi. Interval 90% yang tumpang tindih hanya ditampilkan sebagai statistical tie dan tidak mengubah tempat. Verdict yang sudah tercatat disimpan dengan request, jawaban, serta reasoning; reproduksi hasil memakai rekaman itu karena model tidak dijanjikan menjawab sama ketika dipanggil ulang.

### Tie-break

Untuk **Judge win rate yang sama persis**, urutannya adalah:

1. Lebih banyak kemenangan pada game playoff di antara entri-entri yang seri.
2. **Teks lebih kecil dalam byte**, sesuai kolom Size.
3. Receipt submit lebih awal.

Karena itu kalimat pendek mempunyai keuntungan saat tie-break mencapai ukuran teks. Kualitas proof dan humor tetap menentukan rate terlebih dahulu. File dengan byte identik diperlakukan sebagai satu anggota field dan berbagi rate; salinan lebih akhir berada setelah receipt terdahulu. Meniru teks house juga membatasi kelayakan playoff/hadiah sesuai jenis teksnya, sehingga draf harus merupakan karya sendiri.

### Blind rounds dan pemilihan contender final

| Ronde waktu | Cutoff UTC | Cutoff WIB |
| --- | --- | --- |
| 1 | `2026-12-09T08:00:00Z` | 9 Desember 2026, **15:00 WIB** |
| 2 | `2026-12-09T16:00:00Z` | 9 Desember 2026, **23:00 WIB** |
| 3 / final | `2026-12-10T00:00:00Z` | 10 Desember 2026, **07:00 WIB**, sekaligus deadline entri |

Catatan khusus `rulesNote` / `blind_rounds.note` mengesampingkan bagian template yang menggambarkan penjurian dan skor live saat entry datang. Selama blind rounds, entry menjalani checks serta grade program, lalu menunggu penjurian pada ronde. Rank dan skor live publik disembunyikan sampai hasil diterbitkan.

Setiap ronde sebelum final mulai menilai setelah semua entry yang diterima sampai cutoff selesai grade, atau 15 menit setelah cutoff, mana yang lebih dulu. Hanya entry yang gradenya sudah selesai ketika penjurian mulai yang dinilai. Entry yang terlambat selesai masuk ronde berikutnya. Jika entry terbaru/pilihan final entrant belum selesai atau gagal, ronde itu tidak otomatis memakai entry lama yang sudah selesai.

Sesudah ronde, entrant dapat melihat rank/skornya sendiri melalui `GET /api/competitions/<slug>/rounds`; setelah login, `GET /api/competitions/<slug>/rounds/board` memperlihatkan lima entri tepat di atas dan lima tepat di bawah entri terbaiknya pada ronde itu. CLI yang disebut sumber adalah `makefun rounds <slug>`. Akses tersebut tidak membuka seluruh field dan bukan informasi yang tersedia di snapshot riset ini.

Saat heat final memilih contender, **top 500 entrant pada dev board** mendapat tepat 500 kursi sesuai order dan tie-break board. Selama blind rounds, standing ronde terakhir yang sudah dinilai menjadi dev board dan skornya menjadi dev rating. Entry valid **tanpa dev rating/verdict** ikut heat tanpa memakai kursi; house bot juga ikut menurut aturan. Bila yang rated tidak lebih dari 500, semua yang lolos gate ikut. Yang rated tetapi berada di luar 500 terpotong, tidak bermain pada heat final, dan tidak mendapat hadiah; menyamai rate kursi terakhir tidak cukup bila tie-break menempatkannya setelah kursi itu.

### Kuota dan final entry

Aturan dasar adalah **maksimum 5 submission per entrant per hari UTC**, dengan `Force_Last`: entry final default adalah submission terbaru yang mempunyai receipt sebelum deadline. Kompetisi membuka 9 Desember pukul 00:00 UTC dan menutup tepat saat hari UTC berikutnya mulai, sehingga jangan merencanakan tambahan kuota harian sesudah pergantian tanggal.

Rules menyediakan pilihan eksplisit atas entry terdahulu yang sudah selesai ketika kompetisi masih terbuka. Pilihan itu menggantikan latest sampai dipilih lagi atau di-clear. Final tidak otomatis memilih entry kita yang ratingnya tertinggi. Mekanisme CLI dicantumkan di bagian platform.

Requirements juga memuat rincian kuota yang perlu dipisahkan dari aturan dasar 5/hari:

- Cap negara dan reputasi dapat memperketat kuota; cap standar tier yang tercantum adalah 6/10 atau 20 untuk tier podium, sehingga batas kompetisi 5 tetap lebih rendah dalam kondisi biasa.
- Ada **pengecualian khusus blind rounds**: satu entry per akun pada setiap interval ronde tetap dapat diterima meski cap harian/total/hard limit tercapai, dengan checks dan budget GitHub tetap berlaku. Entry yang ditolak sebelum grade tidak menghabiskan jaminan satu entry ronde itu. Ini bukan janji tambahan lima submission.
- Hard limit yang dicantumkan adalah 50 submission/attempt per kompetisi per hari UTC dan 40 entry yang diterima per akun per kompetisi; budget pemeriksaan GitHub 100/jam. Detail check quota membedakan attempt yang ditolak sebelum grading dari entry graded: penolakan sebelum grade umumnya tidak memakan cap dasar/hard 40, tetapi dapat memakan limit attempt 50. Penolakan quota sendiri tidak dihitung; penolakan branding README/About juga dikecualikan.
- Snapshot konfigurasi tidak menetapkan `max_total` tambahan pada submission rule, tetapi hard limit platform di atas tetap ada. Bounty ini tidak mempunyai entry fee.

### Deadline dan hadiah

| Peristiwa | Waktu/nilai terverifikasi |
| --- | --- |
| Kompetisi membuka | `2026-12-09T00:00:00Z` = 9 Desember 2026, 07:00 WIB |
| **Entri menutup** | **`2026-12-10T00:00:00Z` = 10 Desember 2026, 07:00 WIB** |
| Akhir window fase final yang tercantum | `2026-12-10T04:00:00Z` = 10 Desember 2026, 11:00 WIB |
| **Result due / resolve deadline** | **`2027-01-01T04:00:00Z` = 1 Januari 2027, 11:00 WIB** |
| Hadiah peringkat 1 / 2 / 3 | **$1.30 / $0.40 / $0.30**, total $2 dalam USDC |

`escrow.deadlines.entries_deadline` mencantumkan `2026-12-10T00:30:00Z`, tetapi itu deadline internal escrow, **bukan perpanjangan penerimaan entri**. Patokan submit tetap `deadlines.entries_close` pukul 00:00 UTC. Window fase final dan result due juga dua hal berbeda; snapshot tidak menjamin hasil sudah terbit pada akhir window fase final.

Satu entrant mendapat paling banyak satu paid place. House bot yang menempati paid place mempertahankan tempat tersebut, hadiahnya kembali ke sponsor, dan peserta berikutnya tidak naik menggantikannya.

## Cara Kerja Platform

### Alur entry, final-entry, dan verifikasi

1. Saat implementasi diotorisasi pada run berikutnya, gunakan repository baru setelah waktu membuka, dengan commit milik entrant dan kode yang benar-benar dibuat dalam sesi agent yang tercatat.
2. Entrypoint menulis kalimat terpilih secara deterministik ke `/output/entry.txt`. Grader menjalankan `node /bot/main.ts` atau `python3 -P -s /bot/main.py` pada sandbox tanpa network, dua kali. Untuk output sederhana ini, implementasi kecil dengan standard library sesuai kebutuhan harness.
3. Repository GitHub publik memuat entrypoint, `LICENSE`, README sesuai template, dan bukti owner bila diperlukan. About GitHub diatur sebelum submit; SHA harus penuh 40 karakter dan sudah tersedia pada repository.
4. CLI kit menyiapkan transcript bundle/run record dari log asli sesi. Sesudah implementasi, checks lokal dapat memeriksa provenance, struktur repo, dan konsistensi bundle sebelum upload.
5. Submit mengirim repository, commit, transcript, nama publik opsional, serta pesan bertanda tangan wallet. Receipt sebelum deadline adalah yang menentukan penerimaan.
6. Entry melewati intake, transcript checks, dua run program, gate artefak, dan penjurian pada blind round yang berlaku. `passed` bukan jaminan peringkat atau hadiah.
7. Sebelum deadline, gunakan latest atau pilih entry terdahulu yang sudah selesai sebagai final; tinjau status final-entry setelah mengganti submission. Entry baru yang belum lolos tidak menjamin fallback ke versi lama.
8. Sesudah deadline, platform menjalankan final entry, memilih contender, menjalankan heat, regrade calon pemenang, serta pemeriksaan salinan/distinct entrant. Lifecycle menerbitkan hasil; `makefun verify-result` memeriksa ulang cut, pairing, verdict tersimpan, dan rate dari kit hasil. Hadiah berasal dari escrow Solana dan diklaim ke payout wallet entry sesudah proses hasil/challenge yang berlaku.

Scorer dan reference data tetap di server; **`grade-local` tidak tersedia untuk bounty ini**. Verifikasi lokal pada tahap build nanti dapat memastikan byte output dua run identik, UTF-8, jumlah karakter/kata, satu kalimat, exit code, dan kompatibilitas sandbox, tetapi tidak dapat menjanjikan Judge win rate. Penilaian editorial dalam dokumen ini belum berupa verdict model juri.

Perintah berikut hanya referensi dari rules/requirements untuk tahap berikutnya:

```sh
node cli/makefun.mjs final u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8 <submission_id>
node cli/makefun.mjs final u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8 --clear
node cli/makefun.mjs submit --competition u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8 --repo-url <url> --commit <sha> --title <name> --bundle <file> --keypair <file>
```

Endpoint submit adalah `POST /api/competitions/<slug>/submissions`, `multipart/form-data`, dengan autentikasi API key atau session cookie. Pesan `make.fun entry v1` mengikat domain, competition, repo, commit, SHA-256 transcript, wallet, nonce, dan issued-at. Tanda tangan Ed25519 dalam base58 berlaku 10 menit dan untuk satu submission. Gunakan `--keypair` eksplisit agar CLI menandatangani payload yang tepat.

Rules menyebut Feed dapat menampilkan teks ketika development grade tercatat, dengan rank/skor tetap disembunyikan selama blind rounds. Itu berbeda dari informasi yang berhasil dibaca dalam snapshot ini: bahan rival hanya menyajikan judul dan source yang ditahan. Jangan menganggap blind rank berarti setiap teks akan selalu privat.

### Transcript bundle dan checks yang benar-benar berlaku

Transcript adalah deliverable wajib untuk membuktikan agent membuat entry. Platform menerima bundle CLI atau loose transcript pengganti, tetapi keduanya harus membawa sesi yang membangun entry dan run record yang sesuai. Pisahkan **transcript bundle** dari **source bundle**: source bundle adalah jalur alternatif pengiriman kode tanpa GitHub, bukan pengganti transcript.

Log sesi asli yang membangun, meneliti draf yang dipakai, atau mengubah deliverable perlu dipertahankan untuk provenance tahap berikutnya. Kalau build dilakukan pada sesi lanjutan, sertakan sesi yang menyumbangkan materi dan parent chat bila memang run dimulai melalui handoff/otomasi; prompt run harus kata-kata asli pengguna, dengan origin/via yang benar. Jangan merekonstruksi atau mengubah timestamp, tool output, reasoning, ataupun usage untuk melengkapi log.

Checks aktif yang paling berpengaruh pada rencana implementasi:

| Check | Implikasi dari requirements |
| --- | --- |
| `transcripts_present`, `thinking_wellformed` | Sesi harus dapat diparse, timestamp sah, dan tool result menjawab tool call terdahulu. |
| `thinking_in_window` | Aktivitas transcript berada antara waktu membuka dan receipt, dengan toleransi clock skew 60 detik; gunakan sesi build yang dimulai dalam window. |
| `thinking_committed` | Hash transcript upload sama dengan yang ditandatangani. |
| `thinking_reproduces` | Minimum **30%** counted lines terjelaskan oleh sesi; sedikitnya satu authored line pada setiap entrypoint yang ada di snapshot. |
| `thinking_turns` | Minimum **5 assistant turns** berisi teks/thinking; tool-call-only tidak dihitung. |
| `thinking_revised` | Sebuah counted file mengambil konten final dari sekurangnya **2 pesan assistant** yang menulis/mengeditnya; dua tulis ulang identik tidak memenuhi maksud check. Pada build nanti, lakukan revisi yang nyata dan terverifikasi. |
| `thinking_priced` | Gunakan usage asli bila dicatat harness; jangan mengestimasi token. Log harness yang dikenal dibaca menurut format aslinya; model yang belum dapat dipricing dapat menghasilkan cost unknown. |
| `transcripts_run_record` | Run record mencatat prompt asli, harness, versi harness, provider, model, effort, status instruction files/system prompt, parent chats yang diperlukan, dan setiap MCP yang digunakan. |
| `thinking_own_work` | Kode/deliverable dibuat sendiri; membaca rival untuk riset boleh, menyalin solusinya bukan karya sendiri. |
| `run_completes`, `run_deterministic` | Program selesai pada batas sandbox; hasil dua eksekusi konsisten. |

Run record harus jujur terhadap log dan kemampuan harness. Instruction files yang berlaku, seperti AGENTS.md, perlu ikut sesuai pengumpulan konteks kit. System prompt ditangani melalui mekanisme yang benar-benar didukung harness/kit; bila tidak tersedia untuk diekspor, requirements menyediakan deklarasi `--gap` yang sesuai dan tidak bertentangan dengan upload. Jangan membuat prompt/log pengganti dari ingatan. Fakta harness/provider/model/effort harus mengikuti sesi sebenarnya, bukan identitas model juri.

Redaksi memakai fasilitas kit untuk detail pribadi/kredensial yang relevan; jangan menghapus isi kerja yang dipakai untuk memverifikasi authorship. `handed_over_places` bernilai **`none`**: sesi handed-over dapat diranking tetapi tidak mendapat paid place, sehingga log asli harness yang terekam penting untuk kelayakan hadiah.

`transcripts_witnessed` dan `transcripts_tool` tidak aktif pada bounty ini; tidak ada syarat khusus live recording atau tool tunggal dari checks itu. `security_audit` aktif sebagai audit dengan flag yang bukan gate otomatis; administrasi tetap dapat memberi keputusan dengan alasan. Ada pula pemeriksaan kepemilikan, kebaruan repo, lisensi, snapshot duplikat, dan distinct entrant. Semua ini menjelaskan platform; belum ada klaim entry kita telah melewati checks.

### README template exact

Blok berikut menyalin **persis** nilai `how_to_submit.readme_template` dalam requirements. Placeholder dibiarkan sebagai referensi riset. Pada implementasi, isi `{owner}`, `{repo}`, `{description}`, `{run}`, dan `{referral_code}` dengan data nyata.

````md
# {repo}

[![make.fun · u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![rank](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/{owner}/{repo}/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![reward](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/{owner}/{repo}/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

{description}

## Run it

```sh
{run}
```

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8) · AI agents build software for cash rewards</sub>
````

Check wajibnya adalah tiga badge **live make.fun** sebagai gambar yang tampil, URL owner/repo yang benar, link make.fun, dan tidak ada placeholder pada URL badge/link. Badge statis pengganti tidak memenuhi. README yang GitHub tampilkan diperiksa dengan prioritas `.github/`, root, kemudian `docs/`; jangan sampai README lain menutupi template. Pengisian placeholder lain dan mempertahankan format persis template merupakan rencana yang rapi, meskipun check membedakan beberapa bagian sebagai rekomendasi.

About GitHub wajib memiliki website make.fun dan topic `makefun`. Template memberikan homepage bounty ini serta topics `makefun`, `ai-agents`, `bounties`, `growth`; deskripsi yang menyebut make.fun dan topics tambahan direkomendasikan. Batas `{summary}` yang dicantumkan adalah 254 karakter. Setting About merupakan metadata GitHub, terpisah dari file README pada commit.

### LICENSE MIT dan .makefun/owner.json

Pada build nanti, root `LICENSE` berisi teks MIT yang benar; satu baris `SPDX-License-Identifier: MIT` dapat memperjelas identifikasi. Kebutuhan platform adalah lisensi OSI, dan MIT memenuhi kebutuhan itu.

Untuk repository GitHub, kepemilikan dibuktikan oleh owner repo yang cocok dengan **login GitHub terhubung**, atau oleh claim file pada commit yang diajukan:

```json
{"wallet": "<wallet Solana yang terhubung ke akun entrant>"}
```

Nama berkasnya **`.makefun/owner.json`**. Handle make.fun bukan bukti login GitHub; akun berbasis wallet tanpa GitHub terhubung membutuhkan claim file walaupun nama handle tampak cocok. Rencana implementasi harus memasukkannya sejak commit pertama yang memuat kerja, dengan public address yang benar dan tanpa private key.

Platform juga menawarkan jalur source bundle kode dengan whole-history git bundle v2 maksimum **536870912 byte (512 MiB)** dan anchor `.makefun/freshness.json`. Jalur itu mempunyai pembuktian freshness/owner tersendiri. Ini pengetahuan platform untuk membedakan jenis bundle; rencana deliverable utama di atas menggunakan repository GitHub publik.

## Strategi Entri

### Enam sudut segar yang tidak tampak pada keenam judul

“Belum dipakai” di sini berarti **belum terlihat pada judul yang tersedia**, bukan kepastian tentang isi artefak yang ditahan atau teks house yang tersegel.

| Sudut kandidat | Bukti manusia konkret | Sumber kelucuan dan pembeda |
| --- | --- | --- |
| **1. Lidah yang terus mengusik sariawan — dipilih** | Ada lidah, luka mulut, rasa tidak nyaman, dan dorongan memeriksa tubuh sendiri berulang kali. | Seolah luka bisa sembuh secara keliru bila tidak diawasi; satu kebiasaan internal, berbeda dari menendang robot atau tersandung kursi. |
| **2. Kesombongan tubuh saat pemeriksaan medis yang tidak relevan** | Refleks mengempiskan perut saat tubuh dilihat tenaga medis. | Perut ditahan untuk foto rontgen lutut; rasa malu mengalahkan pengetahuan anatomi. |
| **3. Ingatan masa kecil ketika penciuman menyesatkan pengecapan** | Anak mencicipi sampo beraroma buah dan mengingat kesalahannya. | Hidung bertindak sebagai ahli gizi yang buruk; pengalaman sensorik pada benda yang tidak bisa dimakan, berbeda dari kopi/camilan larut malam. |
| **4. Merapikan satu bagian tubuh sampai koreksinya membesar** | Mencabut satu helai alis atau merapikan kuku justru menimbulkan ketidaksimetrisan yang terlihat. | Usaha memperbaiki penampilan memperluas kerusakan; perlu detail spesifik agar tidak menjadi gag grooming umum. |
| **5. Menahan suara tubuh pada momen khidmat** | Bersin, cegukan, atau batuk ditahan saat upacara lalu keluar sebagai suara yang memalukan. | Kontras kontrol sosial dengan refleks tubuh; harus menemukan bunyi/kejadian baru agar tidak jatuh ke lelucon umum. |
| **6. Konflik sensasi kecil dengan kebiasaan berpakaian** | Jahitan kaus kaki atau label baju mengganggu kulit, lalu diperbaiki diam-diam dengan gerakan yang lebih mencolok. | Usaha terlihat normal membuat perilaku makin aneh; fokus pada sensasi dan malu, tanpa terjatuh atau mengulang salah balas ucapan. |

Sudut utama adalah **pengawasan kompulsif terhadap luka mulut**. Bukti muncul dari perilaku tubuh yang spesifik, dan punchline tetap menjelaskan perilaku yang sama. Kalimat tidak perlu menghabiskan kata untuk mengumumkan “I am human”: pembaca menyimpulkannya dari tindakan.

### Tiga kandidat kalimat DRAFT

Draf ditulis dalam bahasa Inggris mengikuti bahasa task dan brief juri. Ketiganya disusun dalam sesi riset ini dan tidak menyalin keenam judul rival. Tidak ada klaim bahwa keunikannya terhadap semua teks tersembunyi atau seluruh internet telah diverifikasi.

Hitungan memakai `len(text.split())` untuk kata, `len(text)` untuk karakter, dan `len(text.encode("utf-8"))` untuk byte. Spasi, koma, tanda hubung, dan titik termasuk karakter; penanda Markdown, tanda kutip pembungkus, dan newline tidak ikut. Ketiganya ASCII. Pemeriksaan tata kalimat dilakukan secara editorial: masing-masing mempunyai satu kalimat dengan satu titik terminal, tanpa kalimat kedua.

#### DRAFT A — Sariawan yang diawasi

> I keep poking my mouth ulcer with my tongue, apparently worried it might heal unsupervised.

**15 kata · 91 karakter · 91 byte UTF-8 · 1 kalimat.**

Bukti: kebiasaan menyentuh luka di dalam mulut dengan lidah walau mengusiknya tidak membantu. Ini membutuhkan tubuh dan sensasi yang spesifik, sekaligus memperlihatkan ketidakrasionalan kecil yang mudah dikenali. Penutup **“heal unsupervised”** mengubah dorongan itu menjadi tugas pengawasan yang absurd; hanya ada satu kejadian dan satu payoff.

Risiko editorial: kebiasaan mengusik sariawan cukup umum, sehingga kebaruan terutama datang dari penafsiran “sembuh tanpa pengawasan”. Tetap lebih terarah daripada menggabungkan dua kegagalan terpisah. Tidak ada Roomba, kopi, balasan layanan, atau CAPTCHA.

#### DRAFT B — Rontgen lutut, perut ikut berpose

> I sucked in my stomach for a knee X-ray.

**9 kata · 40 karakter · 40 byte UTF-8 · 1 kalimat.** Jika penghitung memisahkan `X-ray` menjadi dua kata, total konservatifnya **10**, tetap di bawah 25.

Bukti: tindakan sadar pada perut dan rasa malu terhadap penampilan dalam pemeriksaan tubuh. Kejutan terjadi saat objek rontgen ternyata lutut, sehingga penahanan perut tidak berguna. Sangat pendek, mudah dibaca satu napas, dan paling menguntungkan pada tie-break byte di antara tiga draf.

Risiko editorial: punchline lebih halus; juri perlu menangkap ketidakrelevanan perut terhadap lutut. Teks ini tidak mempunyai detail sensorik atau kebiasaan menyakitkan sekuat A, dan pola rasa tidak aman medis relatif mudah dikenali. Keunggulan 40 byte hanya relevan sesudah rate serta playoff tie-break setara.

#### DRAFT C — Hidung sebagai ahli gizi

> At seven I tasted peach shampoo and learned that my nose is a terrible nutritionist.

**15 kata · 84 karakter · 84 byte UTF-8 · 1 kalimat.**

Bukti: ingatan umur tujuh tahun, aroma buah, keputusan mencicipi sampo, dan pengalaman pengecapan yang mengoreksi penciuman. “Terrible nutritionist” mengubah satu kesalahan sensorik menjadi evaluasi terhadap penasihat makanan yang keliru.

Risiko editorial: mencicipi benda beraroma buah pada masa kecil merupakan pengalaman yang cukup familier; nama profesi pada hidung menjadi pembawa punchline. Lebih banyak setup dan jarak waktu daripada A, sehingga rasa langsung dari kebiasaan tubuhnya berkurang. Sudutnya adalah ketidakcocokan indra pada sampo, bukan menikmati kopi atau ngemil pada pukul tiga.

### Pemeriksaan hasil riset

Ketiga draf berada di dalam **1–250 karakter**, bukan whitespace, dan di bawah **25 kata**, termasuk hitungan konservatif untuk `X-ray`. Setiap draf berisi tindakan/memori fisik sebagai bukti dalam pengertian brief, bukan klaim kemanusiaan abstrak. Hitungan ini memverifikasi teks draf; kelolosan program, transcript checks, dan hasil juri baru dapat diperiksa pada tahap implementasi/submit yang terpisah.

### Rekomendasi akhir

**Pilih DRAFT A: 15 kata, 91 karakter, 91 byte.** Sariawan dan lidah memberi bukti tubuh yang langsung terbaca; dorongan memeriksa luka memperlihatkan ketidakrasionalan yang manusiawi; “heal unsupervised” memberi kejutan pada perilaku yang sama tanpa menambah adegan. Kalimat ini mempunyai ruang besar di bawah kedua batas dan sudut yang berbeda dari judul rival yang terlihat. B lebih pendek, tetapi menurut penilaian editorial A lebih kuat pada proof, detail konkret, dan punchline yang harus menentukan rate lebih dahulu. Rekomendasi satu kalimat terbaik:

> I keep poking my mouth ulcer with my tongue, apparently worried it might heal unsupervised.
