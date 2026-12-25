---
sidebar_position: 7
title: Atur Harga, Paket dan Cetak Tambahan
description: Di Products, atur harga sesi di satu booth, jual paket Double dan Group serta sesi tambahan, pasang harga cetak tambahan, harga per mode, dan pajak serta biaya, dengan preview yang nunjukin apa yang dilihat pelanggan.
tags: [tutorials, payments, pricing, packages, tax]
---

# Atur Harga, Paket dan Cetak Tambahan

Di tutorial ini kamu atur harga sesi booth, tambah paket untuk pasangan dan rombongan, jual cetak tambahan setelah foto, dan tambah pajak serta biaya, sementara preview nunjukin layar payment booth persis seperti yang dilihat pelanggan. Butuh sekitar 15 menit per booth.

## Kapan Dipakai {#when-to-use-it}

- **Booth self-service di mall.** Satu harga yang jelas per sesi, plus paket **Double** dan **Group** biar teman-teman yang datang bareng belanja lebih banyak sekaligus.
- **Studio multi-booth.** Setiap booth punya harga sendiri di **Products**, jadi booth bertema bisa lebih mahal dari booth biasa. Grup Multi-Booth punya harga sendiri di halaman grupnya, berlaku untuk semua booth di grup.
- **Photobox pop-up di festival.** Jual **Extra prints** di layar Sharing: pelanggan yang suka hasilnya bayar cetak tambahan buat temannya, saat itu juga.
- **Bisnis yang wajib nampilin pajak.** Isi tarif dan label pajak, lalu pilih apakah pajaknya ditambahkan atau sudah termasuk di harga.

Gak perlu untuk event yang dibayar flat oleh klien: matikan **Payment on this booth** (atau jalankan booth di Event yang gratis untuk tamu) dan gak ada yang lihat harga.

## Sebelum Mulai {#before-you-start}

- **Pix Pro di komputer booth.** Di Pix Starter, booth gak pernah nampilin layar Payment, jadi harga gak dipakai.
- **Payment gateway yang tersambung dan Active**, yang bisa narik mata uang booth. Lihat [Bikin Payment Gateway](./create-a-payment-gateway.md).
- **Mata uang booth sudah diatur** di tab **Settings** sebelum kamu isi harga.
- Akses owner atau admin di dashboard.

## Persiapan {#prepare}

- **Hitung harga paket duluan.** Paket harus lebih murah per sesi daripada beli satuan, kalau gak gak ada yang milih. Contoh di Indonesia: Single Rp 35.000, Double Rp 60.000 (Rp 30.000 per sesi), Group isi 4 Rp 100.000 (Rp 25.000 per sesi).
- **Hitung cetakan sebagai lembar kertas.** Printer ngitung lembar. Satu lembar 4x6 yang dipotong jadi dua strip 2x6 itu satu lembar buat printer dan dua cetakan buat pelanggan. Atur **Print format** ke **2 inch cut** dan booth nampilin 2 cetakan per lembar; angka yang kamu ketik tetap jumlah lembar.
- **Tahu modal kertas kamu** sebelum ngasih harga **Extra prints**: satu cetakan tambahan itu satu lembar lagi, jadi harganya harus nutup kertas dan masih ada untung.
- **Pakai kotak koin atau card reader pulsa?** Setiap harga harus kelipatan nilai satu pulsa (lihat [Terima Bayaran Kartu, Koin dan Tunai](./connect-a-coin-or-card-reader.md)), dan reader harga tetap gak bisa narik paket.

## Langkah 1: Buka Harga Booth {#step-1-open-the-booths-prices}

1. Klik **Products** di sidebar. Tab **Prices** nampilin satu kartu untuk tiap barang yang kamu jual. Mau ganti satu harga di banyak booth? Klik kartunya; lihat [Prices](../dashboard/products.md#prices).
2. Pilih booth-nya di menu **Booth** di atas kartu. Sisi kiri adalah preview langsung layar payment booth; sisi kanan berisi **Packages** dan **Extras**.

![Halaman Products, tab Prices: menu Booth, lalu satu kartu per produk dengan harganya](/img/docs/products-cards.webp)

## Langkah 2: Atur Harga dan Paket {#step-2-set-the-price-and-the-packages}

1. **Payment on this booth**: nyala. Kalau mati, setiap sesi gratis dan booth melewati layar Payment; harga kamu tetap disimpan.
2. **Print format**: **Standard, 1 per sheet**, **2 inch cut, 2 per sheet** atau **Triple strip, 3 per sheet**. Ini cuma ngubah jumlah cetakan yang dibaca pelanggan; proses cetaknya sendiri sama.
3. **Single**: isi **Price**-nya, harga satu sesi. Harus lebih dari 0. **Prints** adalah berapa lembar yang dicetak sesi Single, 1 sampai 20; biarkan di **Default** untuk pakai jumlah copy default printer. Single selalu nyala.
4. **Double**: nyalakan dan isi harga untuk 2 sesi penuh. **Prints**-nya adalah total untuk seluruh paket, minimal satu per sesi.
5. **Group**: nyalakan untuk 4 sesi penuh. **Prints**-nya sama caranya.
6. **Extra session**: nyalakan untuk nampilin tombol **+**, jadi pelanggan bisa nambah sesi dengan harga ini per sesi.
   Mau ganti nama paket? Ketik langsung di namanya, misalnya "Duo". Mau ganti jumlah sesinya? Ubah **Sessions**: Double 2 sampai 5, Group 3 sampai 10. Keduanya butuh aplikasi booth 1.2.81 atau lebih baru; lihat [Ganti nama paket](../dashboard/booth-pricing.md#rename-a-package-or-change-its-sessions).
7. Klik **Save changes**.

![Halaman Products dengan satu booth dipilih: preview booth, Payment on this booth, Packages dan Extras](/img/docs/products-booth.webp)

Kolom **Sessions** nampilin berapa ronde foto yang didapat tiap paket; arahkan kursor ke ikon info di sebelahnya untuk pengingat. Di bawah tabel, **Card reader booth? Check it can charge different amounts.** ngingetin bahwa paket butuh reader yang bisa narik nominal berubah-ubah. Itu cuma berlaku untuk kotak koin dan card reader pulsa; QR dan Stripe bisa narik nominal berapa pun.

## Langkah 3: Harga per Mode (Opsional) {#step-3-price-each-mode-optional}

Kalau desain layar Pix Design booth punya dua mode atau lebih (misalnya Photo dan AI), tabel **Price per mode** muncul di bawah **Packages**.

1. Isi harga **Single** (dan, kalau mode itu jual, **Double** dan **Group**) untuk tiap mode. Beberapa mode cuma **Single only**.
2. Kosongkan kotak untuk pakai harga booth sendiri untuk paket itu.
3. Klik **Save changes**.

![Tabel Price per mode di bawah Packages untuk booth yang desainnya punya empat mode, dengan Save changes ditandai](/img/docs/steps/tutorials-prices-and-packages--price-per-mode.webp)

## Langkah 3b: Harga per Print Type (Opsional) {#step-3b-price-each-print-type-optional}

Kalau template booth bikin dua jenis cetakan atau lebih (misalnya Photo 4R dan Photo strips), kartu **Print types** muncul di bawah **Price per mode**. Satu print type adalah satu jenis cetakan: **Photo 4R** (satu cetakan 4x6), **Photo strips** (dua strip 2x6), **Two halves** dan seterusnya.

1. Nyalakan **On** untuk tiap type dan isi **Price**-nya, misalnya Rp 40.000. Harus lebih dari 0. Double dan Group dihitung otomatis dari rasio harga booth, jadi cuma bisa dibaca.
2. Di **Extra copies**, isi sampai tiga harga untuk copy tambahan ke-1, ke-2 dan ke-3 di tiap sesi, misalnya Rp 15.000, Rp 13.000, Rp 12.000. **Baris terakhir berlaku terus** untuk copy berikutnya. Kalau kosong, copy tambahan pakai harga **Extra prints** booth; kalau dua-duanya kosong, tamu gak bisa nambah copy.
3. Klik **Save changes**.

<!-- SHOT-NEEDED: kartu Print types dengan Photo strips On Rp 40.000 dan harga copy Rp 15.000, Rp 13.000, Rp 12.000 -->

Yang dilihat tamu di booth:

- Dari Start: **Pay with**, **Choose your print**, **How many?**, lalu bayar. Templates cuma nampilin frame untuk cetakan yang dipilih. Urutan ini butuh app 1.2.63 atau lebih baru dengan desain Light atau Dark dan layar booth bawaan di app HP; app lama dan desain Classic nanya **Pay with** paling akhir.
- **Choose your print** dilewati kalau cuma ada satu type. **How many?** dilewati kalau gak ada yang bisa dipilih. Di booth lama, **Pay with** nampilin total yang sama di tile QR.
- Desain **Classic** nanya dua langkah itu di popup di atas layar Payment.
- **AI** tetap pakai harga mode-nya dan gak nanya. **Event** tetap pakai harga event. **Extra prints** di layar Sharing tetap satu harga.

Promo, voucher dan tiket:

- Promo persen atau potongan nominal berlaku untuk seluruh total.
- Promo harga tetap (misalnya "Single Rp 30.000") menurunkan harga paket di tiap type yang lebih mahal. Copy tambahan tetap harga normal.
- Pay 1 get 1 jalan seperti biasa.
- Di app 1.2.63 atau lebih baru (desain Light atau Dark dan layar booth bawaan di app HP), tamu masukin kode di **Pay with**, sebelum pilih cetakan. Voucher gratis = satu Single dari type apa saja yang dipilih tamu, **How many?** dilewati dan gak ada yang dibayar. Voucher persen memotong seluruh total, termasuk paket dan copy. Voucher nominal memotong total sebesar nominalnya. Satu diskon per sesi. Kalau promo otomatis kasih harga lebih baik, promo yang dipakai dan kodenya gak terpakai.
- Di booth lama, voucher dan tiket sesi menutup satu Single dari type yang dipilih tamu. Sisanya dibayar tamu. Tiket yang nilainya lebih kecil dari Single type itu, misalnya tiket harga 4R dipakai untuk strips, bayar selisihnya.

:::note Booth versi lama
Booth di app 1.2.55 atau lebih lama tetap menagih harga booth. Kartu Print types menulisnya di bawah daftar. Update app dari [pixture.io/download](https://pixture.io/download).
:::

## Langkah 4: Jual Cetak Tambahan {#step-4-sell-extra-prints}

1. Di **Extras** di halaman yang sama, nyalakan **Extra prints**.
2. Isi harga per lembar. Klik **Save changes**.

Setelah foto, layar Sharing nampilin tombol **Extra prints**. Pelanggan pilih jumlahnya, bayar pakai QR lewat gateway kamu, dan printer langsung nyetak. Tombolnya cuma muncul selama ada gateway aktif dan pembayaran nyala di booth. Kalau booth juga jual [merchandise](../dashboard/products.md#on-the-booth) di layar ini, extra prints ada di urutan pertama di dalam **Add-ons**, dalam satu pembayaran.

File digital juga bisa dijual, misalnya live photo atau foto satuan, di share page pelanggan. Lihat [Digital Files](../dashboard/products.md#digital-files).

### Dua cetakan dari satu sesi dengan harga sendiri {#two-prints-of-one-session}

**Double** itu dua sesi foto, bukan dua cetakan dari satu sesi. Misalnya satu sesi Rp 35.000, dan dengan cetakan kedua dari foto yang sama totalnya Rp 50.000:

1. Biarkan **Single** di Rp 35.000.
2. Nyalakan **Extra prints** dan isi Rp 15.000, selisihnya.
3. Matikan **Double** kalau kamu gak jual dua sesi.

Pelanggan bayar Rp 35.000, foto, lalu beli cetakan kedua Rp 15.000 di layar Sharing. Mau pelanggan pilih jumlah copy sebelum bayar? Pakai **Extra copies** di [Print types](#step-3b-price-each-print-type-optional), yang muncul kalau template booth punya dua jenis cetakan atau lebih.

Kalau semua sesi harus dapat dua cetakan, isi **Prints** di **Single** jadi 2 dan pasang harga untuk keduanya. Prints dihitung per lembar kertas.

## Langkah 5: Atur Berapa Lama Pelanggan Bisa Bayar {#step-5-set-how-long-customers-have-to-pay}

1. Buka tab **Payment** booth: **Booths**, **Configure** di booth-nya, lalu **Payment**.
2. Di **Checkout**, atur **Time to pay**, 30 sampai 1800 detik: berapa lama booth nunggu sesi yang belum dibayar sebelum membatalkannya. 300 detik (5 menit) cocok untuk kebanyakan pembayaran QR.

![Tab Payment booth dengan Payment on this booth, daftar Prices, Checkout dan Sell online](/img/docs/booth-payment-tab.webp)

## Langkah 6: Tambah Pajak dan Biaya (Opsional) {#step-6-add-tax-and-fees-optional}

Masih di **Checkout** pada tab Payment:

1. **Tax**: tarif dalam persen (0 sampai 100) dan label yang dilihat pelanggan di baris pajak, maksimal 20 karakter. Kosongkan tarif kalau gak ada pajak.
2. Pilih **On top** (pajak ditambahkan ke harga) atau **Included** (barisnya tampil sebagai incl.).
3. **+ Add fee** untuk biaya layanan: nama, **Amount** atau **% of subtotal**, dan nilainya. Maksimal 5 biaya; masing-masing tampil sebagai baris sendiri, dan biaya ikut kena pajak bareng subtotal. Klik **Save changes**.

## Cek Hasilnya {#check-it-worked}

- Di Products, preview di kiri nampilin kartu paket kamu dan totalnya.
- Save bar bertuliskan **All changes saved**.
- Mulai sesi di booth: layar Payment nampilin kartu dan total yang sama. Booth baca harga di awal setiap sesi, jadi pelanggan berikutnya sudah lihat perubahannya.

## Tips {#tips}

- **Tiga pilihan sudah cukup.** Single, Double dan Group, atau Single plus Extra session. Kartu yang kebanyakan bikin pelanggan lama mikir di booth.
- **Jadikan harga Group sebagai patokan.** Kartu Group dengan harga per sesi lebih murah bikin Double kelihatan seperti pilihan yang masuk akal.
- **Diskon itu Promo, bukan harga.** Untuk happy hour atau minggu pembukaan, biarkan harga ini dan tambah promo di **Marketing Studio > Promo** (lihat [Jalankan Promo](./run-a-promo.md)).
- **Gratis sehari?** Matikan **Payment on this booth** lalu nyalakan lagi nanti; harga kamu tetap tersimpan.
- **Harga sama di banyak booth?** Masukkan ke grup Multi-Booth dan atur sekali di tab **Cashier** grupnya.

## Kalau Ada Masalah {#troubleshooting}

| Masalah | Kenapa | Solusinya |
|---|---|---|
| "Enter a price, or switch payment off above." | Harga sesi 0 atau kosong | Isi harga di atas 0, atau matikan **Payment on this booth** untuk sesi gratis |
| "A price must be more than 0. Leave it empty to use the booth's price." | Ada kotak di **Price per mode** yang isinya 0 | Kosongkan kotaknya, atau isi harga beneran |
| Banner kuning bilang "This booth is in MYR but has no MYR price yet" (atau mata uang lain) dan sesi jalan gratis | Mata uang booth beda dari mata uang akun, dan harga level akun gak ikut berlaku | Isi harga booth ini di **Products** dalam mata uangnya sendiri |
| Booth nyetak dua kali lipat lembar dari yang diharapkan | **Prints** diisi jumlah cetakan, bukan lembar, dengan **2 inch cut** | Isi dalam lembar (1 lembar = 2 strip) |
| Gak ada tombol **Extra prints** di layar Sharing | **Extra prints** mati, pembayaran booth mati, gak ada gateway aktif, atau booth jual produk dan extra prints ada di dalam **Add-ons** | Nyalakan semuanya, dan aktifkan gateway. Kalau ada produk yang dijual, cek di dalam **Add-ons** |
| Paket muncul di booth tapi kotak koin cuma narik harga single | Reader pulsa dan keystroke biasanya harga tetap | Matikan paket di booth itu, atau pakai reader yang bisa narik nominal berubah-ubah |
| "Couldn't save changes. Check your connection and try again." | Penyimpanan gak sampai ke Pixture | Cek koneksi dan klik **Retry** |

## Terkait {#related}

- [Terima Pembayaran di Booth](./accept-payments.md)
- [Jalankan Promo](./run-a-promo.md)
- [Jual Sesi Online](./sell-sessions-online.md)
- [Terima Bayaran Kartu, Koin dan Tunai](./connect-a-coin-or-card-reader.md)
- [Products](../dashboard/products.md)
- [Booth Prices and Payment reference](../dashboard/booth-pricing.md)
