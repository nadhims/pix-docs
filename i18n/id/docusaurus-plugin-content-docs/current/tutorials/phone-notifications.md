---
sidebar_position: 67
title: Atur Notifikasi yang Pas di HP
description: "Notifikasi Pixture Manager: notifikasi apa saja yang ada dan siapa yang dapat, cara owner atur notifikasi dan wilayah per role, switch, booth, Pause dan tombol tes milik tiap orang, tombol di notifikasi, ringkasan pagi, ringkasan penjualan, tips dan milestone, event live di layar kunci, dan apa yang dicek kalau notifikasi gak masuk."
tags: [tutorials, notifications, alerts, push, phone, iphone, android, roles, regions, summaries]
---

# Atur Notifikasi yang Pas di HP

Di tutorial ini kamu atur notifikasi apa yang didapat tiap role di tim kamu, atur notifikasi kamu sendiri di HP, pilih booth yang kamu pegang, terus kirim tes ke diri sendiri. Di akhir, operator kamu dapat kabar soal booth offline dan kertas, orang keuangan dapat kabar soal uang, dan gak ada yang dapat notifikasi soal booth atau penjualan yang gak boleh dilihat role-nya. Siapkan waktu sekitar 15 menit.

Layar dan tombol di tutorial ini ditulis dalam bahasa Inggris, sama seperti di screenshot. Kalau HP Android kamu pakai bahasa Indonesia, Pixture Manager nampilin labelnya dalam bahasa Indonesia: **Pause** jadi **Jeda**, **Booths** jadi **Booth**, **Every sale** jadi **Setiap penjualan**, **Daily summary** jadi **Ringkasan harian**, **Mute 1 hour** jadi **Bisukan 1 jam**, **New roll loaded** jadi **Roll baru terpasang**, **Copy code** jadi **Salin kode**, **Mark as read** jadi **Tandai sudah dibaca**, dan **Send a test notification** jadi **Kirim notifikasi uji coba**.

## Kapan Dipakai {#when-to-use-it}

- **Studio dengan banyak booth.** Operator kamu di wilayah East dapat "5 booth di East offline" waktu listrik mall padam, bukan lima notifikasi terpisah, dan gak pernah dapat kabar soal booth di West.
- **Booth self-service di mall.** Notifikasi "Kertas masih habis" sejam kemudian ngasih tahu kamu belum ada yang ganti roll. Begitu ada yang pasang, tekan **New roll loaded** langsung dari notifikasinya.
- **Sewa photobooth untuk event.** Jeda notifikasi semalaman habis event, terus dapat ringkasan pagi di jam buka berisi penjualan kemarin dan booth mana yang perlu kertas.
- **Bisnis dengan partner atau investor.** Mereka dapat ringkasan penjualan harian atau mingguan untuk booth mereka sendiri, bukan notifikasi tiap ada penjualan.

## Sebelum Mulai {#before-you-start}

- Pixture Manager di HP kamu, sudah login pakai akun Pixture: [Pixture: Photobooth Manager](https://apps.apple.com/app/pixture-photobooth-manager/id6819138305) di iPhone, atau [Pixture Manager di Google Play](https://play.google.com/store/apps/details?id=io.pixture.dashboard) di Android. Update ke versi terbaru: versi lama cuma dapat notifikasi dalam bahasa Inggris dan switch-nya lebih sedikit.
- Paket apa saja: notifikasi jalan di Pix Starter dan Pix Pro.
- Untuk atur notifikasi per role (Langkah 1), kamu owner akun, atau role kamu punya **Manage members**.
- Untuk ringkasan pagi dan aturan jam buka, booth kamu perlu jam buka. Lihat [Pantau Kondisi Booth dan Dapat Notifikasi](./booth-health-alerts.md).

Notifikasi cuma datang sebagai notifikasi HP dan di inbox aplikasi. Gak ada email atau pesan WhatsApp untuk notifikasi.

## Persiapan {#prepare}

Baca dulu siapa dapat apa. Notifikasi cuma sampai ke orang yang role-nya punya permission di kolom kedua dan mencakup booth yang dibahas notifikasinya. Setelah itu, tiap orang bisa matiin yang gak mereka perlu.

| Grup | Notifikasi | Siapa yang bisa dapat | Nyala dari awal |
|---|---|---|---|
| **Booth health** | Offline, online lagi, belum buka, masih offline. Masalah: kamera, printer, layar, jam, penyimpanan, memori, suhu. Kertas menipis, kertas habis, kertas masih habis. Ringkasan pagi | **View health** atau **Operate booths**, untuk booth yang dicakup role-nya | Ya |
| **Sales** | Setiap penjualan, ringkasan harian, ringkasan mingguan, pembayaran gagal terus | **View transactions** | Setiap penjualan: owner dan role dengan **Manage finance**. Ringkasan harian: semua yang lain. Ringkasan mingguan: semua |
| **Finance** | Laporan terkirim, laporan gagal terkirim, hasil bulanan | **View finance**. Notifikasi laporan cuma untuk role yang lihat semua booth | Ya |
| **Marketing** | Promo mulai hari ini, berakhir 3 hari lagi, sudah berakhir. Template terlaris minggu ini | **Campaigns tab** untuk promo, **View Pix Design** untuk template | Ya |
| **Booths and team** | Kode pairing kamu, komputer berhasil di-pair, komputer di-unlink, anggota tim baru bergabung | **Operate booths** untuk pairing, **Manage members** untuk anggota baru | Ya |
| **Account** | Pix Pro segera berakhir, pembayaran Pix Pro gagal, Event Pass dimulai, Event Pass berakhir | **View billing** | Ya |
| **Tips and news** | Paling banyak satu tips seminggu, fitur baru, milestone | Semua. Tiap tips cuma dikirim ke orang yang relevan. Milestone: owner dan role dengan **Manage finance** di semua booth | Ya |

Tiga notifikasi gak punya switch sendiri:

- **Peran kamu berubah** selalu dikirim ke orang yang role-nya diganti.
- **Laporan kamu sudah siap** cuma dikirim ke partner yang bersangkutan, kalau email login Pixture-nya sama dengan email partner itu.
- **Pembayaran gagal terus** (3 pembayaran ditolak berturut-turut di satu booth dalam 15 menit, paling banyak sekali sejam) dikirim ke orang yang dapat setiap penjualan dan ke orang Booth health. Notifikasi ini berhenti kalau dua-duanya dimatikan.

Owner akun selalu dapat semua yang diizinkan switch-nya sendiri: pengaturan role gak pernah membatasi owner.

## Langkah 1: Pilih apa yang didapat tiap role {#step-1-choose-what-each-role-gets}

Di website, sebagai owner atau dengan **Manage members**:

1. Klik **Settings** di sidebar, terus **Members**, terus **Manage Roles**.
2. Klik **Edit** di satu role, misalnya Operations.
3. Di tab **Booths**, matiin **All booths** untuk membatasi role-nya. Centang **Regions** (wilayah) yang utuh, masing-masing ada jumlah booth-nya, dan pakai **Choose** di **Single booths** untuk booth di luar wilayah. Wilayah selalu ikut perubahan: booth yang nanti kamu tambahkan ke wilayah itu langsung tercakup tanpa edit role.
4. Di tab **Notifications**, matiin grup yang gak perlu didapat role ini. Switch yang redup bertuliskan "Needs a permission above": kasih akses itu ke role-nya di tab **Permissions**, switch-nya langsung aktif.
5. Klik **Save Changes**.

![Edit Role di tab Booths, dengan wilayah East dan West](/img/docs/steps/tutorials-phone-notifications--role.webp)

![Edit Role di tab Notifications, dengan satu switch per grup notifikasi](/img/docs/steps/tutorials-phone-notifications--role-alerts.webp)

Wilayah yang kamu kasih ke role berlaku di mana-mana, bukan cuma untuk notifikasi: Dashboard, Booths, Transactions, Gallery dan Health nampilin booth yang sama. Editor role di aplikasi Android punya bagian **Notifications** dan pemilih wilayah yang sama.

<!-- UNCONFIRMED-IPHONE: the iPhone role editor gets the same Notifications section and region picker in the stage 5 iPhone build (not built yet). -->

Manajer yang role-nya sendiri gak lihat semua booth gak bisa ngasih wilayah ke role: "Only someone who sees every booth can give a role regions." Minta tolong ke owner.

## Langkah 2: Izinkan notifikasi di HP {#step-2-allow-notifications-on-your-phone}

1. Buka Pixture Manager dan izinkan notifikasi waktu aplikasinya minta.
2. Kalau dulu kamu tolak: buka **Settings** di aplikasi. Di **Notifications**, **Push Notifications** nampilin **Enable** selama notifikasinya mati. Tap itu, terus izinkan Pixture Manager di pengaturan HP.
3. Tap **Notification Settings**.

Satu HP bisa dapat notifikasi dari beberapa akun tempat kamu bergabung. Tiap notifikasi diawali nama akunnya, misalnya "Acme: Wynwood Mall offline".

## Langkah 3: Pilih notifikasi kamu sendiri {#step-3-choose-your-own-alerts}

**Notification Settings** nampilin **Pause** dan **Booths** di atas, terus satu kartu per grup.

1. Nyalain atau matiin notifikasi satu-satu. Switch grupnya nyalain atau matiin semua isinya sekaligus.
2. Di **Sales**, pilih cara kamu dapat kabar soal uang: **Every sale**, **Daily summary**, **Weekly summary**, campuran, atau mati semua. Sales gak punya switch grup.
3. Grup yang ada gemboknya diatur oleh role kamu. "Not in your role" artinya role kamu gak punya permission yang dibutuhkan. "Off for your role" artinya owner matiin grup itu untuk role kamu (Langkah 1). Tanya owner kalau kamu butuh.

![Notification Settings di Android dengan Pause, Booths dan switch Booth health](/img/docs/steps/tutorials-phone-notifications--settings.webp)

![Kartu Sales dengan Every sale, Daily summary dan Weekly summary, plus grup Finance dan Marketing yang terkunci](/img/docs/steps/tutorials-phone-notifications--locked.webp)

Pilihan kamu nempel ke kamu, bukan ke HP-nya: ikut pindah ke HP baru dan tetap ada setelah kamu logout terus login lagi.

Halaman booth di aplikasi masih punya kartu **Notifications** sendiri. Matiin notifikasi di situ cuma membisukannya untuk booth itu saja.

## Langkah 4: Pilih booth yang kamu pegang {#step-4-pick-the-booths-you-look-after}

1. Tap **Booths**.
2. **All my booths** ngasih notifikasi untuk semua booth yang dicakup role kamu. **Chosen** bikin kamu bisa centang **Regions** dan booth satuan. Pencarian nemuin booth atau wilayah dari namanya, dan baris bawah ngitung jumlahnya ("36 of 130 booths").
3. Tap **Save**.

![Lembar Booths dengan Chosen, wilayah Bali dan Jakarta dicentang, dan 36 of 130 booths](/img/docs/steps/tutorials-phone-notifications--booths.webp)

Kamu cuma bisa milih di dalam booth role kamu. Pilihan ini juga mempersempit ringkasan harian dan mingguan, hasil bulanan dan ringkasan pagi kamu: semuanya cuma ngitung booth yang kamu pilih. Notifikasi yang gak soal satu booth (Pix Pro dan Event Pass, laporan, milestone) gak ikut dipersempit.

## Langkah 5: Jeda waktu kamu libur {#step-5-pause-when-you-are-off}

1. Tap **Pause**.
2. Pilih **For 1 hour**, **Until tomorrow 08:00** (jam pagi di HP kamu) atau **Until I turn it back on**, terus tap **Pause**.
3. Untuk selesai lebih cepat, tap **Pause** lagi dan **Turn back on**.

Selama dijeda, gak ada yang muncul di HP mana pun milik kamu, tapi semua notifikasi tetap masuk ke inbox, jadi kamu bisa baca apa yang terjadi nanti.

## Langkah 6: Kirim tes ke diri sendiri {#step-6-send-yourself-a-test}

Di bagian bawah **Notification Settings**, tap **Send a test notification**. Dalam beberapa detik masuk satu contoh notifikasi untuk tiap grup notifikasi yang nyala buat kamu, misalnya "🔴 Booth uji coba offline" untuk Booth health. Isinya selalu diawali "Uji coba:". Grup yang mati buat kamu atau role kamu gak ngirim apa-apa, jadi tes ini juga nunjukin notifikasi apa aja yang kamu dapat. Kalau semua grup mati, yang masuk satu notifikasi tes biasa. Baris di bawah tombolnya ngasih tahu hasilnya:

| Pesan | Artinya |
|---|---|
| "Sent to 1 phone." | Sudah terkirim. Kalau gak muncul, cek pengaturan notifikasi HP dan mode Jangan Ganggu |
| "Notifications are paused until ..." | Pause kamu nyala (Langkah 5) |
| "No phone is registered yet." | HP ini belum selesai daftar notifikasi. Izinkan notifikasi Pixture Manager, terus buka aplikasinya lagi |
| "Notifications are off for Pixture Manager on this phone." | Tap **Open settings** dan izinkan |
| "Could not reach your phone. Try again." | Layanan push HP gak menjawab. Coba lagi semenit kemudian |
| "Wait a moment before sending another test." | Satu tes tiap 30 detik |

Notifikasi tes gak masuk ke inbox.

## Langkah 7: Kerjakan langsung dari notifikasi {#step-7-act-from-the-notification}

**Tampilan notifikasi.** Judul notifikasi masalah diawali 🔴, misalnya booth offline. Judul peringatan diawali ⚠️, misalnya kertas menipis. Kabar baik dan info gak pakai tanda. Di iPhone notifikasinya nampilin ikon Pixture Manager. Di Android nampilin logo photo strip Pixture warna putih di lingkaran gelap, plus ikon bulat kecil sesuai warna notifikasinya.

Tekan dan tahan notifikasinya di iPhone, atau buka lebar di Android, untuk lihat gambar besar dan tombolnya. Warna gambarnya sama: hijau untuk kabar baik, merah untuk masalah, kuning untuk peringatan, oranye untuk info. Contohnya, pembayaran masuk nampilin kartu di atas mesin pembayaran.

Tombolnya nyelesaiin urusan tanpa buka aplikasi.

<!-- UNCONFIRMED-IPHONE: the iPhone build is not ready. Its button label is planned as "Mute this booth for 1 hour" (Android shows "Mute 1 hour" because Android cuts long labels), and the picture on iPhone needs the new app version too. -->

| Tombol | Di notifikasi apa | Fungsinya |
|---|---|---|
| **Mute 1 hour** | Booth offline, masih offline | Notifikasi Booth health soal booth itu gak muncul di HP kamu selama sejam. Cuma untuk kamu, dan penjualan tetap masuk. Tekan lagi untuk mulai ulang sejamnya. Setelah sejam, kamu dapat satu pengingat "masih offline" kalau booth-nya masih mati |
| **New roll loaded** | Kertas habis, kertas masih habis | Mulai hitung kertas lagi dengan ukuran roll terakhir, sama seperti di halaman Health. Butuh **Operate booths** di booth itu |
| **Copy code** | Kode pairing kamu | Nyalin kodenya, siap diketik di komputer booth |
| **Mark as read** | Semua notifikasi | Nandain sudah dibaca di inbox kamu dan ngilangin notifikasinya |

![Notifikasi offline di Android dengan gambarnya, Mute 1 hour dan Mark as read](/img/docs/steps/tutorials-phone-notifications--push.webp)

Kalau tombolnya gak bisa nyambung ke Pixture (gak ada internet, atau role kamu gak boleh), notifikasinya tetap ada dan ditambah "Did not work. Open the app to try again." Tap notifikasinya sendiri untuk buka halaman yang pas, misalnya halaman booth.

**Kode pairing di HP kamu.** Waktu kamu bikin kode pairing di website, kodenya juga dikirim ke HP kamu, dan cuma ke HP kamu: "Kode pairing untuk Wynwood Mall, 482 913. Ketik di komputer booth. Berlaku 10 menit." Jadi kamu bisa jalan ke booth sambil bawa kodenya. Kode yang dibuat di aplikasi atau oleh Lucy gak dikirim lagi, soalnya kamu sudah lihat. Setelah 10 menit, inbox nampilin "Kode ini sudah kedaluwarsa".

## Langkah 8: Kenali yang datang sendiri {#step-8-know-what-arrives-on-its-own}

**Inbox.** Tap ikon lonceng di menu samping. Semua notifikasi ada di situ selama 90 hari, termasuk yang gak sempat kamu lihat waktu muncul. Tiap baris punya ikon kecil di lingkaran berwarna: hijau kabar baik, merah masalah, kuning peringatan, oranye info. Judul di inbox gak pakai 🔴 atau ⚠️. Status dibaca atau belum itu milik kamu sendiri: kamu baca satu notifikasi, punya teman satu tim gak ikut jadi dibaca. **Mark All Read** ngilangin titik-titik kamu.

![Inbox Notifications di Android dengan notifikasi offline, pembayaran, kertas menipis, selamat pagi dan Pix Pro, masing-masing dengan ikon berwarna](/img/docs/steps/tutorials-phone-notifications--inbox.webp)

**Ringkasan dan jamnya**, mengikuti zona waktu akun kamu:

| Notifikasi | Kapan | Contoh |
|---|---|---|
| Ringkasan harian | Tiap hari jam 21.00 | "Hari ini: Rp 4.250.000 dan $120. 85 sesi di 12 booth. Terbaik: Wynwood Mall." |
| Ringkasan mingguan | Senin jam 08.00, untuk Senin sampai Minggu | "Minggu lalu: Rp 28.400.000. 560 sesi, naik 12% dari minggu sebelumnya. Hari terbaik: Sabtu." |
| Hasil bulanan | Tanggal 1 jam 08.00 | "November: Rp 112.000.000. Laba setelah biaya dan pajak: Rp 41.500.000." |
| Promo | Jam 09.00 di hari promo mulai, 3 hari sebelum berakhir, dan setelah berakhir | "Weekday deal berakhir 3 hari lagi. Sudah dipakai 46 kali." |
| Template terlaris | Senin jam 09.00 | "Template terlaris minggu lalu: Wedding gold. 212 sesi. 3 template tidak dipakai." |
| Tips | Selasa jam 10.00, paling banyak satu seminggu | "Tips: isi kertas Kemang Mall lebih awal. Kertasnya habis 4 kali dalam 30 hari terakhir." |
| Fitur baru | Antara jam 09.00 dan 20.00, setelah kami terbitkan | "Baru di Pixture" dan fiturnya |

Ringkasan pakai angka yang sama dengan Dashboard kamu dan cuma ngitung booth kamu. Mata uang yang beda gak pernah dijumlahkan. Hari atau minggu tanpa penjualan gak ngirim apa-apa. Notifikasi penjualan datang begitu Pixture tahu ada penjualan. Penjualan yang sampai ke Pixture telat lebih dari 15 menit, misalnya dari booth yang tadinya offline, gak dikirim satu-satu: semuanya dihitung di ringkasan. Pembayaran tes gak pernah ngirim notifikasi.

**Ringkasan pagi.** Di jam buka, satu "Selamat pagi" per orang: berapa booth kamu yang online, penjualan kemarin (kalau role kamu boleh lihat penjualan), dan booth mana yang perlu kertas atau perlu dicek. "2 dari 3 booth online. Kemarin: Rp 250.000. Kemang Mall perlu kertas." Ringkasan pagi butuh jam buka: di hari booth kamu gak punya jam buka, gak ada ringkasan pagi.

**Tips** diambil dari data akun kamu sendiri, misalnya booth yang sering kehabisan kertas atau template yang gak dipilih siapa pun selama 60 hari. Gak pernah lebih dari satu seminggu, dan tips yang sama gak dikirim dua kali dalam 60 hari.

**Milestone** jarang datang: penjualan pertama, hari terbaik, sesi ke-1.000 dan ke-10.000, bulan terbaik. Dalam mata uang akun kamu.

**Satu notifikasi untuk banyak booth.** Kalau beberapa booth offline, online lagi, atau belum buka dalam 2 menit (misalnya listrik mall padam), notifikasi pertama langsung datang dan sisanya digabung jadi satu: "5 booth di East offline". Nama wilayah disebut kalau semuanya ada di wilayah yang sama. Inbox tetap punya satu baris per booth.

**Masih offline dan kertas masih habis.** Kalau booth masih offline atau kertasnya masih habis setelah satu jam jam bukanya, dan belum ada orang di tim yang baca notifikasi pertamanya, notifikasinya dikirim sekali lagi: "Wynwood Mall masih offline. Tidak ada sinyal lebih dari satu jam." Di luar jam buka, notifikasinya nunggu.

**Jam buka bikin jam tutup tetap sepi.** Notifikasi offline gak dikirim di luar jam buka booth, tapi cuma kalau booth itu ikut jam buka (**Health > Opening hours**, di HP atau di website). Booth tanpa jam buka dianggap buka seharian. Lihat [Kasih jam buka ke booth kamu](./booth-health-alerts.md#step-3-give-your-booths-opening-hours).

## Langkah 9: Pantau event dari layar kunci {#step-9-follow-an-event-on-your-lock-screen}

Selama event jalan, layar kunci HP kamu nampilin event itu secara live: jam event, jumlah sesi dan cetak hari ini, level kertas paling rendah di antara booth-nya, dan satu baris kondisi. Uang gak pernah ditampilkan.

Butuh Pixture Manager 1.0.6 atau lebih baru di iPhone, atau 1.0.3 atau lebih baru di Android. Gak ada yang perlu dinyalakan: semua orang yang role-nya punya **View events** dapat semua event akun yang sedang jalan, di semua HP tempat mereka login.

Tampilan live ikut bahasa HP. Contoh di bawah pakai bahasa Indonesia.

![Contoh layar kunci iPhone yang digambar aplikasinya: Rina & Dimas Wedding, 18:00 - 23:00, 148 Sesi, 212 Cetak, 8% Kertas, 1 masalah · Kemang Mall kertas 8%, dengan Foto, Event dan Kondisi](/img/docs/steps/tutorials-phone-notifications--live-iphone-id.webp)

- **Jam** di atas: "18:00 - 23:00". Sebelum mulai: "Mulai 18:00". Di event beberapa hari: "Hari 2 dari 3 · 10:00 - 22:00", dengan angka hari itu. Setelah selesai: "Selesai 23:08".
- **Baris kondisi** punya ikon dan warnanya sendiri: "Semua aman · 3 dari 3 online" hijau, "1 peringatan · Hall B kertas 18%" kuning, "1 masalah · Kemang Mall kertas 8%" merah. Angka Kertas juga ikut jadi kuning atau merah.
- **Tombol:** **Foto** buka album event, **Event** buka halaman event, dan **Kondisi** buka halaman Health, atau halaman kondisi booth itu kalau cuma satu booth yang perlu dicek. **Kondisi** cuma muncul kalau role kamu bisa lihat Health. Setelah event selesai, tinggal **Foto** dan **Event**. Tiap tombol buka aplikasinya setelah HP dibuka kuncinya.

**Telat.** Cuma untuk event yang punya tanggal dan jam mulai:

- Setelah jam mulai ditambah toleransi telat kamu (**Count as late after** di [Health > Opening hours](./booth-health-alerts.md#step-3-give-your-booths-opening-hours), 15 menit kalau belum diubah), booth yang belum nyala tampil merah: "Kemang Mall telat 17 mnt". Kalau belum ada booth yang nyala sama sekali, seluruh event tampil **Telat**.
- Booth yang nyalanya telat tampil kuning selama 30 menit: "Kemang Mall telat buka 19 mnt".
- Tiap booth yang telat juga ngirim satu notifikasi berbunyi, sekali per hari event, di grup Booth health: "Kemang Mall belum buka. Rina & Dimas Wedding mulai 18:00, tapi booth belum online."

![Contoh layar kunci iPhone yang digambar aplikasinya untuk event yang telat: Telat, 18:00 - 23:00, 0 Sesi, 0 Cetak, Telat 17 mnt · 0 dari 3 online](/img/docs/steps/tutorials-phone-notifications--live-late-iphone-id.webp)

**Kapan jalannya:**

- **Mulai** waktu booth pertama di event itu online, atau di jam mulai event, mana yang duluan.
- **Selesai** waktu event selesai, atau setelah semua booth offline 30 menit (kecuali event-nya lagi telat). Angka terakhirnya tetap tampil sekitar 1 jam.
- Gak pernah bunyi, dan **Pause** gak menghentikannya. Masalah yang beneran tetap datang sebagai notifikasi sendiri.

**Di iPhone** tampil di layar kunci dan di Dynamic Island. Tekan dan tahan Dynamic Island untuk lihat angka, baris kondisi dan tombolnya. Paling banyak 5 event tampil bersamaan, yang mulainya paling awal duluan. Hari yang panjang tetap jalan terus melewati batas 8 jam dari Apple.

**Di Android** tampil sebagai notifikasi di atas layar kunci, dengan **Foto**, **Event** dan **Kondisi**. Di Android 16 ada chip di status bar yang nampilin jumlah sesi, atau masalahnya ("Telat 17 mnt"). Android yang lebih lama nampilin notifikasi yang sama tanpa chip. Kalau digeser untuk ditutup, notifikasinya gak muncul lagi di HP itu selama sisa hari itu.

![Event live di layar kunci Android dalam bahasa Inggris: Live · 18:00 - 23:00, 148 sessions, 212 prints, Paper 63%, All good · 3 of 3 online, dengan Photos, Event dan Health](/img/docs/steps/tutorials-phone-notifications--live-android.webp)

**Untuk mematikannya**, pakai pengaturan HP. Aplikasinya gak punya switch untuk ini.

- iPhone: **Settings > Pixture Manager > Live Activities**.
- Android: notifikasi **Event live** dari Pixture Manager.

Kalau HP-nya memblokir, halaman event nampilin "Lock screen: off in phone settings · Open settings" di iPhone, atau "Layar kunci: mati di pengaturan HP · Buka pengaturan" di Android berbahasa Indonesia. Tap **Open settings** (**Buka pengaturan**) untuk mengizinkannya lagi.

## Cek Hasilnya {#check-it-worked}

- **Send a test notification** bilang "Sent to 1 phone." dan contoh notifikasi muncul untuk tiap grup yang nyala.
- Minta teman satu tim dengan role wilayah lihat baris **Booths** mereka: isinya cuma wilayah mereka.
- Tutup aplikasi Pixture Photobooth di booth uji coba saat jam bukanya. Dalam sekitar 12 menit HP kamu dapat notifikasi "🔴 ... offline" dengan **Mute 1 hour** dan **Mark as read**.
- Di hari event, kunci HP kamu. Begitu ada booth event itu yang online, event-nya tampil dengan jam, angka dan baris kondisinya.

## Tips {#tips}

- **Pisahkan uang dan booth ke role yang beda.** Operations dapat Booth health dan Booths and team; Finance dapat Sales dan Finance. Matiin sisanya per role di Langkah 1, biar gak ada yang membisukan aplikasinya gara-gara kebanyakan notifikasi.
- **Partner dan investor pakai ringkasan harian.** Satu notifikasi jam 21.00 lebih enak dibaca daripada 160 notifikasi penjualan di Sabtu yang ramai.
- **Pakai wilayah, bukan booth satuan,** untuk tim. Booth baru yang masuk wilayah itu langsung tercakup hari itu juga.
- **Atur jam buka.** Jam buka bikin malam tutup tetap sepi, nentuin jam ringkasan pagi, dan nentuin kapan "masih offline" dikirim.
- **Jeda, jangan dimatikan,** habis event panjang. Pause tetap ngisi inbox, jadi paginya kamu bisa cek apa yang terjadi.

## Kalau Ada Masalah {#troubleshooting}

| Masalah | Kenapa | Solusi |
|---|---|---|
| Gak ada notifikasi sama sekali | Notifikasi Pixture Manager mati, Pause nyala, atau HP login ke akun lain | Tap **Send a test notification** (Langkah 6) dan ikuti pesannya |
| Tes masuk, tapi notifikasi booth gak masuk | Role kamu gak mencakup booth itu, kamu milih booth lain (Langkah 4), atau notifikasi atau grupnya mati | Cek **Booths** dan switch-nya. Grup yang terkunci perlu owner (Langkah 1) |
| Teman satu tim dapat notifikasi soal booth yang bukan miliknya | Role-nya mencakup **All booths** | Batasi role-nya ke wilayah atau booth (Langkah 1) |
| Gak ada notifikasi tiap penjualan | **Every sale** mati dari awal untuk role tanpa **Manage finance** | Nyalakan **Every sale** di **Sales** |
| Notifikasi penjualan kebanyakan | **Every sale** nyala | Matiin dan pakai **Daily summary** |
| Gak ada notifikasi offline di malam hari | Booth-nya ikut jam buka dan sekarang lagi tutup (Langkah 8) | Memang begitu. Ubah jamnya di **Health > Opening hours** kalau booth-nya harusnya buka |
| Gak ada ringkasan pagi | Booth kamu gak punya jam buka hari ini, atau **Morning brief** mati | Kasih jam buka ke booth-nya |
| Notifikasi pakai bahasa yang salah | Notifikasi ikut bahasa HP waktu Pixture Manager terakhir dibuka. Aplikasi versi lama selalu dapat bahasa Inggris | Update Pixture Manager, atur bahasa HP, terus buka aplikasinya lagi (atau tap **Send a test notification**) |
| Gak ada gambar atau tombol di notifikasi | Gambar dan tombol cuma muncul kalau notifikasinya dibuka lebar. Aplikasi versi lama gak punya keduanya | Tekan dan tahan (iPhone) atau buka lebar (Android). Update Pixture Manager |
| Tombol bilang "Did not work" | Gak ada internet, atau role kamu gak boleh melakukannya di booth itu | Buka aplikasinya dan kerjakan dari situ |
| Event live gak tampil di layar kunci | Pixture Manager lebih lama dari 1.0.6 (iPhone) atau 1.0.3 (Android), atau role kamu gak punya **View events** | Update Pixture Manager. Minta **View events** ke owner |
| Halaman event bilang "Lock screen: off in phone settings" (Android: "Layar kunci: mati di pengaturan HP") | HP-nya memblokir | Tap **Open settings** (**Buka pengaturan**). Di iPhone, izinkan **Live Activities**. Di Android, izinkan notifikasi aplikasinya, termasuk **Event live** |
| iPhone cuma nampilin sebagian event yang jalan | iPhone nampilin paling banyak 5 sekaligus, yang mulainya paling awal duluan | Buka event lainnya di aplikasi |
| Booth gak pernah tampil telat | Event-nya gak punya tanggal atau jam mulai | Kasih tanggal dan jam mulai ke event-nya |

## Terkait {#related}

- [Pantau Kondisi Booth dan Dapat Notifikasi](./booth-health-alerts.md)
- [Tambah Tim dan Atur Role](./team-and-roles.md)
- [Kelola Akun dari iPhone](./iphone-app.md)
- [Notifications, Lucy and Settings](../iphone-app/notifications-lucy-and-settings.md)
