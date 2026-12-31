---
sidebar_position: 13
title: Refund Uang Pelanggan
description: Yang perlu dilakukan kalau pelanggan sudah bayar tapi gak dapat foto, atau kena charge dua kali. Coba cetak ulang dulu, terus refund pembayarannya di akun Stripe, Midtrans, HitPay, Razorpay, DOKU, Xendit atau Kashier kamu sendiri.
tags: [tutorials, refund, payments, transactions, gateway, reprint]
---

# Refund Uang Pelanggan

Uang pelanggan masuk langsung ke akun payment gateway kamu sendiri. Pixture gak pernah memegang uang itu dan gak punya tombol refund, jadi refund-nya lewat dashboard gateway kamu. Di tutorial ini kamu cari sesinya, coba selamatkan dengan cetak ulang, terus refund kalau memang masih perlu. Siapkan waktu sekitar 10 menit.

Halaman ini soal uang pelanggan kamu. Untuk Pix Pro atau Event Pass punya kamu sendiri, lihat [Can I get a refund?](../pricing/billing-faq.md#can-i-get-a-refund).

## Sebelum Mulai {#before-you-start}

- Tanya pelanggan soal booth, jam dan jumlahnya. Screenshot pembayarannya sangat membantu.
- Kamu butuh login payment gateway yang boleh melakukan refund.

## Langkah 1: Cari sesinya {#step-1-find-the-session}

1. Buka **Transactions** di dashboard, pilih booth dan harinya, terus cari barisnya dari jam dan jumlahnya.
2. Klik **Validate** (ikon kaca pembesar di **Actions**) kalau kamu belum yakin uangnya masuk. Tombol ini nanya ke gateway kamu soal pembayaran itu.
3. Buka **Gallery**, pilih booth dan hari yang sama, terus cari foto dari jam itu.

Jam bayar dan jam foto bisa beda beberapa menit, karena pelanggan bayar dulu baru foto.

## Langkah 2: Coba selamatkan dulu {#step-2-try-to-save-the-sale}

| Masalahnya | Coba ini dulu |
|---|---|
| Fotonya gak tercetak | Di booth: menu operator > **Admin Panel** > **Print history** > **Print again** |
| Pelanggannya sudah pergi | **Gallery**: klik fotonya dan kirim halaman share-nya, atau **Download** dan cetakkan untuk mereka |
| Sudah bayar tapi booth gak mulai | Kasih [voucher](./vouchers.md) gratis untuk sesi baru |
| Kena charge dua kali | Langsung ke Langkah 3 dan refund salah satu pembayarannya |

Kalau pelanggan tetap mau uangnya kembali, lanjut.

## Langkah 3: Refund di payment gateway kamu {#step-3-refund-in-your-payment-gateway}

Login ke dashboard gateway kamu, bukan Pixture. Cek tanggal, jam dan jumlahnya sebelum konfirmasi.

### Stripe {#stripe}

1. Buka **Payments** dan cari pembayarannya.
2. Buka menu **⋯** di baris itu, terus klik **Refund payment**.
3. Biarkan jumlah penuh, atau ketik jumlah yang lebih kecil.
4. Pilih alasannya dan klik **Refund**.

Stripe gak mengembalikan biaya prosesnya, dan uang refund diambil dari saldo Stripe kamu. Refund kartu bisa butuh 5 sampai 10 hari kerja sampai ke pelanggan. Lihat [panduan refund Stripe](https://docs.stripe.com/refunds).

### Midtrans {#midtrans}

1. Di dashboard Midtrans, buka **Transactions** dan cari pembayarannya.
2. Di halaman detailnya, klik tombol refund. Kalau belum aktif, minta Midtrans mengaktifkan refund untuk akun kamu.
3. Isi **Refund Amount** dan **Reason for Refund**, terus klik **Refund**.

Status pembayarannya harus **Settlement**. QRIS punya batas waktu yang tergantung aplikasi pelanggan: sebagian pembayaran QRIS cuma bisa di-refund dalam 7 hari, jadi jangan ditunda. Lihat [panduan refund Midtrans](https://docs.midtrans.com/docs/bagaimana-cara-melakukan-refund-transaksi).

### HitPay {#hitpay}

1. Buka **Transactions** dan klik pembayarannya.
2. Klik **Refund**. Kosongkan jumlahnya untuk refund penuh, atau ketik jumlah yang lebih kecil.
3. Klik **Confirm**.

Saldo HitPay kamu harus cukup untuk refund-nya, dan HitPay gak mengembalikan biayanya. Lihat [panduan refund HitPay](https://docs.hitpayapp.com/payments/refund).

### Razorpay {#razorpay}

1. Buka **Transactions > Payments** dan pilih pembayarannya. Statusnya harus **Captured**.
2. Klik **Issue Full Refund** atau **Issue Partial Refund**, terus konfirmasi.

Lihat [panduan refund Razorpay](https://razorpay.com/docs/payments/refunds/issue).

### DOKU, Xendit dan Kashier {#doku-xendit-and-kashier}

Refund untuk pembayaran QR tergantung bank atau e-wallet pelanggan dan akun kamu, dan gak semua pembayaran bisa di-refund dari dashboard. Hubungi support gateway kamu dengan nomor referensi, tanggal, jam dan jumlah pembayarannya, terus tanya cara refund-nya. Jangan ditunda, karena gateway punya batas waktu.

Kalau gateway kamu gak bisa mengirim uangnya kembali, kamu bisa transfer sendiri ke pelanggan. Simpan bukti transfernya.

### Koin, uang kertas dan tunai {#coins-notes-and-cash}

Di sini gak ada gateway, jadi kembalikan uangnya langsung dan catat.

## Cek Hasilnya {#check-it-worked}

- Pembayarannya sudah berstatus refund di dashboard gateway kamu.
- Kabari pelanggan kalau refund-nya sudah diproses dan berapa lama biasanya sampai di bank atau e-wallet mereka.

:::caution Pixture mungkin masih menghitung penjualannya
Refund di Stripe gak mengubah barisnya di **Transactions**: statusnya tetap **Success** dan tetap masuk **Total Revenue**. Gateway lain juga mungkin gak update sendiri. Catat refund-nya dan kurangi waktu kamu membandingkan sebulan dengan laporan gateway.
:::

## Kalau Ada Masalah {#troubleshooting}

| Masalah | Kenapa | Solusinya |
|---|---|---|
| Pembayarannya gak ketemu di gateway | Salah akun, atau halamannya di mode tes | Cek gateway mana yang dipakai booth-nya, terus cari pakai tanggal dan jumlah |
| Gak ketemu di Transactions | Internet booth putus saat pembayaran | **Sync with payment gateway** untuk hari itu |
| Gak ada tombol refund | Login kamu mungkin gak punya izin, atau metode bayarnya gak bisa di-refund di sana | Tanya pemilik akunnya, terus support gateway kamu |
| Refund-nya pending atau gagal | Saldo gateway kamu kurang | Top up, atau tunggu penjualan baru |
| Beberapa sesi gak tercetak | Printer-nya perlu dicek | Lihat [Printer Problems](../troubleshooting/printer.md) sebelum menerima pembayaran lagi |

## Terkait {#related}

- [Cari Foto atau Pembayaran](./gallery-and-transactions.md)
- [Payment Problems](../troubleshooting/payments.md)
- [Payment Gateway Reference](../guides/payment-gateway-setup.md)
