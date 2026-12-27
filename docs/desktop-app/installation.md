---
sidebar_position: 2
title: Installation
description: How to download and install the Pixture Photobooth app on macOS and Windows, and what happens on the first launch.
tags: [desktop-app, installation, setup]
---

# Installation

By the end of this page the Pixture Photobooth app is installed on your booth PC, it has either been paired to your Pixture account or is running in the unpaired try-out mode, and you know how to reach the operator menu. Installing takes a few minutes on either platform.

## Before You Start

- A Mac on macOS 13 or later, or a Windows 10 or 11 (64-bit) PC. See [Overview](./overview.md) for the full requirements.
- Internet access for the download, pairing and updates.
- If you want to pair straight away, a booth in your Pixture dashboard. See [Pair Your First Booth](../getting-started/pair-your-first-booth.md).

## Download

1. Open [pixture.io/download](https://pixture.io/download).
2. Pick the installer for your computer: **Download for Mac** for an Apple Silicon Mac (M1 or newer), **Intel Mac? Download here** for an Intel Mac, or the **Windows** installer. To check your Mac, open the Apple menu > **About This Mac**: it says **Chip** (Apple M1 or newer) or **Processor** (Intel).

## Install on macOS

1. Open the downloaded `.dmg` file.
2. Drag the **Pixture Photobooth** icon into your **Applications** folder.
3. Open Pixture Photobooth from Applications. The first time, macOS may ask you to confirm because the app came from the internet. Click **Open**.

The macOS build is signed and notarised, so Gatekeeper lets it run without extra steps.

If macOS says **"You can't open the application because this application is not supported on this Mac"**, you have the Apple Silicon version on an Intel Mac. Move it to the Trash and install the Intel version from **Intel Mac? Download here** on [pixture.io/download](https://pixture.io/download).

## Install on Windows

1. Run the downloaded `.exe` installer.
2. Follow the prompts. The default install location is fine.
3. Open **Pixture Photobooth** from the Start menu or the desktop shortcut.

:::info Windows SmartScreen
The Windows installer is not code-signed yet, so SmartScreen shows a warning the first time you run it. Click **More info**, then **Run anyway**. The app itself is not affected.
:::

## First Launch

The app opens full screen on the login screen. You have two ways in:

### Pair to your Pixture account

1. In the dashboard, open **Booths**, pick the booth, open its **Computer** tab and click **Pair a computer**.
2. Type the 6-digit code into the pairing screen on the booth.
3. The booth downloads its screen design, templates and pricing, and shows the Start screen.

Pairing links this computer to that booth. The full walkthrough is in [Pair Your First Booth](../getting-started/pair-your-first-booth.md).

### Try it without an account

Tap **Try it without an account** to run the booth unpaired. It uses the built-in frames and screens, prints if a printer is set up, and puts the Pixture watermark on everything. There is no cloud upload and no QR code sharing in this mode. When you are ready, open the operator menu and tap **Pair to your Pixture account**.

## Opening the Operator Menu

All booth-side settings sit behind a hidden menu. Tap the top-right corner of the screen twice within three seconds. If the booth has a menu PIN, type it on the **Enter Admin PIN** pad. From there you reach the camera, the printer, uploads and updates. See [Operator Menu](./admin-panel.md).

## Automatic Updates

The app checks for updates on its own, downloads them in the background and restarts when the booth is idle. You can also check yourself: tap **Updates** in the operator menu. See [Software Updates](./software-updates.md).

## Uninstalling

- **macOS**: drag Pixture Photobooth from Applications to the Trash (on a Mac set up before version 1.1.131 it may still be named Pix).
- **Windows**: open **Settings > Apps > Installed apps**, find Pixture Photobooth (Pix on versions before 1.1.131) and click **Uninstall**.

Uninstalling does not free the computer's place on your subscription. Sign out from the operator menu first (**Exit**, then **Sign out**), or unlink the computer on the dashboard's **Devices** page. See [Pix Pro on the Booth](./licence-on-the-booth.md).

## Related

- [Pair Your First Booth](../getting-started/pair-your-first-booth.md)
- [Operator Menu](./admin-panel.md)
- [Software Updates](./software-updates.md)
- [Computers and Pairing](../dashboard/device-management.md)
