---
sidebar_position: 9
title: Jual dan Bagikan Voucher
description: Bikin kode voucher yang membayar satu sesi foto di booth, sebagai tiket sesi yang kamu jual tunai atau di muka, atau sebagai staff pass untuk tes gratis dan tamu VIP, satu per satu atau sekaligus banyak.
tags: [tutorials, payments, vouchers, cash, staff]
---

# Jual dan Bagikan Voucher

Di tutorial ini kamu bikin kode voucher yang membayar satu sesi di booth: staff pass untuk tes kamu sendiri, dan satu batch tiket sesi untuk dijual tunai. Lalu kamu pakai satu kode di booth, bagikan sisanya, dan rapikan daftarnya. Butuh sekitar 15 menit.

Voucher adalah kode yang diketik pelanggan di layar Payment booth sebagai ganti bayar di situ. Pixture punya dua jenis:

- **Tiket sesi** (**Session ticket**): sesi yang sudah dibayar ke kamu, di kasir atau di muka. Kasih harga, dan harganya tercatat sebagai pendapatan waktu dipakai.
- **Staff pass**: sesi gratis yang bukan penjualan. Untuk tes kamu, crew kamu, tamu VIP, atau komplain yang mau kamu tebus.

Diskon bukan voucher: potongan persen atau nominal itu promo, dibuat di **Marketing Studio** (lihat [Jalankan Promo](./run-a-promo.md)).

## Kapan Dipakai {#when-to-use-it}

- **Booth dengan orang di kasir.** Kasir terima tunai, kasih kode tiket, dan penjualannya tetap tercatat di **Transactions** dengan nilainya.
- **Studio multi-booth.** Jual tiket di satu kasir; pelanggan pakai di booth mana pun yang kosong.
- **Event atau aktivasi brand.** Cetak 200 kode tiket di kartu untuk dibagikan klien, masing-masing berlaku satu sesi di booth kamu.
- **Tes dan crew.** Staff pass bikin kamu atau crew bisa jalanin sesi lengkap di booth berbayar tanpa bayar ke diri sendiri.

Mau pelanggan bayar online di HP dan dapat kode sendiri? Pakai [Jual Sesi Online](./sell-sessions-online.md).

## Sebelum Mulai {#before-you-start}

- **Pix Pro di komputer booth, dengan pembayaran nyala.** Kode diketik di layar Payment, jadi booth Pix Starter, atau booth dengan **Payment on this booth** mati, gak pernah minta kode.
- **Voucher** nyala di **Payment Methods** pada halaman **Payment** desain booth di UI Editor. Di desain default sudah nyala.
- **Internet di booth.** Booth ngecek kode ini ke Pixture waktu diketik.
- Akses owner atau admin (atau role yang boleh mengelola voucher).

## Persiapan {#prepare}

- **Tentukan nilai tiket.** Pakai harga sesi booth tujuannya, biar pendapatan di **Transactions** sama dengan uang tunai di laci.
- **Kasih nama batch yang gampang dicari**: tempat dan bulan ("City Mall tunai, November"), atau klien dan event-nya.
- **Pilih tanggal berakhir.** Kode untuk satu hari atau satu event sebaiknya kedaluwarsa di akhirnya, biar kode yang ketemu berminggu-minggu kemudian gak bisa dipakai.
- **Rencanakan cara kode sampai ke orang.** Kode batch panjangnya 6 karakter; export lalu cetak di kartu, struk atau stiker.

## Langkah 1: Buka Vouchers {#step-1-open-vouchers}

1. Klik **Vouchers** di sidebar.
2. Tab-tabnya mengelompokkan kode kamu: **All**, **Made by you**, **Sold online**, **Staff passes** dan **Batches**. **From promos** muncul kalau ada promo yang punya kode.
3. Klik **+ Create**.
4. **One code** bikin satu kode yang kamu ketik sendiri.
5. **A batch of codes** bikin banyak kode acak sekaligus.

![Halaman Vouchers dengan Vouchers di sidebar, tab-tab, + Create, One code dan A batch of codes ditandai](/img/docs/steps/tutorials-vouchers--create-menu.webp)

## Langkah 2: Bikin Staff Pass {#step-2-make-a-staff-pass}

1. Klik **+ Create > One code** dan ketik **Code** yang gampang diingat (maksimal 50 karakter, misalnya STAFFTEST).
2. Di **What is it?**, pilih **Staff pass**. Atur **Times it works** (1 artinya sekali pakai; 30 artinya 30 sesi, untuk satu tim crew). Pilih booth di **Works at** atau biarkan **All booths**, dan isi tanggal **Works until** kalau perlu.
3. Klik **Create code**.

![Jendela New code dengan kodenya, Staff pass dan Create code ditandai](/img/docs/steps/tutorials-vouchers--create-single.webp)

Staff pass gak pernah dihitung sebagai pendapatan, jadi penjualan kamu gak kelihatan lebih besar dari aslinya.

## Langkah 3: Jual Tiket Sesi dalam Batch {#step-3-sell-session-tickets-in-a-batch}

1. Klik **+ Create > A batch of codes** dan ketik **Name**.
2. Atur **How many codes** (maksimal 1000; masing-masing kode acak 6 karakter), dan pilih **Session ticket** di **What is it?**.
3. Isi **Price paid per code**: harga yang dibayar pelanggan untuk satu sesi. Harganya dihitung sebagai pendapatan waktu kode dipakai.
4. Biarkan **Times each code works** di 1, pilih booth di **Works at** kalau tiketnya untuk satu booth, atur **Works until** kalau ada tanggal berakhirnya, lalu klik **Make codes**.

![Jendela A batch of codes dengan Name, How many codes, Price paid per code dan Make codes ditandai](/img/docs/steps/tutorials-vouchers--create-batch.webp)

Batch-nya muncul di tab **Batches**.

## Langkah 4: Bagikan Kodenya {#step-4-hand-out-the-codes}

1. Buka tab **Batches** dan klik nama batch-nya. Halamannya nampilin setiap kode dengan **Status**, **Redemptions** dan **Last Redeemed**.
2. Klik **Export CSV** untuk download kodenya, lalu cetak di kartu atau kasih file-nya ke tukang cetak.

![Halaman batch voucher dengan daftar kode dan Export CSV ditandai](/img/docs/steps/tutorials-vouchers--batch-codes.webp)

## Langkah 5: Pakai Kode di Booth {#step-5-use-a-code-at-the-booth}

1. Pelanggan mulai sesi. Di layar Payment mereka tap tombol voucher (**Use Voucher** di desain default) dan ketik kodenya.
2. Booth ngecek kode ke Pixture. Kode yang valid membayar satu sesi Single dan sesi lanjut ke template, tanpa tagihan.
   - Di app 1.2.63 atau lebih baru dengan desain Light atau Dark dan layar booth bawaan di app HP, tamu ngetik kode di **Pay with**, paling awal.
   - Kode baru terpakai saat tamu bayar.
   - Voucher gratis = satu Single dari type apa saja yang dipilih tamu.
   - Voucher persen memotong seluruh total. Voucher nominal memotong total sebesar nominalnya.
   - Harga tampil "CODE applied, -10%" dengan harga normal dicoret.
   - Kalau promo otomatis kasih harga lebih baik, promo yang dipakai dan kodenya gak terpakai. Pay with nulis "CODE: a better price applies".
   - Sisanya dibayar pakai metode yang dipilih di **Pay with**. Setelah kode diskon, jendela kode langsung nampilin **Pay the rest with:** dan tombol bayarnya. Sekali tap langsung ke **Choose your print**.
3. Kode yang gak bisa dipakai nampilin alasannya: "This voucher has expired.", "This voucher has been fully redeemed.", "This voucher is not valid for this booth." atau "This voucher is no longer active."

![Jendela voucher dengan kode yang sudah diketik dan Apply Voucher ditandai](/img/docs/steps/tutorials-vouchers--voucher-entry.webp)

## Langkah 6: Rapikan Daftarnya {#step-6-keep-the-list-tidy}

Buka menu **...** di ujung baris kodenya.

- **Turn off** bikin kode gak bisa dipakai (kartu hilang, crew yang sudah keluar). **Turn on** nyalakan lagi.
- **Add uses** ngasih kode yang sudah habis tambahan pemakaian, dan tanggal berakhir baru kalau perlu. Di kode yang sudah kedaluwarsa namanya **Extend**.
- **Delete** menghapus kode. Untuk menghapus seluruh batch, pakai ikon tempat sampah di tab **Batches**.

## Langkah 7: Jual Tiket Online (Opsional) {#step-7-sell-tickets-online-optional}

1. Klik **Share links** di atas halaman Vouchers.
2. Di sebelah **Online shop**, klik **Copy**.

Pelanggan buka di HP, pilih booth dan paket, bayar lewat gateway kamu, dan dapat kode yang diterima booth walaupun lagi offline. Setup lengkapnya di [Jual Sesi Online](./sell-sessions-online.md).

![Halaman Vouchers dengan Share links dan Copy di sebelah Online shop ditandai](/img/docs/steps/tutorials-vouchers--online-shop-link.webp)

## Cek Hasilnya {#check-it-worked}

- Kodenya muncul di tab **Made by you** atau **Staff passes** (kode batch di **Batches**).
- Diketik di booth, kodenya memulai sesi tanpa pembayaran.
- Jumlah pemakaiannya naik, dan tiket sesi yang punya harga muncul di **Transactions** dengan nominal itu.

## Tips {#tips}

- **Simpan satu staff pass untuk kamu sendiri** dengan banyak pemakaian dan tanpa kedaluwarsa, dibatasi ke booth tes kamu. Ini cara tercepat ngecek booth setelah ada perubahan.
- **Satu batch per tempat dan per bulan.** Daftar yang di-export jadi cocok dengan buku kas, dan batch yang kedaluwarsa gampang dihapus.
- **Batasi tiket ke satu booth** kalau harga booth beda-beda, biar tiket murah gak dipakai di booth yang mahal.
- **Isi harga dalam mata uang booth.** Kode yang punya harga cuma berlaku di booth dengan mata uang yang sama.
- **Hindari huruf yang mirip di kode yang kamu ketik sendiri** (I dan 1, O dan 0), biar pelanggan langsung benar ngetiknya.

## Kalau Ada Masalah {#troubleshooting}

| Masalah | Kenapa | Solusinya |
|---|---|---|
| Booth gak pernah minta kode | Booth jalan gratis (pembayaran mati atau Pix Starter), atau **Voucher** mati di Payment Screen desainnya | Nyalakan pembayaran dan nyalakan **Voucher** di **Payment Methods** di UI Editor |
| "This voucher is not valid for this booth." | Kodenya dibatasi ke booth lain (atau grup Multi-Booth lain) | Bikin kode untuk booth ini, atau untuk **All booths** |
| "This voucher has been fully redeemed." | Pemakaiannya sudah habis | **Add uses**, atau bikin yang baru |
| "This voucher has expired." | Tanggal **Works until** sudah lewat (dalam zona waktu bisnis kamu) | **Extend** dengan **New end date** |
| "This voucher is in IDR and cannot be used at this booth." (atau mata uang lain) | Harga kodenya dalam mata uang yang beda dari booth | Bikin kode dengan harga dalam mata uang booth |
| "Failed to validate voucher. Please try again." | Booth offline; kode dari halaman Vouchers dicek online | Online-kan booth lagi; untuk jualan offline pakai kode dari toko online |
| Gak ada pilihan diskon di **New code** | Diskon itu promo | Bikin di **Marketing Studio > Promo** |

## Terkait {#related}

- [Jual Sesi Online](./sell-sessions-online.md)
- [Jalankan Promo](./run-a-promo.md)
- [Terima Bayaran Kartu, Koin dan Tunai](./connect-a-coin-or-card-reader.md) (Setup D, tunai di kasir)
- [Terima Pembayaran di Booth](./accept-payments.md)
- [Vouchers reference](../dashboard/vouchers.md)
