---
sidebar_position: 67
title: Atur Negara, Mata Uang dan Bahasa
description: Atur zona waktu dan mata uang akun kamu, kasih booth di negara lain mata uang dan jam sendiri, dan pilih bahasa dashboard serta bahasa layar booth yang dilihat tamu.
tags: [tutorials, settings, currency, timezone, language]
---

# Atur Negara, Mata Uang dan Bahasa

Di tutorial ini kamu atur zona waktu dan mata uang utama akun kamu, pilih bahasa yang dilihat tamu di booth, ganti bahasa dashboard kamu ke salah satu dari 15 bahasa, dan kasih satu booth mata uang serta zona waktunya sendiri. Pixture gak punya satu setelan "negara": empat setelan inilah yang bikin akun kamu pas dengan negara kamu. Siapkan waktu sekitar 5 menit.

## Kapan Dipakai {#when-to-use-it}

- **Tepat setelah daftar.** Pixture sudah ngisiin zona waktu dan mata uang buat kamu. Cek keduanya sebelum pasang harga apa pun: harga diketik dalam mata uang itu, dan laporan ngitung hari pakai zona waktu itu.
- **Tamu dari banyak negara.** Di mall, hotel atau nikahan dengan tamu luar negeri, biarkan tamu milih bahasanya sendiri di layar awal.
- **Booth di negara lain.** Akun kamu di Indonesia (IDR) dan kamu naruh booth self-service di mall Kuala Lumpur. Kasih booth itu MYR dan zona waktu Malaysia, booth lain tetap IDR.
- **Crew atau tamu orang Indonesia.** Set bahasa booth ke Bahasa Indonesia biar booth kamu pakai bahasa Indonesia ke tamu, dan biarkan setiap anggota tim milih bahasa dashboard-nya sendiri.

Jangan ganti mata uang utama untuk "mengonversi" harga kamu: Pixture gak pernah mengonversi angka. Kalau mau mindahin seluruh bisnis ke mata uang lain, siap-siap ketik ulang harganya (lihat peringatan di Langkah 2).

## Sebelum Mulai {#before-you-start}

- Paket apa saja: setelan ini jalan di Pix Starter dan Pix Pro.
- Untuk nyimpen setelan akun, role kamu butuh **Manage settings** (pemilik dan admin punya). Untuk mata uang dan zona waktu booth, **Manage booths**. Siapa pun bisa ganti bahasa dashboard-nya sendiri.
- Untuk narik bayaran dalam mata uang lain, payment gateway yang bisa menagih mata uang itu. Midtrans dan DOKU cuma IDR, Stripe bisa kebanyakan mata uang. Lihat [Bikin Payment Gateway](./create-a-payment-gateway.md).

## Langkah 1: Cek zona waktu {#step-1-check-the-time-zone}

1. Di dashboard, klik **Settings** di sidebar.
2. Klik **Preferences**. Kartu **Localization** berisi semua setelan di tutorial ini.
3. Di **Timezone**, pilih zona kamu, misalnya **Asia/Jakarta**.
4. Klik **Save**. Halamannya bilang "Timezone updated successfully."

![Settings > Preferences dengan Settings, Preferences, daftar Timezone dan tombol Save-nya ditandai](/img/docs/steps/tutorials-country-currency-language--timezone.webp)

Semua tanggal di dashboard tampil dalam zona waktu ini, dan Day, Week serta Month di laporan kamu mulai dan selesai mengikuti jamnya. Booth dapat zona waktu ini di sync berikutnya dan nampilin jam sesuai zona itu.

## Langkah 2: Atur mata uang utama {#step-2-set-the-default-currency}

1. Di **Default currency**, pilih mata uang berdasarkan kodenya, misalnya **IDR · Indonesian Rupiah** atau **USD · US Dollar**.
2. Klik **Save**. Kalau kamu ganti mata uang yang sudah ada, baca popup-nya ("Prices are never converted automatically.") dan klik **OK** untuk lanjut.

![Default currency dengan daftar mata uang dan Save ditandai](/img/docs/steps/tutorials-country-currency-language--currency.webp)

Setiap booth pakai mata uang ini, kecuali booth itu punya mata uang sendiri (Langkah 5).

:::caution Angka harga gak berubah
Ganti mata uang gak pernah mengonversi apa pun. Harga 35.000 dalam IDR jadi 35.000 dalam USD. Begitu selesai ganti, buka **Products** dan ketik ulang harga, paket dan nilai voucher tiap booth. Sesi yang sudah lewat tetap pakai mata uang saat sesi itu terjadi dan tetap kelihatan di bawah mata uang itu.
:::

Pixture menolak penggantian kalau bakal bikin sesuatu rusak, dan bilang alasannya: payment gateway kamu gak bisa menagih mata uang baru, ada event berbayar yang lagi jalan atau akan datang ("Finish or edit your events before changing the currency."), atau ada booth yang aplikasinya terlalu lama untuk mata uang baru itu.

## Langkah 3: Pilih bahasa booth {#step-3-pick-the-booth-language}

1. Di **Booth language**, pilih salah satu dari 15 bahasa. Pilihannya sama dengan bahasa dashboard (lihat Langkah 4).
2. Klik **Save**. Halamannya bilang "Booth language updated. Kiosks pick it up on their next sync."

![Booth language dengan daftarnya dan Save ditandai](/img/docs/steps/tutorials-country-currency-language--booth-language.webp)

Satu setelan ini berlaku untuk semua booth di akun. Yang berubah adalah tulisan bawaan aplikasi booth, dari layar awal sampai pembayaran, foto dan berbagi, juga layar untuk staf kamu di booth. Bahasa Arab dibaca dari kanan ke kiri. Tulisan yang kamu ketik sendiri di Pix Design (tombol, judul, teks izin kamu sendiri) tetap persis seperti yang kamu tulis, jadi tulis dalam bahasa yang mau dibaca tamu.

Booth yang lagi nyala ganti bahasa sendiri dalam sekitar 5 menit, selama ada di layar awal. Komputer booth harus pakai Pixture Photobooth 1.2.89 atau lebih baru. Versi lama cuma kenal English dan Bahasa Indonesia.

Email foto untuk tamu pakai bahasa yang mereka pakai di booth. Ini butuh Pixture Photobooth 1.2.93 atau lebih baru. Versi lama cuma pakai Bahasa Indonesia atau bahasa Inggris.

### Biarkan tamu milih bahasanya {#let-guests-choose}

1. Di bawah **Booth language**, nyalakan **Let guests choose**. Semua bahasa langsung aktif.
2. Klik bahasa yang gak mau kamu tampilkan. Bahasa booth kamu selalu ada.
3. Klik **Save**.

Sekarang layar awal punya tombol bahasa. Tamu mengetuknya dan milih bahasa untuk sesinya sendiri. Tamu berikutnya mulai lagi dalam bahasa booth kamu.

Fitur ini mati sampai kamu nyalakan. Mau ubah tampilan tombolnya? Buka layar awal di [UI Editor](../dashboard/pix-design/ui-editor.md).

### Satu desain dalam bahasa lain {#project-language}

Satu UI project bisa punya bahasa sendiri. Layar tamunya pakai bahasa itu, sedangkan desain kamu yang lain tetap ikut **Booth language**. Cocok untuk booth di tempat wisata atau event dengan tamu dari negara lain.

- **Desain baru:** di **Pix Design > UI Editor**, klik **New Project** dan pilih **Language**. Awalnya sama dengan bahasa booth kamu.
- **Desain yang sudah ada:** buka di [UI Editor](../dashboard/pix-design/ui-editor.md), masuk ke setelan halaman **Start**, pilih **Language**, lalu klik **Save**. **Same as account** bikin desainnya ikut **Booth language** lagi.

Tulisan yang kamu ketik sendiri gak pernah berubah. Kalau **Let guests choose** menyala, tamu tetap bisa milih bahasa lain untuk sesinya sendiri.

Fitur ini butuh Pixture Photobooth 1.2.90 atau lebih baru. Versi lama menampilkan desainnya dalam bahasa booth kamu.

### Layar staf dalam bahasa lain {#staff-language}

Di komputer booth, buka [menu operator](../desktop-app/admin-panel.md), lalu **Admin Panel > Language**, dan pilih bahasanya. Yang berubah cuma layar staf di komputer itu. Layar tamu tetap ikut bahasa desainnya. **Same as your account** mengembalikannya ke **Booth language**.

Fitur ini butuh Pixture Photobooth 1.2.90 atau lebih baru, di komputer Mac atau Windows.

## Langkah 4: Pilih bahasa dashboard kamu {#step-4-pick-your-dashboard-language}

1. Di **Language**, pilih bahasa kamu. Halamannya dimuat ulang dalam bahasa itu.

Tombol yang sama ada di menu akun: klik inisial kamu di kanan atas, terus **Language**. Pilihannya cuma berlaku untuk kamu dan disimpan di akun kamu, jadi tetap sama waktu kamu pindah komputer.

Pilihannya English, Bahasa Indonesia, Bahasa Melayu, Spanyol, Portugis (Brasil), Prancis, Jerman, Italia, Rusia, Mandarin, Jepang, Korea, Thailand, Hindi dan Arab. Dalam bahasa Arab, seluruh dashboard dibaca dari kanan ke kiri.

:::info Yang tetap bahasa Inggris
Nama fitur seperti Pix AI dan Pix Design, nama role seperti Owner dan Admin, dan beberapa pesan error tetap bahasa Inggris di semua bahasa. PDF laba rugi dan email laporannya tersedia dalam bahasa Inggris atau Bahasa Indonesia. Nama yang kamu ketik sendiri gak pernah berubah.
:::

### Website dalam 15 bahasa {#website-languages}

Website [pixture.io](https://pixture.io) terbuka dalam bahasa browser kamu. Mau ganti? Klik ikon globe di atas halaman. Halaman utama, harga, download, daftar dan login tersedia dalam 15 bahasa yang sama dengan dashboard.

Tampilan tamu di booth ikut **Booth language** di Langkah 3.

## Langkah 5: Kasih satu booth mata uang dan zona waktu sendiri {#step-5-give-one-booth-its-own-currency-and-time-zone}

1. Klik **Booths** di sidebar, buka booth-nya dan buka tab **Settings**. Currency dan Time zone ada di bagian **Booth**.
2. Di **Currency**, pilih mata uang booth itu sebagai ganti **Same as organization**. Harga yang ada gak dikonversi.
3. Di **Time zone**, pilih zona booth itu sebagai ganti **Same as organization**.
4. Klik **Save changes** di bar bawah halaman.

![Bagian Booth di tab Settings booth dengan Currency dan Time zone](/img/docs/steps/tutorials-country-currency-language--booth-currency.webp)

Sekarang buka **Products**, edit booth itu dan pasang harganya dalam mata uang baru. Selama belum, booth nampilin "This booth is in" mata uang itu "but has no" harga dalam mata uang itu, dan sesinya jalan gratis.

Zona waktu booth menjalankan jamnya sendiri untuk jadwal promo dan queue line. Untuk membatalkan, pilih **Same as organization** dan simpan.

## Cek Hasilnya {#check-it-worked}

- **Settings > Preferences** nampilin zona waktu, mata uang dan bahasa booth kamu setelah halaman dimuat ulang.
- Tanggal di Dashboard dan angka hari ini cocok dengan hari di tempat kamu.
- Setelah sync berikutnya, jalankan sesi tes: tulisan bawaan booth muncul dalam bahasa booth.
- Booth dengan mata uang sendiri nampilin harga dalam mata uang itu di **Products**, dan sesinya muncul di bawah mata uang itu di laporan.

## Tips {#tips}

- **Beberapa mata uang, gak dicampur.** Begitu booth kamu jualan dalam lebih dari satu mata uang, baris tombol mata uang **Showing** muncul di atas Dashboard, Transactions, Vouchers dan Finance. Setiap mata uang punya angkanya sendiri, gak ada yang dijumlahkan atau dikonversi.
- **Harga event pakai mata uang akun.** Booth yang ada di event yang lagi jalan atau akan datang gak bisa ganti ke mata uang lain sampai event-nya selesai.
- **Label dashboard ikut bahasanya.** Dalam Bahasa Indonesia, **Settings** jadi "Pengaturan", **Transactions** jadi "Transaksi" dan **Finance** jadi "Keuangan". Dokumentasi ini pakai nama bahasa Inggrisnya.
- **Bahasa booth berlaku untuk seluruh akun.** Kalau tamu di satu booth butuh bahasa lain, [kasih desainnya bahasa sendiri](#project-language) atau nyalakan **Let guests choose**.

## Kalau Ada Masalah {#troubleshooting}

| Masalah | Kenapa | Solusinya |
|---|---|---|
| Sesi hari ini muncul di kemarin | Zona waktunya salah | Pasang **Timezone** yang benar di **Settings > Preferences** (Langkah 1) |
| Setelah ganti mata uang, harga Rp 35.000 jadi $35,000 | Angka gak pernah dikonversi | Ketik ulang harga tiap booth di **Products** |
| "Finish or edit your events before changing the currency." | Ada event berbayar yang lagi jalan atau akan datang | Tunggu sampai selesai, atau ubah setelan pembayarannya, baru ganti |
| "Your active payment gateway (...) charges ... only." atau "Stripe can't charge ..." | Gateway kamu gak bisa menagih mata uang itu | Pilih mata uang lain, atau kasih booth-nya gateway yang bisa menagihnya |
| Booth menolak mata uang sendiri dan nyebut nama event | Booth itu ada di event yang lagi jalan atau akan datang, yang harganya dalam mata uang akun | Ganti setelah event selesai |
| "This booth is in ... but has no ... price yet" | Booth ganti mata uang dan belum punya harga dalam mata uang itu | Pasang harga booth itu di **Products** |
| Booth masih nampilin tulisan bahasa Inggris | Booth belum sync sejak kamu simpan | Tunggu sync berikutnya, atau restart aplikasi Pixture Photobooth |
| Bahasa dashboard berubah | Kamu pilih bahasa lain di website, dan pilihannya sama untuk dua-duanya | Pilih bahasa kamu lagi di menu akun |
| Gak ada tombol **Save** di Preferences | Role kamu gak punya **Manage settings** | Minta tolong pemilik akun |

## Terkait {#related}

- [Settings](../dashboard/settings.md)
- [Bikin Payment Gateway](./create-a-payment-gateway.md)
- [Tambah Tim dan Atur Role](./team-and-roles.md)
- [Baca Dashboard Kamu](./read-your-dashboard.md)
