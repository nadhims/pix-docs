---
sidebar_position: 5
title: Live View Tetap Terang Saat Pakai Flash
description: Pakai flash atau studio strobe di booth dan tetap kasih pelanggan live view yang terang. Setelan kamera untuk flash, modelling light atau switch preview exposure kamera per merek, plus EXTERNAL FLASH untuk DSLR Canon.
tags: [tutorials, camera, flash, lighting, live view]
---

import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

# Live View Tetap Terang Saat Pakai Flash

Di tutorial ini kamu atur kamera untuk flash, bikin live view terang lagi biar pelanggan bisa lihat dirinya sendiri, dan pastikan flash nyala di setiap foto. Siapkan waktu sekitar 20 menit dengan kamera dan flash ada di depan kamu.

Foto pakai flash butuh ISO rendah dan shutter cepat. Dengan setelan itu, adegan kelihatan gelap sampai flash nyala, dan banyak kamera nampilin kegelapan itu di live view. Akibatnya pelanggan berpose di depan layar hitam atau buram, padahal fotonya sendiri hasilnya bagus.

## Kapan Dipakai {#when-to-use-it}

- **Kamu pakai speedlite atau studio strobe di booth** dan layar booth nampilin preview yang gelap.
- **Booth dengan tampilan studio atau acara pernikahan** yang butuh flash supaya fotonya tajam dan bersih, tapi pelanggan tetap butuh preview yang jelas untuk berpose.
- **DSLR Canon dengan trigger wireless** yang flash-nya nyala kalau kamu motret manual, tapi gak pernah nyala dari booth.

Gak perlu kalau pakai lampu continuous (panel LED, ring light, softbox): live view sudah nampilin foto persis seperti hasilnya. Webcam gak bisa nyalain flash, jadi pakai lampu continuous kalau pakai webcam.

## Sebelum Mulai {#before-you-start}

- Body kamera yang tersambung lewat USB: Canon, Sony, Nikon atau Fujifilm. Lihat [Kamera yang Didukung](../reference/supported-cameras.md).
- Flash: pop-up flash bawaan kamera, speedlite di hot shoe, atau studio strobe dengan trigger wireless.
- Pixture Photobooth 1.2.37 atau lebih baru untuk **External flash** (DSLR Canon).
- PIN menu, kalau booth-nya pakai PIN. Lihat [Kunci Booth dan Pakai Menu Operator](./operator-menu.md).

## Persiapan {#prepare}

- **Kamera di mode M** (manual), biar setelan dari booth gak berubah.
- **Fokus sekali, terus ubah lensa ke MF.** Booth mencet shutter tanpa fokus ulang, jadi fokuskan ke tempat pelanggan berdiri dan kunci.
- **Flash di power manual**, bukan TTL, biar setiap foto hasilnya sama. Mulai dari sekitar setengah power dan sesuaikan setelah tes.
- **Ketahui flash sync speed kamera kamu.** Angkanya ada di manual kamera, biasanya 1/125 sampai 1/200. Shutter yang lebih cepat dari itu bikin pita gelap melintang di foto.

## Langkah 1: Cek flash nyala dari kamera {#step-1-check-that-the-flash-fires-from-the-camera}

1. Nyalain live view kamera (tombol **LV** di DSLR Canon).
2. Pencet tombol shutter pakai tangan.

Kalau flash-nya nyala, flash juga bakal nyala dari booth, soalnya booth mencet shutter dengan cara yang sama. Kalau flash cuma nyala saat live view mati, dan kameranya DSLR Canon, Langkah 4 yang jadi solusinya.

<!-- SHOT-NEEDED: hardware: camera back with live view on and the LV button, flash on the hot shoe -->

## Langkah 2: Atur kamera untuk flash di booth {#step-2-set-the-camera-for-flash-on-the-booth}

1. Buka menu operator dan tap **Camera**.
2. Ubah **ISO** ke 100 atau 200.
3. Ubah **Shutter Speed** ke sync speed atau lebih lambat, misalnya **1/125**.
4. Ubah **Aperture** ke f/5.6 sampai f/8, biar satu grup tetap tajam.
5. Ubah **White Balance** ke **Flash**.
6. Tap **Save**.

![Camera Settings dengan ISO, SHUTTER, APERTURE, WHITE BALANCE dan Save Camera Settings ditandai](/img/docs/steps/tutorials-bright-live-view-with-flash--camera-exposure.webp)

Live view sekarang kelihatan gelap. Itu memang wajar, kok: langkah berikutnya bikin terang lagi.

## Langkah 3: Bikin live view terang {#step-3-make-the-live-view-bright}

Pilih salah satu dari dua cara ini.

**Modelling light.** Nyalain lampu modelling bawaan strobe, atau tambahin lampu continuous kecil yang diarahkan ke tempat pelanggan berdiri. Preview jadi terang dan flash tetap jadi sumber cahaya utamanya. Cara ini jalan di semua kamera.

**Atau matiin preview exposure kamera.** Dengan begitu kamera nampilin ruangan dengan kecerahan normal versinya sendiri, apa pun ISO dan shutter-nya. Cari setelannya di menu kamera itu sendiri:

<Tabs groupId="camera-brand">
<TabItem value="canon" label="Canon">

Putar mode dial ke **M**, tekan **MENU**, terus buka menu **Shooting** (ikon kamera). Nama setelannya tergantung kameranya:

| Kamera Canon | Setelan | Ubah ke |
|---|---|---|
| EOS M50, M50 Mark II (Kiss M, Kiss M2), M200, M6 Mark II | **Expo. simulation** | **Disable** |
| EOS R, RP, R5, R6, R100 | **Expo. simulation** | **Disable** |
| EOS R5 Mark II, R6 Mark II, R7, R8, R10, R50 | **Display simulation** | **Disable** |
| EOS 5D Mark III dan IV, 6D, 6D Mark II, 7D, 7D Mark II, 60D, 70D, 80D, 90D | **Expo. simulation** | **Disable** |
| EOS 77D dan DSLR pemula: 600D, 700D, 750D, 800D, 200D, 250D, 1300D, 1500D, 3000D, dan sejenisnya (Rebel, Kiss X) | Gak ada setelannya | Pakai modelling light |

Canon: "The image is displayed at standard brightness, so it is easy to see." (gambar tampil dengan kecerahan standar, jadi gampang dilihat). Kalau setelannya gak kelihatan di menu, cek mode dial sudah di **M**: setelan ini disembunyikan di mode otomatis.

<!-- SHOT-NEEDED: hardware: Canon menu with Expo. simulation set to Disable -->

</TabItem>
<TabItem value="sony" label="Sony">

- **Body yang lebih baru** (misalnya a7 IV): **MENU > Shooting > Shooting Display > Live View Display Set.**, terus ubah **Live View Display** ke **Setting Effect OFF**. Manual Sony menyebut studio flash sebagai kasus yang bikin live view jadi gelap.
- **Body lama** (misalnya a6000): **MENU > Custom Settings > Live View Display > Setting Effect OFF**.

<!-- SHOT-NEEDED: hardware: Sony menu with Live View Display set to Setting Effect OFF -->

</TabItem>
<TabItem value="nikon" label="Nikon Z">

Tekan **MENU**, buka **Custom Settings**, terus **d Shooting/display**. Nama setelannya tergantung kameranya, nomornya (d6 sampai d10) juga:

| Kamera Nikon | Setelan | Ubah ke |
|---|---|---|
| Z5, Z6, Z7, Z6II, Z7II, Z50, Z30, Zfc | **Apply settings to live view** | **Off** |
| Z5II, Z6III, Z8, Z9, Zf, Z50II, ZR | **View mode (photo Lv)** | **Adjust for ease of viewing** |

Dua-duanya cuma jalan di mode foto, bukan mode video.

<!-- SHOT-NEEDED: hardware: Nikon Z Custom Settings menu with Apply settings to live view set to Off -->

</TabItem>
<TabItem value="fujifilm" label="Fujifilm">

Di **SET UP > SCREEN SET-UP**, ubah **PREVIEW EXP./WB IN MANUAL MODE** ke **OFF**. Manual Fujifilm menyarankan **OFF** "when using a flash" (saat pakai flash). Setelan ini jalan kalau kamera di exposure manual (shutter speed dan aperture sama-sama diatur sendiri).

X-T3, X-T4, X-Pro3, X-S10, dan body GFX lama mengunci tombolnya selama tersambung ke booth: cabut kabel USB, ubah setelannya, terus colokin lagi.

<!-- SHOT-NEEDED: hardware: Fujifilm SCREEN SET-UP menu with PREVIEW EXP./WB IN MANUAL MODE set to OFF -->

</TabItem>
</Tabs>

Kalau preview exposure mati, live view gak lagi nunjukin seberapa terang hasil fotonya. Nilai exposure dari foto tes, bukan dari layar.

:::tip Masih gelap?
Ruangannya butuh lampu yang nyala terus. Matiin preview exposure gak nambah cahaya, jadi booth yang redup tetap kelihatan redup dan berbintik. Sama juga dengan **Live Photo**: klipnya direkam dari live view tepat sebelum flash nyala, jadi bisa kelihatan gelap di sebelah foto yang terang.
:::

## Langkah 4: Khusus DSLR Canon: nyalain External flash {#step-4-canon-dslr-only-turn-on-external-flash}

Beberapa DSLR Canon gak mau nyalain flash non-Canon atau trigger wireless selama live view jalan. Manual Canon EOS 600D bilang: "A non-Canon flash will not fire during Live View shooting." (flash non-Canon gak akan nyala saat motret dengan Live View). Booth bisa menjeda live view untuk setiap foto biar flash-nya nyala.

1. Di halaman **Camera**, di bagian **Live view and photos**, nyalain **External flash**.
2. Tap **Save**.

![Camera Settings di-scroll ke CAPTURE dengan switch EXTERNAL FLASH dan Save Camera Settings ditandai](/img/docs/steps/tutorials-bright-live-view-with-flash--external-flash.webp)

Sekarang setiap foto butuh sekitar 0,6 detik lebih lama dan preview berkedip sekali. Biarkan mati kalau flash sudah nyala tanpa ini: kamera mirrorless Canon (seri EOS R) gak butuh setelan ini. Dengan flash non-Canon, Canon minta shutter speed 1/200 atau lebih lambat.

## Langkah 5: Coba satu sesi tes {#step-5-take-a-test-session}

1. Tap **Back to Menu**, terus **Start Booth**.
2. Jalankan satu sesi foto penuh, dengan seseorang berdiri di tempat pelanggan nanti berdiri.
3. Cek foto di layar review dan hasil cetaknya. Terlalu gelap: naikkan power flash atau buka aperture satu stop. Terlalu terang: turunkan power flash.

## Cek Hasilnya {#check-it-worked}

- Live view cukup terang buat pelanggan lihat dirinya sendiri dan berpose.
- Flash nyala di setiap foto dalam sesi, bukan cuma di foto pertama.
- Foto dan hasil cetak exposure-nya rata, tanpa pita gelap melintang.

## Tips {#tips}

- **Ada foto yang gelap dalam satu rangkaian jepretan?** Flash belum selesai ngisi ulang. Perpanjang countdown antar-jepretan di Pix Design UI Editor (saat event: **Edit appearance** event > **Countdown**), atau turunkan power flash.
- **Speedlite dengan baterai AA makin lambat di event yang panjang.** Studio strobe, atau speedlite dengan battery pack eksternal, ngisi ulang lebih cepat.
- **Satu lampu besar yang lembut** sedikit di atas tinggi mata, di depan pelanggan, sudah cukup untuk kebanyakan booth. Dua lampu di sekitar 45 derajat di tiap sisi ngasih cahaya rata untuk grup.
- Taruh jendela terang dan lampu di belakang kamera, bukan di belakang pelanggan.

## Kalau Ada Masalah {#troubleshooting}

| Masalah | Kenapa | Solusinya |
|---|---|---|
| Live view hitam atau gelap banget | Kamera nampilin preview exposure untuk flash (ISO rendah, shutter cepat) | Tambah modelling light, atau matiin preview exposure (Langkah 3). Di EOS M50 dan kebanyakan kamera Canon: **Expo. simulation** > **Disable** |
| Masih gelap setelah preview exposure dimatiin, atau klip Live Photo gelap padahal fotonya terang | Ruangannya redup, dan cuma flash yang nerangin fotonya | Tambah lampu yang nyala terus, arahkan ke tempat pelanggan berdiri |
| Flash nyala kalau motret manual tapi gak dari booth | DSLR Canon gak nyalain flash atau trigger non-Canon selama live view | Nyalain **External flash** (Langkah 4) |
| Ada pita gelap melintang di foto | Shutter lebih cepat dari flash sync speed | Ubah **Shutter Speed** ke 1/125 atau 1/160 |
| Foto gelap selang-seling | Flash masih ngisi ulang | Countdown antar-jepretan lebih lama, atau power flash diturunkan |
| Orang di barisan belakang grup kurang tajam | Aperture terlalu lebar untuk kedalaman grup | Ubah **Aperture** ke f/8 |
| Foto jadi gak fokus setelah beberapa lama | Kamera fokus ulang, atau ada yang nyentuh lensa | Fokuskan ke tempat pelanggan berdiri dan ubah lensa ke **MF** |

## Terkait {#related}

- [Pencahayaan & Flash](../desktop-app/camera-setup/lighting-and-flash.md)
- [Camera Settings](../desktop-app/camera-setup/camera-settings.md)
- [Kunci Booth dan Pakai Menu Operator](./operator-menu.md)
