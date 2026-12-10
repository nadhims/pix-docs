---
sidebar_position: 8.5
title: Pakai Domain Sendiri untuk Link Tamu
description: Pakai alamat kamu sendiri, misalnya photos.yourbrand.com, di QR code, Microsite dan Website lewat add-on Custom domain. Harganya, cara beli, satu record DNS yang perlu ditambah, dan apa yang dilakukan kalau pengecekan gagal.
tags: [tutorials, custom domain, share page, microsite, website, pix-pro, dns]
---

# Pakai Domain Sendiri untuk Link Tamu

Di tutorial ini kamu bikin link tamu diawali alamat kamu sendiri, misalnya **photos.yourbrand.com**, bukan pixture.io. Kamu beli add-on **Custom domain**, tambah satu record di tempat domain kamu dikelola, lalu tekan **Check my domain**. Siapkan sekitar 15 menit, ditambah sampai 30 menit supaya record-nya menyebar.

Yang berubah cuma alamat yang kamu pilih. Situs utama kamu (yourbrand.com) dan email kamu tidak tersentuh.

## Kapan Dipakai {#when-to-use-it}

- **Bisnis event yang jual brand.** Tamu lihat photos.yourbrand.com di QR code dan halaman foto, bukan pixture.io.
- **Studio dengan website sendiri.** Link di HP tamu cocok dengan nama di papan kamu.
- **Booth dengan QR cetak.** QR code di cetakan baru memakai alamat kamu.

Gak perlu kalau kamu cuma mau logo dan warna kamu di halaman: itu gratis. Lihat [Atur Halaman Share](./share-page.md).

## Sebelum Mulai {#before-you-start}

- **Pix Pro.** Custom domain adalah add-on untuk akun Pix Pro.
- **Domain yang sudah kamu punya.** Kami gak jual domain. Beli dulu di GoDaddy, Namecheap, Cloudflare, Squarespace atau perusahaan lain.
- **Akses ke tempat domain dikelola** (pengaturan DNS-nya), atau orang yang punya aksesnya. Kartunya bisa kirim langkah-langkahnya ke dia.
- **Harga:** Rp 650.000 per bulan atau Rp 5.400.000 per tahun ($29.99 per bulan atau $249.99 per tahun). Masuk ke tagihan Pix Pro kamu.

## Persiapan {#prepare}

- **Pilih alamatnya.** Satu kata di depan domain kamu, misalnya photos, snap atau booth. Harus ada kata di depannya: yourbrand.com saja tidak bisa.
- **Pastikan kata itu masih bebas.** Kalau domain kamu sudah punya record dengan kata itu, pilih kata lain atau hapus record lamanya.

## Langkah 1: Beli add-on {#step-1-buy-the-add-on}

1. Klik **Settings** di sidebar, lalu **Custom domain** (di bawah **Advanced**).
2. Baca kartu penawarannya. Isinya harga dan tombolnya.
   - **Akun Rupiah (DOKU):** klik **Use your domain**. Checkout terbuka untuk sisa periode kamu sekarang, lalu add-on diperpanjang bersama tagihan Pix Pro kamu.
   - **Akun kartu:** tombolnya bertuliskan **Contact us**. Kirim pesan ke kami (Lucy). Kami kirim link pembayaran dan menyalakan add-on setelah kamu bayar.
   - **Akun yang bayar pakai invoice** juga melihat **Contact us**: tim kami menambahkannya ke invoice kamu.

![Halaman Custom domain dengan kartu penawaran, harga dan tombol Use your domain](/img/docs/steps/tutorials-custom-domain--offer.webp)

Kamu bisa menghentikan add-on kapan saja lewat **Stop** di halaman **Computers**. Add-on tetap jalan sampai akhir periode yang sudah kamu bayar.

## Langkah 2: Isi alamat kamu {#step-2-enter-your-address}

1. Kembali ke **Settings > Custom domain**, kartunya sekarang bertuliskan **Choose your address**.
2. Di kotak pertama ketik kata di depannya. Sudah terisi photos.
3. Di kotak kedua ketik domain kamu, misalnya yourbrand.com.
4. Cek baris di bawah kotak (**Your guest links**), lalu klik **Continue**.

![Form alamat dengan snap di kotak pertama dan sebuah domain di kotak kedua](/img/docs/steps/tutorials-custom-domain--enter-address.webp)

## Langkah 3: Tambah satu record CNAME {#step-3-add-one-cname-record}

Kartunya sekarang **Waiting for DNS**. Isinya record yang harus ditambah, dengan tab **GoDaddy**, **Namecheap**, **Cloudflare**, **Squarespace** dan **Other**. Tab perusahaan yang kami temukan untuk domain kamu sudah terbuka.

1. Buka pengaturan DNS di tempat domain kamu dikelola dan tambah record baru.
2. Isi seperti yang tertulis di kartu:
   - **Type:** CNAME
   - **Name:** kata yang kamu pilih, misalnya photos
   - **Value:** target di kartu, bentuknya kode lalu .domains.pixture.io. Tiap akun punya sendiri. Pakai tombol **Copy**.
   - **TTL:** biarkan seperti adanya.
3. Kalau domain kamu di Cloudflare, atur **Proxy status** ke **DNS only** (awan abu-abu), bukan Proxied.
4. Simpan record-nya. Jangan ubah atau hapus record lain.

![Langkah DNS dengan tab Cloudflare terbuka, record CNAME dan tombol Check my domain](/img/docs/steps/tutorials-custom-domain--dns-steps.webp)

Dua tombol membantu kalau domain kamu dikelola orang lain:

- **Send these steps to someone** menyalin record-nya jadi pesan singkat untuk orang web kamu.
- **Copy for an AI assistant** menyalin permintaan lengkap. Tempel ke ChatGPT, Claude atau Gemini, dan dia memandu kamu lewat layar perusahaanmu, selangkah demi selangkah.

<!-- SHOT-NEEDED: dashboard: the Copy for an AI assistant button after clicking, showing "Copied. Paste it into ChatGPT, Claude or Gemini" -->

## Langkah 4: Cek domain kamu {#step-4-check-your-domain}

1. Klik **Check my domain**.
2. Kalau record-nya ketemu, Pixture menerbitkan sertifikat keamanan untuk alamat kamu. Ini bisa makan beberapa menit. Kalau kartu bilang "Almost there", tunggu sebentar lalu klik **Check my domain** lagi.
3. Kalau berhasil, badge berubah dari **Waiting for DNS** jadi **Live**.

Kalau salah, klik **Change** di kartu untuk memilih alamat lain.

## Cek Hasilnya {#check-it-worked}

- Kartu menampilkan alamat kamu dengan badge **Live** dan daftar: **QR codes on new prints**, **Your Microsite**, **Your Website**, dan **Booths switch over the next time they restart**.
- Klik ikon buka di kartu. Alamat kamu membuka halaman tamu.
- Jalankan sesi tes di booth. QR code dan halamannya memakai alamat kamu.

![Kartu Custom domain dengan badge Live dan tanggal perpanjangan](/img/docs/steps/tutorials-custom-domain--live.webp)

## Tips {#tips}

- **Booth pindah saat restart.** Tutup dan buka lagi aplikasi Pixture Photobooth di tiap booth supaya langsung pindah. Link pixture.io yang lama tetap jalan.
- **Selesaikan dalam 7 hari.** Alamat yang belum terverifikasi setelah 7 hari dihapus. Isi lagi dan lanjutkan.
- **Satu alamat, satu akun.** Alamat yang sudah diverifikasi akun lain gak bisa dipakai.
- **Ganti domain:** klik **Use another domain** di kartu Live. Domain yang sekarang dihapus, jadi cetak ulang QR code yang memakainya.
- **Perpanjangan:** kartu menampilkan tanggal perpanjangan, dan **Manage in Billing** membuka tagihan kamu.

## Kalau Ada Masalah {#troubleshooting}

| Masalah | Penyebab | Solusi |
|---|---|---|
| "We can't see the record yet." | Record belum menyebar, disimpan di perusahaan yang salah, atau Name salah ketik | Tunggu sampai 30 menit. Cek record ada di tempat name server domain kamu, dan Name cuma kata di depannya |
| "The record points somewhere else." | Value bukan target di kartu | Salin Value lagi pakai **Copy** |
| Gak pernah berhasil di Cloudflare | Record-nya Proxied (awan oranye) | Atur **Proxy status** ke **DNS only** (awan abu-abu) |
| "Use a word in front of your domain" | Kamu mengisi domain polos, seperti yourbrand.com | Isi satu kata di kotak pertama, misalnya photos |
| Sudah ada record lama untuk kata yang sama | Record yang bentrok (record A atau CNAME lain) | Hapus atau ubah record untuk kata itu supaya cuma CNAME baru yang tersisa |
| "Almost there: the security certificate is still being issued" | Sertifikat butuh beberapa menit | Tunggu, lalu klik **Check my domain** lagi |
| "We couldn't issue the security certificate" | Permintaan sertifikat gagal | Klik **Change**, hapus alamatnya dan tambahkan lagi |
| Tombolnya **Contact us** | Akun kartu dan invoice gak bisa beli online | Kirim pesan ke kami (Lucy). Kami kirim link pembayaran dan menyalakannya |
| Kartu bertuliskan **Paused** | Add-on berakhir atau gak diperpanjang | Klik **Renew**. Lihat di bawah |

Kalau add-on berakhir, kartu menampilkan **Paused**. Link di domain kamu mengarahkan tamu ke halaman yang sama di pixture.io, jadi QR code yang sudah tercetak tetap jalan. Ini berlaku 60 hari; setelah itu domain dihapus dan kamu menambahkannya lagi. Klik **Renew** untuk menyalakannya kembali.

## Terkait {#related}

- [Atur Halaman Share](./share-page.md)
- [Publikasikan Website Kamu](./publish-your-website.md)
- [Custom domain di Settings](../dashboard/settings.md#own-domain)
- [Paket dan harga](../pricing/plans.md)
