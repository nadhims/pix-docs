---
sidebar_position: 1
title: Overview
description: What the Pixture Photobooth app is, what changed recently, what it needs to run, and how it works with the Pixture dashboard.
tags: [desktop-app, overview, getting-started]
---

# Pixture Photobooth Overview

The Pixture Photobooth app is the booth software that turns a Mac or Windows computer into a photobooth. It runs full screen, drives your camera and printer, walks the customer through a photo session and hands over the result as a print and a QR code. This page tells you what the app does, what has changed recently, what it needs to run, and how it fits together with the Pixture dashboard.

## What It Does

- Runs the whole photo session on one screen: start, payment, template choice, capture, review, filters and sharing.
- Works with Canon EOS, Sony Alpha, Nikon Z and Fujifilm X and GFX cameras over USB, and with any webcam or virtual camera the operating system can see.
- Prints to any printer the computer can print to, including shared and network printers.
- Makes up to four outputs from one session: the printed composite, the single photos, an animated GIF and a live photo clip.
- Shares through a QR code that opens the customer's own share page.
- Keeps working when the venue internet drops: photos are saved on the computer and uploaded when the line comes back.
- Updates itself in the background.

## What's New Since Summer 2026

The booth app updates itself. The main changes since 1.1.82:

- **Studio mode.** A timed pool session: the customer takes as many shots as they like, then assigns their favourites to the template slots. See [Studio Sessions](./studio-sessions.md).
- **Per-photo adjust.** Tap a photo on the Review screen to scale it, mirror it or move the crop before it goes into the layout. From 1.2.6, Photo and Decor sessions can also show an "Adjust your photos" screen after the last shot, where customers move, zoom and swap their photos. See [Review and Adjust](./session-flow/review-and-adjust.md).
- **Several modes on one booth.** A UI project can offer Photo, Studio and Decor side by side; customers pick one on the Start screen (1.2.4 or newer). See [UI Editor](../dashboard/pix-design/ui-editor.md).
- **Video and 360 slow-mo for events.** An event can switch every booth in it to video capture, with an intro, outro, soundtrack and overlay. See [Event Video Modes](./event-video-modes.md).
- **Pix Pro per computer and "Try it without an account".** Pix Pro now lives on the computer, the operator menu shows a plan badge, and a fresh install can run watermarked with built-in frames before it is paired. See [Pix Pro on the Booth](./licence-on-the-booth.md).
- **Every currency.** Prices show the way the dashboard shows them, in any currency, with a tax label that follows the currency.
- **An upload queue that survives bad venue internet.** Network failures retry on a short schedule and never count against a photo. See [Offline Mode](./offline-mode.md).
- **Pix AI.** After the photos, the **Make it more** screen sells Pix AI products. A guest with a pickup code types it into the booth and takes the AI print from the tray. See [Pix AI](../dashboard/pix-design/pix-ai/index.md).
- **Native FFmpeg on Apple Silicon.** Live photo, filter and GIF encoding run natively on Apple Silicon Macs; Rosetta is no longer needed.

## Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **macOS** | 13 (Ventura) | 14 (Sonoma) or later |
| **Windows** | 10 (64-bit) | 11 (64-bit) |
| **Processor** | Apple Silicon/Intel (Mac), Core i3 / Ryzen 3 (Win) | M1+, Core i5 / Ryzen 5 or better |
| **RAM** | 8 GB | 16 GB |
| **Disk** | 1 GB free | 2 GB free |
| **Display** | 1280 x 720 | 1080p touchscreen |
| **USB** | USB 2.0 (for camera) | USB 3.0 |

A touchscreen is not required, but customers tap the screen all the way through a session, so it is strongly recommended for a booth that runs unattended. The app warns you when free disk space drops under 3 GB, so plan for more than the minimum on a busy booth.

## How It Works With the Dashboard

The app is the booth. The Pixture dashboard at pixture.io is where you design and manage it:

- **Pix Design** holds your print templates, the booth screens (UI projects), photo filters and GIF overlays. Save there and the booth picks the change up on its next check-in, usually within seconds.
- **Booths** holds each booth's pricing, assigned templates and filters, output switches (singles, GIF, live photo, print) and the operator menu PIN.
- **Events** switches booths into video or 360 slow-mo capture and gives them event templates for the day.
- **Devices** is where Pix Pro, Event Passes and the free trial are put on computers and moved between them.

The booth itself keeps only what belongs to the hardware: camera, printer, hardware payment settings and the upload queue. All of that sits behind the operator menu, which opens with two taps on the top-right corner of the screen. See [Operator Menu](./admin-panel.md).

## Plans

- **Pix Starter** (free): one computer, and every photo, print, GIF and video carries the Pixture watermark.
- **Event Pass**: 24 hours of Pix Pro on one computer, $5 or Rp 85.000. The 24 hours start when you use it at the booth.
- **Pix Pro** $39.99/month or $299.99/year (about $25/month), or Rp 850.000/month: clean output, unlimited templates and screen designs, per computer.

See [Plans](../pricing/plans.md) for the full comparison.

## Related

- [Installation](./installation.md)
- [Photo Session Flow](./session-flow/overview.md)
- [Operator Menu](./admin-panel.md)
- [Plans](../pricing/plans.md)
