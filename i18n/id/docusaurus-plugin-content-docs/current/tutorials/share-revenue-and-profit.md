---
sidebar_position: 5
title: Bagi Omzet dan Profit dengan Partner
description: Atur venue dengan bagi omzet, investor dengan bagi profit plus pengembalian modal, dan crew dengan bagi profit, baca bagian masing-masing, dan kirim laporan tiap partner, sebagai PDF atau lewat email tiap bulan.
tags: [tutorials, finance, partners, venue, investor]
---

# Bagi Omzet dan Profit dengan Partner

"Bulan ini venue dapat berapa, investor dapat berapa, saya sisa berapa?" Di tutorial ini kamu nambah tiga partner: venue yang dapat bagian dari omzet satu kiosk, investor yang dapat bagian dari profit dan modalnya balik bertahap, dan crew yang dapat bagian dari profit. Di akhir kamu baca bagian masing-masing untuk satu bulan, download laporan untuk tiap partner, dan biarkan Finance mengirim laporannya lewat email tiap bulan. Siapkan waktu sekitar 15 menit, setelah biaya kamu sudah masuk.

## Kapan Dipakai {#when-to-use-it}

- **Kiosk self-service di mall atau kafe.** Venue ngasih tempat dengan imbalan 20% dari pemasukan kiosk, bukan sewa. **Revenue share** di kiosk itu ngitung otomatis tiap bulan.
- **Investor yang modalin booth.** Dia dapat 40% profit, plus modalnya balik dalam 24 bulan. **Profit share** dan **Capital repayment** di satu partner ngerjain dua-duanya.
- **Crew atau co-founder dengan persentase.** 5% profit, dengan **Minimum guarantee** biar bulan sepi tetap ada yang dibayar.
- **Sewa event dengan partner yang bawa klien.** Bagian di **Whole business**, biar booking fee dan penjualan event ikut dihitung.

Pakai biaya, bukan partner, kalau jumlahnya gak tergantung penjualan atau profit, misalnya sewa flat: tambahkan sebagai biaya **Monthly** (lihat [Pantau Laba Rugi](./profit-and-loss.md)) atau kasih partner itu **Fixed monthly amount**.

## Sebelum Mulai {#before-you-start}

- Partner butuh Pix Pro berbayar, bulanan atau tahunan. Event Pass atau free trial gak membukanya; tab **Partners** lalu bertuliskan "Partners are part of Pix Pro".
- Role kamu butuh **Manage finance**. Owner dan admin punya.
- Biaya, kertas dan pajak sudah dimasukkan duluan, biar profit yang dibagi itu profit beneran. Lihat [Pantau Laba Rugi](./profit-and-loss.md).
- Isi perjanjiannya: persentase, kiosk mana yang kena, besar modal, dan berapa bulan sampai balik.

## Persiapan {#prepare}

Pahami urutan pembagian uang tiap bulan, biar kamu bisa jelasin ke partner:

1. Omzet: penjualan kiosk, penjualan event dan booking fee.
2. Bagi omzet (revenue share) dipotong duluan, sebagai biaya.
3. Biaya lain dan kertas.
4. Pajak.
5. Sisanya net profit. Bagi profit (profit share) diambil dari sini.
6. Sisanya punya kamu.

Pilih term yang pas untuk tiap janji:

| Term | Yang didapat partner | Cocok untuk |
|---|---|---|
| **Revenue share** | Persentase dari omzet, berapa pun profitnya | Venue: gampang dicek ke penjualan, tetap dibayar walau bulan rugi |
| **Profit share** | Persentase dari net profit; nol di bulan rugi | Investor atau partner yang ikut nanggung risiko |
| **Fixed monthly amount** | Jumlah yang sama tiap bulan | Sewa atau retainer |
| **Capital repayment** | Modalnya balik, tiap bulan atau di akhir kontrak | Investor yang beliin alat |
| **Minimum guarantee** | Paling sedikit segini per bulan dari term persentasenya | Crew yang butuh jaminan minimum |

Tulis perjanjiannya bareng partner sebelum dimasukkan: persentase, cakupannya (satu kiosk, beberapa, atau seluruh bisnis) dan mulai bulan apa berlaku.

## Langkah 1: Tambah venue {#step-1-add-the-venue}

1. Klik **Finance** di sidebar, buka tab **Partners** dan klik **Add partner** di kanan baris tab.
2. Ketik **Name** venue dan pilih **Role** **Venue**. **Email** adalah tujuan laporannya kalau kamu kirim laporan lewat email (Langkah 6).
3. Di **Add a term**, klik **+ Revenue share** dan ketik **Rate (%)**, misalnya 20.
4. Atur **Scope** ke **Selected kiosks** dan centang kiosk venue itu.
5. Biarkan **Changes apply from** di bulan ini, atau pilih bulan sebelumnya atau **The start** kalau perjanjiannya sudah jalan.
6. Klik **Save partner**.

Bagian venue sekarang muncul di **Variable costs** di Profit & Loss, bertanda **automatic**. Dari penjualan kiosk Rp 10.750.000, 20%-nya Rp 2.150.000.

## Langkah 2: Tambah investor {#step-2-add-the-investor}

1. Klik **Add partner**, ketik nama investor dan pilih **Role** **Investor**.
2. Klik **+ Profit share**.
3. Ketik **Rate (%)**, misalnya 40, dan biarkan **Scope** di **Whole business**.
4. Klik **+ Capital repayment**. Di **Paid to the investor**, pilih **Every month**, atau **End of contract** kalau uangnya kamu tabung dulu dan dibayar di akhir.
5. Ketik **Capital** (Rp 60.000.000) dan pilih **First month**.
6. Ketik **Months** (24), atau pilih kapan kontraknya berakhir di **Contract ends**. **Amount** nampilin Rp 2.500.000 per bulan.
7. Biarkan **Paid from** di **Owner's share** kalau uangnya diambil dari bagian kamu. Pilih **Kiosk profit, before split** kalau dipotong dari profit sebelum dibagi ke siapa pun.
8. Klik **Save partner**.

![Dialog Add partner dengan Role, + Profit share, Rate, Paid to the investor, Capital dan First month, Months, Paid from dan Save partner ditandai](/img/docs/steps/tutorials-share-revenue-and-profit--investor-dialog.webp)

Jumlahnya adalah modal dibagi jumlah bulan; bulan terakhir nampung sisanya. Jumlah ini dihitung tiap bulan, termasuk di bulan rugi. Kalau mau balikin modal pakai persentase profit, pilih **From profit**.

Klik bar di kolom **Capital payback** buat ngoreksi satu bulan atau nyatat pembayaran. Lihat [Follow the Payback](../dashboard/finance.md#follow-the-payback).

## Langkah 3: Tambah crew {#step-3-add-staff}

1. Klik **Add partner**, ketik namanya dan pilih **Role** **Staff**.
2. Klik **+ Profit share**, ketik 5 dan biarkan **Whole business**.
3. Untuk janji minimum, klik **+ Minimum guarantee** dan ketik **Minimum per month**. Di bulan sepi, halaman ini menambah bagiannya sampai minimum itu.
4. Klik **Save partner**.

## Langkah 4: Baca bulannya {#step-4-read-the-month}

1. Pilih bulan di atas Finance dan buka tab **Partners**.
2. Baris venue nampilin bagi omzetnya bulan itu.
3. Baris investor menjumlahkan bagi profit dan modal yang dibayar bulan itu. Uang yang ditabung buat akhir kontrak gak masuk di sini.
4. Baris **Owner** nampilin yang kamu pegang: sisa profit, dikurangi modal yang dibayar atau ditabung.

![Tab Partners untuk Desember 2026 dengan tab Partners dan jumlah untuk venue, investor dan owner ditandai](/img/docs/steps/tutorials-share-revenue-and-profit--partners-month.webp)

Di **Profit & Loss**, **Profit distribution** nampilin pembagian yang sama dengan **Retained by owner**, pengembalian modal dan **Owner's net**. Lihat [Pantau Laba Rugi](./profit-and-loss.md).

## Langkah 5: Download laporannya {#step-5-download-their-statement}

1. Biarkan bulan yang dipilih di atas, atau pilih **All months** untuk tahun berjalan.
2. Di tab **Partners**, klik **Statement** di baris partner. PDF ter-download.
3. Kirim sendiri ke partner, lewat email atau chat. Atau biarkan Finance mengirimnya lewat email tiap bulan (Langkah 6).

![Tab Partners dengan pilihan bulan dan tombol Statement di baris partner contoh ditandai](/img/docs/steps/tutorials-share-revenue-and-profit--partners-statement.webp)

![PDF laporan revenue share untuk venue, nomor RS-2026-10-001: jumlah yang harus dibayar, revenue share 20% dan penjualan kotor per minggu](/img/docs/finance-partner-statement-pdf.webp)

Laporannya cuma nampilin angka partner itu sendiri: berapa haknya dan cara ngitungnya. Gak pernah nampilin nama partner lain atau bagian kamu. Revenue share ditambah penjualan kotor per minggu, profit share ditambah net profit asalnya, dan capital repayment ditambah catatan modalnya. Nomornya diawali **RS** (revenue share), **PS** (profit share), **IS** (investor) atau **ST**.

## Langkah 6: Kirim laporan lewat email tiap bulan {#step-6-email-statements-every-month}

1. Di tab **Partners**, buka tiap partner, cek **Email**-nya dan nyalakan **Email statement**. Klik **Save partner**.
2. Buka tab **Statements**. Set **Frequency** ke **Monthly** dan **Send on** ke tanggal yang kamu mau, misalnya tanggal 5.
3. Untuk menambah akuntan kamu, klik **Add recipient**, ketik nama dan email-nya, lalu simpan.
4. Klik **Send test**. Profit and Loss Statement masuk ke inbox kamu sendiri, ditandai "Test", jadi kamu bisa lihat email-nya dulu.

![Dialog edit partner: venue dengan email-nya dan Email statement menyala](/img/docs/finance-partner-email.webp)

Di tanggal kirim, tiap partner dapat laporannya sendiri dengan PDF terlampir, dan kamu dapat salinannya. Kamu dan akuntan kamu dapat Profit and Loss Statement. Setelah kamu bayar partner, klik **Mark as paid** di laporannya pada **Statement history**. Semua pilihannya ada di [Statements by Email](../dashboard/finance.md#statements-by-email).

## Cek Hasilnya {#check-it-worked}

- Tab **Partners** nampilin tiap partner dengan term-nya sebagai chip, dan jumlah untuk bulan itu.
- Baris **Owner** adalah sisanya, dikurangi modal yang dibayar atau ditabung dari bagian kamu.
- Di **Profit & Loss**, bagian venue ada di **Variable costs**, dan **Profit distribution** nampilin investor dan crew.
- PDF laporan terbuka dengan nama partner dan cuma angka miliknya.
- Di **Statements**, **Next delivery** nampilin tanggal kirim dan jumlah penerima, dan email test-nya ada di inbox kamu.

## Tips {#tips}

- **Perjanjian berubah? Jangan bikin partner baru.** Edit partnernya, ubah term-nya, dan pilih **Changes apply from**. Bulan-bulan sebelumnya tetap pakai angka lama. Pilih **The start** cuma untuk benerin salah ketik atau perjanjian yang memang berlaku dari awal.
- **Mengakhiri perjanjian:** **Remove** mengakhiri partner mulai bulan ini dan menjaga bulan-bulan sebelumnya. Kalau kamu kirim laporan lewat email, laporan bulan terakhirnya tetap dikirim di tanggal kirim berikutnya. Partner yang salah ditambahkan bulan ini langsung terhapus total.
- **Venue cuma dapat dari kiosk-nya sendiri.** Bagian yang diatur di satu kiosk cuma ngitung penjualan kiosk itu sendiri. Sesi di event dihitung di event-nya, jadi untuk bagi pemasukan event, taruh term-nya di **Whole business**.
- **Total bagian gak bisa lewat 100%.** Revenue share di satu kiosk, atau di seluruh bisnis, gak bisa lebih dari 100% kalau dijumlah. Sama untuk profit share.
- **Cek sebelum bayar.** Dialognya nampilin **Estimated,** untuk bulan itu selagi kamu ngetik, jadi bisa kamu bandingkan dengan angka di kontrak.

## Kalau Ada Masalah {#troubleshooting}

| Masalah | Kenapa | Solusinya |
|---|---|---|
| Tab bertuliskan "Partners are part of Pix Pro" | Akun belum punya Pix Pro berbayar bulanan atau tahunan | Tambah komputer di halaman **Perangkat**; Event Pass atau trial gak membuka partner |
| "Revenue shares on this scope would total more than 100%" | Bagian di kiosk itu atau di seluruh bisnis kalau dijumlah lebih dari 100% | Turunkan satu rate, atau cek scope tiap term |
| "Choose this month or an earlier one" | **Changes apply from** gak bisa bulan depan | Ubah saat bulannya datang |
| Venue gak dapat apa-apa dari event yang diadakan di kiosk-nya | Sesi event dihitung di event, bukan di kiosk | Taruh bagian venue di **Whole business**, atau sepakati jumlah tetap untuk event |
| Investor gak dapat apa-apa bulan ini | Profit share nol di bulan rugi | Memang begitu; **Capital repayment** tetap jatuh tempo. Tambah **Minimum guarantee** kalau perjanjiannya menjanjikan minimum |
| **Statement** gak ada di satu baris | Partner itu gak punya term bulan ini dan gak ada yang harus dibayar | Pilih bulan saat perjanjiannya berjalan |
| Partner nampil **Add an email** di tab Statements | Partner itu belum punya email | Tambah email-nya di tab **Partners** dan nyalakan **Email statement** |
| Laporan di **Statement history** bertuliskan **Not sent** | Alamat email partner menolaknya | Perbaiki email-nya di tab **Partners**, lalu klik **Send now** |

## Terkait {#related}

- [Finance](../dashboard/finance.md)
- [Pantau Laba Rugi](./profit-and-loss.md)
- [Run an Event](./run-an-event.md)
- [Tambah Komputer Kedua atau Pindahkan Pix Pro](./add-or-move-a-computer.md)
