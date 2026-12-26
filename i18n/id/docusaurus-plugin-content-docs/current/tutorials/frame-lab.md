---
sidebar_position: 11
title: Biarkan Pelanggan Desain Frame Sendiri (Frame Lab)
description: Nyalakan Frame Lab di Pix Design, bagikan link pelanggan, dan ikuti pelanggan dari mendesain frame di HP sampai bayar, dapat voucher dan memakainya di booth.
tags: [tutorials, frame-lab, pix-design, vouchers]
---

# Biarkan Pelanggan Desain Frame Sendiri (Frame Lab)

Di tutorial ini kamu nyalakan Frame Lab untuk satu booth, atur harganya, bagikan link pelanggan, lalu ikuti pelanggan dari mendesain frame di HP sampai bayar, dapat kode voucher dan memakainya di booth. Siapkan sekitar 20 menit. Frame Lab butuh Pix Pro atau Event Pass di komputer booth.

Frame Lab adalah halaman yang dibuka pelanggan di HP. Mereka bikin frame di studio kecil (tata letak, latar, stiker, teks dan gambar tangan) atau upload PNG siap cetak, bayar, lalu dapat kode voucher sekali pakai. Di booth mereka ketik kodenya di layar Payment, booth memuat frame mereka sebagai satu-satunya template, dan sesinya dicetak dan dibagikan dengan desain mereka sendiri.

## Kapan Dipakai {#when-to-use-it}

- **Booth self-service dekat sekolah, kampus atau kantor.** Geng teman, satu kelas atau satu tim mau strip dengan nama dan warna mereka sendiri. Mereka desain di jalan dan bayar sebelum sampai.
- **Ulang tahun, pernikahan kecil dan acara komunitas di booth mall.** Tuan rumah desain satu frame dan bagikan, jadi setiap tamu yang mampir nyetak dengan desain yang sama.
- **Brand dan usaha kecil.** Toko atau kafe upload PNG jadi dengan logonya dan pakai booth kamu untuk promosi, tanpa kamu harus desain apa-apa.
- **Pemasukan tambahan di hari sepi.** Frame custom laku dengan harga lebih tinggi dari sesi biasa.

Bukan untuk event penuh di mana kamu yang desain template untuk klien: bikin sendiri di **Pix Design** dan pasang ke booth (lihat [Desain Template Cetak](./design-a-print-template.md)).

## Sebelum Mulai {#before-you-start}

- Pix Pro atau Event Pass di komputer booth. Di Pix Starter, switch-nya terkunci dengan badge **Pix Pro**.
- Payment gateway yang tersambung dan **Active** di **Settings > Payment Gateway**. Frame Lab menagih pelanggan lewat pembayaran QR dari gateway kamu (QRIS di Indonesia), dan gateway harus bisa narik mata uang booth. Dengan Stripe, QR-nya membuka halaman bayar Stripe tempat pelanggan bayar pakai kartu atau wallet di HP. Lihat [Terima Pembayaran di Booth](./accept-payments.md).
- Minimal satu template cetak terpasang di booth. Frame pelanggan dibuat dengan ukuran cetak dan kertas template itu.
- Harga sesi di booth dan **Payment on this booth** nyala. Voucher dipakai di layar Payment booth, jadi booth yang jalan gratis gak bisa nerima voucher ini.

## Persiapan {#prepare}

- **Pasang template dengan kertas yang kamu mau buat pelanggan.** Booth strip 2x6 dapat frame 2x6, booth 4x6 dapat 4x6, dan booth dengan kertas perforasi atau 2-inch cut dapat frame yang dibuat khusus untuk kertas itu (lihat [Langkah 2](#step-2-check-the-paper-and-add-studio-assets)).
- **Kasih tahu pelanggan yang upload desain sendiri cara bikinnya**, di papan info atau postingan media sosial kamu:
  - **PNG** dengan ukuran cetak booth (drop zone nampilin ukurannya), maksimal 15 MB.
  - Area foto bisa **transparan** (dihapus, jadi PNG tembus pandang di situ) atau diisi **satu warna solid yang mencolok** yang gak dipakai di bagian lain desain, misalnya hijau terang. Warna solid bisa diubah jadi area foto cukup dengan sekali tap **Pick color** dan **Same color**.
  - Kasih jarak sedikit antara teks atau logo dan area foto, supaya foto gak pernah menutupinya.
- **Siapkan beberapa tekstur dan stiker** dengan gaya brand kamu untuk studio (Langkah 2): frame buatan pelanggan jadi tetap kelihatan khas kamu.
- **Pasang harga di atas sesi biasa**, karena pelanggan dapat frame milik mereka sendiri: misalnya Rp 50.000 kalau sesi biasa Rp 35.000.

## Langkah 1: Nyalakan Frame Lab dan Atur Harganya {#step-1-switch-frame-lab-on-and-set-the-price}

1. Buka **Pix Design** dan klik kartu **Frame Lab**.
2. Klik tab **Selling**.
3. Klik **Choose booths**, centang booth yang jualan frame, lalu klik **Save**. Booth yang belum bisa jualan terkunci dengan alasannya: **No template** atau **Needs Pix Pro or an Event Pass**.
4. Isi **Price** yang dibayar pelanggan per frame, dalam mata uang booth.
5. Pilih berapa lama frame bisa dipakai setelah dibayar di **Frame works for**: dari **6 hours** sampai **7 days**.
6. Mau harga lain di beberapa booth, misalnya cabang mall? Klik **+ Another price for some booths**, centang booth-booth itu dan isi harganya.

Semua perubahan tersimpan sendiri. Tag di sebelah judul lalu nampilin, misalnya, **On at 3 of 21 booths**.

![Tab Selling Frame Lab: switch Frame Lab dengan Choose booths, Price dan Frame works for](/img/docs/framelab-page-selling.webp)

**Marketing Studio > Frame Lab** membuka tab yang sama ini, dan halaman setiap booth tetap punya setelan **Frame Lab** sendiri di grid properti, dengan **Open Frame Lab** untuk pindah ke sini.

## Langkah 2: Cek Kertasnya dan Tambah Aset Studio {#step-2-check-the-paper-and-add-studio-assets}

Klik tab **Studio**. **Paper** nampilin kertas yang dipakai booth kamu, misalnya **4x6 · Photo paper** atau **4x6 · Perforated**. Kertasnya diambil dari template yang terpasang di tiap booth, dan studionya otomatis ngikutin:

- **Kertas perforasi.** Pelanggan lihat garis sobek di layar (garisnya gak ikut dicetak). Semua template sudah menghindari garis itu. Foto, stiker atau teks yang digeser melewati garis nampilin "Ini melewati garis sobek", lalu pindah sendiri ke satu sisi waktu dilepas. Cuma gambar tangan yang masih bisa melewati garis.
- **4x6 dengan 2-inch cut.** Pelanggan desain satu strip 2x6. Booth nyetak strip itu dua kali di satu lembar, lalu printer memotongnya jadi dua strip.
- **Kertas foto 4x6 biasa.** Frame 4x6 penuh. Kalau printer booth bisa motong strip 2 inci, nyalakan **Guests can pick 2-inch cut**: pelanggan lalu bisa pilih **Satu 4x6** atau **Dua strip**.
- **Ukuran lain.** Studio gak tersedia; pelanggan upload desain jadi.

**Cek baris Perforated paper.** Pixture menyalakannya sendiri untuk booth yang punya template 4x6 dengan jenis media **Perforated**. Kalau booth pakai kertas perforasi tapi gak ada template yang ditandai begitu, klik **Choose booths**, centang booth-nya, lalu klik **Save**. Hapus centang booth yang nyetak di kertas foto biasa.

![Tab Studio Frame Lab: Paper, Perforated paper dengan Choose booths, Guests can pick 2-inch cut, Backgrounds dan Graphics](/img/docs/framelab-page-studio.webp)

Di **Backgrounds** dan **Graphics**, klik **+** untuk nambah tekstur dan stiker kamu sendiri (PNG, JPG atau WebP, maksimal 5 MB per file, maksimal 60 per akun). Background muncul sebagai pola di studio; graphics muncul sebagai stiker yang bisa ditaruh, diubah ukurannya dan diputar pelanggan. Aset ini dipakai bareng semua booth.

## Langkah 3: Atur Layar Pembuka dan Bagikan Link-nya {#step-3-set-the-start-screen-and-share-the-link}

1. Klik tab **Home**. Pilih **Picture** (**Lucy**, **Logo**, **Yours** atau **None**), **Layout**, dan ganti **Words** kalau mau. Biarkan kosong untuk tetap pakai "Make your own frame" dan "Start Crafting". Warnanya ngikutin Website atau Brand kamu.
2. Opsional: tambah **Upload page banner**, yang tampil di atas halaman untuk pelanggan yang upload desain sendiri.
3. Di atas halaman, klik **Copy link** atau **QR code**. Satu link untuk seluruh akun, `pixture.io/m/handle-kamu`. Kalau lebih dari satu booth jualan frame, halamannya nanya dulu ke pelanggan "Kamu lagi di booth mana?".
4. Buka link-nya di HP kamu sendiri untuk tes, lalu cetak QR-nya untuk booth.

![Tab Home Frame Lab: Picture, Layout, Words dan upload page banner, dengan preview HP](/img/docs/framelab-page-home.webp)

Pelanggan juga nemu link **Frame Lab** di share page setiap sesi foto dari booth yang jualan frame.

## Langkah 4: Yang Dilakukan Pelanggan, Bikin Frame di Studio {#step-4-what-the-customer-does-building-a-frame-in-the-studio}

Halamannya dibuka dengan **Make your own frame** dan tombol **Start Crafting**. Tap tombol itu nanya **How do you want to start?** dengan dua pilihan: **Create new** (studio) atau **Upload your own** (PNG jadi, dibahas di Langkah 5).

<div className="phone-row">
  <figure><img src="/img/docs/framelab-guest-landing.webp" alt="Halaman pembuka Frame Lab di HP: Make your own frame, Start Crafting" /><figcaption>Halaman pembuka untuk booth, dengan pilihan bahasa di kanan atas.</figcaption></figure>
  <figure><img src="/img/docs/framelab-guest-choose.webp" alt="How do you want to start: Create new atau Upload your own" /><figcaption>Start Crafting nanya pelanggan mau mulai dari mana.</figcaption></figure>
</div>

Di studio, pelanggan pakai alat-alat di bagian bawah layar. Tur singkat Lucy menjelaskan alat-alat itu di kali pertama; **How it works** di atas memutarnya lagi.

| Alat | Yang bisa dilakukan pelanggan |
|---|---|
| **Layout** | Mulai dari salah satu dari enam template siap pakai: kertas kotak, langit biru, kotak-kotak pink, langit malam, kertas kraft atau denim. Sekali tap, foto, latar dan stikernya langsung terpasang. Lalu pilih **Satu 4x6** atau **Dua strip** kalau booth-nya ngizinin, tambah atau kurangi foto, dan atur **Outline** foto (**Off**, **Thin**, **Medium** atau **Thick**). Tap foto di preview untuk memilihnya, lalu ubah ukuran atau bentuknya. |
| **Background** | Warna **Paper**, **Texture** (bawaan dan tekstur yang kamu upload) dan **Line** aksen, atau foto sebagai latar. Frame baru belum ada tulisannya: **Add caption** dan **Show date** nambahin tulisan di bawah foto. Tanggalnya otomatis tanggal hari ini. |
| **Add** | **Text**, **Graphic** atau **Image** milik mereka sendiri. **Graphic** punya 71 stiker dalam lima grup (**Love**, **Sparkle**, **Party**, **Cute** dan **Doodles**), plus grafis yang kamu upload. Semuanya bisa digeser, diubah ukurannya dan diputar. |
| **Draw** | Gambar tangan langsung di frame. |

<div className="phone-row">
  <figure><img src="/img/docs/framelab-paper-studio-perforated-layout.webp" alt="Panel Layout di booth kertas perforasi: enam template, langit biru terpilih, dengan garis sobek putus-putus di antara foto" /><figcaption>Enam template buat mulai. Di kertas perforasi, garis sobek tampil di layar.</figcaption></figure>
  <figure><img src="/img/docs/framelab-studio-stickers.webp" alt="Panel Graphic dengan stiker Love: hati, bibir, ceri, pita, liontin, surat cinta, mawar dan kacamata" /><figcaption>Stiker ada di lima grup di bawah Graphic.</figcaption></figure>
  <figure><img src="/img/docs/framelab-paper-studio-plain-twostrips.webp" alt="Studio dengan Dua strip terpilih: desain satu strip 2x6 kotak-kotak pink, tampil dua kali" /><figcaption>Dengan Dua strip pelanggan desain satu strip; booth nyetaknya dua kali.</figcaption></figure>
</div>

Kalau frame-nya sudah jadi, pelanggan tap **Use →**:

1. **Your frame** nampilin desain jadinya. Pelanggan ketik email di **Email for your code** (kodenya juga dikirim ke sana) lalu tap **Yes, use this · pay**, atau **Edit** untuk balik.
2. **Scan to pay** nampilin QR code dari gateway kamu dengan nominal dan hitung mundur **Expires in**. Pelanggan bayar pakai e-wallet atau mobile banking, lalu tap **I've paid** kalau halamannya belum mendeteksi.
3. **Your voucher is ready** nampilin kode 6 karakter, **Copy code**, **Save voucher** dan tanggal serta jam **Valid until**.

<div className="phone-row">
  <figure><img src="/img/docs/framelab-voucher.webp" alt="Layar Your voucher is ready dengan kode enam karakter, Copy code, Save voucher dan Valid until" /><figcaption>Setelah bayar, pelanggan dapat kode sekali pakai.</figcaption></figure>
</div>

## Langkah 5: Yang Dilakukan Pelanggan, Upload PNG Jadi {#step-5-what-the-customer-does-uploading-a-finished-png}

Pelanggan yang sudah punya desain pilih **Upload your own**.

<div className="phone-row">
  <figure><img src="/img/docs/framelab-upload-dropzone.webp" alt="Upload your own: drop zone dengan ukuran canvas booth dan Pick a design" /><figcaption>Drop zone nampilin ukuran cetak yang dibutuhkan booth.</figcaption></figure>
  <figure><img src="/img/docs/framelab-upload-voucher.webp" alt="Your voucher is ready setelah desain di-upload, dengan kode dan Save voucher" /><figcaption>Layar voucher yang sama setelah bayar.</figcaption></figure>
</div>

1. Kalau booth-nya ngizinin, pelanggan pilih dulu **Satu 4x6** atau **Dua strip**; dengan **Dua strip** mereka upload satu strip 2x6 (atau satu lembar penuh) dan booth nyetaknya dua kali. Di kertas perforasi, drop zone nampilin garis sobeknya.
2. Pelanggan tap **Pick a design** dan pilih **PNG** maksimal 15 MB dengan ukuran cetak booth. File dengan ukuran lain ditolak dengan "This booth prints" dan ukuran yang dibutuhkan.
3. **Your frame** nampilin desainnya dan menghitung area foto yang ditemukan. Area transparan otomatis jadi area foto.
4. Area foto yang dicat satu warna solid (misalnya kotak hijau) juga bisa: pelanggan tap **Pick color**, lalu tap setiap area foto (**This spot**, atau **Same color** untuk ngambil semua area warna itu sekaligus), geser slider **Exact** ke **Loose** kalau tepinya halus, lalu tap **Done**. **Undo** membatalkan tap terakhir.
5. Mereka geser area foto untuk mengatur urutan yang diisi booth, ketik email di **Email for your code**, lalu tap **Yes, use this · pay**. **Swap** memilih file lain.
6. Layar **Scan to pay** dan **Your voucher is ready** yang sama menyusul.

<!-- SHOT-NEEDED: phone: the Your frame screen after an upload, with the photo spot count, Pick color, Email for your code and the pay button -->

<div className="phone-row">
  <figure><img src="/img/docs/framelab-paper-upload-plain.webp" alt="Upload your own dengan One 4x6 dan Two strips, Two strips terpilih, dan drop zone 2x6" /><figcaption>Dengan Dua strip, drop zone nerima strip 2x6.</figcaption></figure>
</div>

## Langkah 6: Pakai Kode di Booth {#step-6-redeem-the-code-at-the-booth}

1. Pelanggan mulai sesi di booth seperti biasa.
2. Di layar Payment mereka tap tombol voucher (**Use Voucher** di desain default) dan ketik kode 6 karakter.
3. Booth ngecek kodenya ke Pixture dan nampilin "Frame Lab applied!". Sesi dibayar oleh voucher, jadi pembayaran QR dilewati.
4. Layar Templates cuma nampilin frame milik pelanggan, sudah terpilih; mereka tinggal tap next.
5. Capture, review, filter, cetak dan sharing jalan seperti sesi biasa dengan desain pelanggan.

Setelah layar Sharing, kodenya terpakai dan frame-nya dihapus dari booth, jadi pelanggan berikutnya gak pernah lihat.

Aturan yang perlu diketahui crew:

- Kode berlaku sekali, sampai waktu **Valid until**, di booth tempat dibeli. Di [Multi-Booth Group](./multi-booth-group.md) kode juga berlaku di booth lain dalam grup itu, kecuali frame-nya untuk kertas khusus (perforasi atau 2-inch cut) yang gak dipakai sebagian booth di grup. Kalau gak, booth bilang "This voucher is not valid for this booth.", "This voucher has been fully redeemed." atau "This voucher has expired."
- Ngecek kode butuh internet di booth. Kode Frame Lab bukan kode offline, jadi booth yang lagi putus koneksi menjawab "Failed to validate voucher. Please try again."
- Kode harus dimasukkan saat sesi single standar yang terpilih. Kalau pelanggan nambah cetak atau sesi tambahan dulu, booth menagih tambahan itu dan gak memuat frame-nya.
- Booth yang pembayarannya mati gak bisa nerima kode, karena layar Payment-nya gak pernah tampil.

## Langkah 7: Lihat Pesanannya {#step-7-see-the-orders}

- **Pix Design > Frame Lab > Orders** nampilin setiap frame yang terjual dengan frame-nya, kode dan tanggal, email dan booth pelanggan, harga dan status: **Waiting for payment**, **Paid**, **Printed** atau **Expired**. Di atasnya: jumlah frame terjual, pendapatan dan frame yang dicetak dalam 30 hari terakhir.
- **Transactions** nampilin setiap pesanan yang dibayar sebagai baris sendiri dengan badge **CT** (export dan tampilan HP menulis "Frame Lab"), dan subjudul Total Revenue memisahkan pendapatan sesi dari pendapatan Frame Lab. Sesi booth yang memakai kode itu sendiri tercatat nol.
- **Vouchers** nampilin kodenya bareng kode sekali pakai lain di akun.

![Halaman Transactions dengan baris Frame Lab dan badge CT](/img/docs/transactions-frame-lab.webp)

## Cek Hasilnya {#check-it-worked}

- Buka link pelanggan di HP kamu: halaman pembuka nampilin nama booth dan **Start Crafting**, bukan "Not available".
- Bikin frame, bayar, dan lihat **Your voucher is ready** dengan kodenya.
- Ketik kodenya di layar Payment booth: sesi lanjut tanpa pembayaran QR dan layar Templates cuma nampilin frame kamu.
- Pesanannya muncul di tab **Orders** sebagai **Paid**, lalu **Printed**, dan sebagai baris **CT** di **Transactions**.

## Tips {#tips}

- **Penjualan online selalu masuk ke gateway Active di akun.** Booth yang milih gateway sendiri di tab **Settings** tetap ngirim penjualan Frame Lab ke gateway yang bertanda **Active**. Venue yang harus nerima penjualan ini langsung butuh akun Pixture sendiri. Lihat [Bikin Payment Gateway](./create-a-payment-gateway.md).
- **Taruh QR di tempat orang nunggu,** di booth dan di awal antrean: desain frame butuh beberapa menit, jadi waktu nunggu berubah jadi waktu desain.
- **Pajang dua atau tiga contoh frame** yang dibuat dengan tekstur kamu di sebelah QR. Orang niru apa yang mereka lihat.
- **Atur Frame works for cukup panjang** sesuai cara orang pakai: 24 sampai 48 jam untuk pelanggan yang lewat, sampai 7 hari kalau tuan rumah desain frame sebelum pesta.
- **Cek Orders sebelum hari ramai.** Pesanan **Paid** yang belum **Printed** artinya ada pelanggan yang lagi di jalan.
- **Nyalakan Guests can pick 2-inch cut cuma di booth yang printernya beneran bisa motong.** Di printer yang gak bisa motong, dua strip pelanggan kecetak berdampingan di satu lembar.

## Kalau Ada Masalah {#troubleshooting}

| Masalah | Kenapa | Solusinya |
|---|---|---|
| Halaman pelanggan bilang "Not available" | Frame Lab mati untuk booth itu, atau harganya kosong atau 0 | Nyalakan dan isi harga di **Pix Design > Frame Lab > Selling** |
| Booth terkunci di **Choose booths** | **No template**, atau **Needs Pix Pro or an Event Pass** | Pasang template di tab Templates booth; pasang Pix Pro atau Event Pass di komputernya |
| "This booth has no payment method set up yet" di langkah bayar | Gak ada gateway aktif, atau gateway gak bisa narik mata uang booth | Sambungkan dan aktifkan gateway di **Settings > Payment Gateway**; pakai mata uang booth yang bisa ditarik gateway |
| "This booth's paper changed after you uploaded." waktu bayar | Template booth (jadi kertasnya juga) berubah antara upload dan bayar | Pelanggan bikin frame-nya lagi untuk kertas yang baru |
| "This image is too big." waktu upload | Gambarnya jauh lebih besar dari yang dibutuhkan untuk cetak | Export desain dengan ukuran cetak yang tampil di drop zone |
| "This booth prints ..." waktu upload | PNG-nya gak sesuai ukuran cetak booth | Export desain dengan ukuran yang tampil di drop zone (misalnya 2:3 untuk cetak 4x6) |
| "File must be a PNG image." atau "File is too large (max 15MB)." | File JPG, atau file terlalu besar | Export sebagai PNG dan jaga di bawah 15 MB |
| Upload gak nemu area foto | Area fotonya dicat, bukan transparan | Tap **Pick color** lalu tap setiap area foto (atau **Same color**), atau hapus area foto dan export sebagai PNG transparan |
| Bagian tengah frame kena sobekan di hasil cetak | Booth pakai kertas perforasi, tapi gak ada template yang ditandai begitu | Centang booth-nya di **Pix Design > Frame Lab > Studio > Perforated paper** |
| Booth bilang kodenya gak valid | Salah ketik, booth lain, kedaluwarsa, atau sudah dipakai | Cek kodenya di tab **Orders**; satu kode terikat ke satu booth (atau grupnya) dan satu sesi |
| Kode diterima tapi frame-nya gak muncul | Cetak atau sesi tambahan dipilih sebelum kodenya | Mulai lagi dan masukkan kode saat sesi standar yang terpilih |

## Pertanyaan Umum {#common-questions}

### Bisakah pelanggan desain untuk kertas perforasi atau 2-inch cut? {#can-customers-design-for-perforated-paper-or-2-inch-cut}

Bisa. Studio ngikutin kertas dari template yang terpasang di booth. Di kertas perforasi, pelanggan lihat garis sobek waktu desain, dan foto, stiker serta teks gak melewati garis itu. Kalau garisnya gak muncul di booth yang pakai kertas perforasi, centang booth-nya di **Perforated paper** di tab **Studio**. Di booth 2-inch cut, mereka desain satu strip yang dicetak dua kali lalu dipotong. Di kertas foto 4x6 biasa, mereka bisa pilih **Dua strip** kalau kamu nyalakan **Guests can pick 2-inch cut** untuk booth yang printernya bisa motong.

### Bisakah satu booth nawarin template saya dan Frame Lab sekaligus? {#can-a-booth-offer-my-own-templates-and-frame-lab-together}

Bisa. Frame Lab gak menggantikan template kamu. Pelanggan yang ngetik kode Frame Lab dapat frame mereka sendiri sebagai satu-satunya template untuk satu sesi itu. Pelanggan lain tetap lihat template yang kamu pasang di booth dan bayar seperti biasa. Booth butuh minimal satu template kamu sebelum Frame Lab bisa dinyalakan.

### Apakah Frame Lab jalan dengan card reader (Stripe Terminal)? {#does-frame-lab-work-with-a-card-reader-stripe-terminal}

Frame Lab selalu dibayar online, di HP pelanggan, sebelum mereka sampai di booth. Frame Lab gak pernah pakai card reader di booth. Dengan Stripe sebagai gateway, satu akun Stripe mencakup keduanya: reader nerima pembayaran sesi biasa di booth, dan pelanggan Frame Lab bayar di halaman bayar Stripe di HP mereka. Kamu gak butuh gateway QR terpisah. Di booth, kodenya yang membayar sesi, jadi reader gak ditagih.

### Bisakah saya pasang harga Frame Lab berbeda untuk tiap format cetak? {#can-i-set-a-different-frame-lab-price-for-each-print-format}

Gak bisa. Setiap booth punya satu **Price** Frame Lab, apa pun yang dipilih pelanggan. Booth yang berbeda bisa punya harga berbeda: pakai **+ Another price for some booths** di tab **Selling**.

## Terkait {#related}

- [Frame Lab di Pix Design](../dashboard/pix-design/frame-lab.md)
- [Marketing Studio](../dashboard/marketing-studio.md)
- [Terima Pembayaran di Booth](./accept-payments.md)
- [Booth Prices and Payment](../dashboard/booth-pricing.md)
- [Public Links](../reference/public-links.md)
