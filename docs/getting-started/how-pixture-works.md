---
sidebar_position: 0
title: How Pixture Works
description: The words and pieces of Pixture in one page, the booth, the Pixture Photobooth app, the dashboard, templates, UI projects and the share page, and how they fit together.
tags: [getting-started, concepts, glossary]
---

# How Pixture Works

Pixture is software for running a photobooth business. Before you set anything up, it helps to know the handful of words the rest of these docs use and how the pieces connect. This page covers them in the order you meet them. For any other word, see the [Glossary](../reference/glossary.md).

![How Pixture fits together. At your venue, the booth: a computer running the Pixture Photobooth app, with a camera, a printer and a touchscreen, where a customer runs a photo session and leaves with a print and a QR code. Online at pixture.io, the dashboard: booths, Pix Design (templates, UI projects, microsite), events, payments and devices, and the gallery, transactions and health. The dashboard sends designs and prices to the booth, the booth sends back photos, sessions and status, and the customer scans the QR code to open their share page on their phone.](/img/docs/how-pixture-works.svg)

## The Three Places

Everything in Pixture happens in one of three places:

1. **At your venue**, the **booth**: the photobooth customers (or guests at an event) stand in, with a computer, a camera, a printer and a screen.
2. **Online at pixture.io**, the **dashboard**: where you set up booths, design what customers see, set prices and read your numbers. You can use it from any browser, including your phone.
3. **On the customer's phone**, the **share page**: where each customer downloads their photos after scanning the QR code on the booth.

The dashboard and the booth stay in sync over the internet. Change a price or a design in the dashboard and the booth picks it up by itself; take a photo at the booth and it appears in the dashboard.

## The Ground Rules

The facts everything else in these docs builds on:

- **One account holds everything.** Booths, computers, designs, events, payment gateways and photos all belong to your account. You can invite team members into it.
- **One computer runs one booth.** Pix Pro is bought per computer.
- **The dashboard is where you set things up; the booth runs them.** The booth downloads its designs, templates and prices from the dashboard and sends back photos, sessions and its status.
- **The booth keeps working offline.** Capture and printing run on the computer. Photos wait in a queue and upload when the internet returns. QR payments are the one thing that needs internet. See [Offline Mode](../desktop-app/offline-mode.md).
- **Photos live in the Pixture cloud.** Share pages, albums and the Gallery all show them from there.
- **Customers pay you through your own payment gateway, never through Pixture.** Pixture connects only to payment gateways (Midtrans, Xendit, DOKU, Stripe, Razorpay, Kashier, HitPay), not directly to banks, so a bank's own QR such as QR BCA can't run a booth. The money goes to your gateway account and you withdraw it to your bank. Pixture takes no share. Coin acceptors and card readers plugged into the booth are the other option. See [Payment Gateway Reference](../guides/payment-gateway-setup.md).
- **You pay Pixture separately, for Pix Pro.** That is your subscription or Event Pass, paid by card, Apple Pay or PayPal internationally, or by QRIS, virtual account or e-wallet in Indonesia. See [Plans & Pricing](../pricing/plans.md).

## At Your Venue

**Booth.** The photobooth customers use: a computer with a touchscreen, a camera and usually a printer, in whatever cabinet, box or stand you built or bought, where customers take photos of themselves and walk away with prints and digital copies. Each booth also has its own page in the dashboard (below), so "booth" means the same thing in both places.

**Computer.** The Mac or Windows PC inside the booth. One computer runs one booth. Pixture's paid plan, Pix Pro, is bought per computer; the dashboard also calls a computer a **device**.

**Pixture Photobooth.** The Pixture Photobooth app you install on the booth PC. It runs the screens customers touch, drives the camera and printer, and talks to the dashboard. See [Install the Pixture Photobooth app](./download-desktop-app.md).

**Camera and printer.** A camera body on USB, or a webcam, and a photo printer. See [Supported Cameras](../reference/supported-cameras.md) and [Supported Printers](../reference/supported-printers.md).

**Photo session.** One customer's (or group's) turn at the booth: start, pay, pick a template, take the photos, choose a filter, then print and share. Sessions are what the dashboard counts and what you charge for.

**Operator menu.** The booth's hidden staff menu, opened by tapping the top-right corner twice. Camera, printer and payment hardware settings live there, locked with a **Menu PIN**. See [Operator Menu](../desktop-app/admin-panel.md).

## In the Dashboard

**Dashboard.** Pixture's web app at pixture.io, where you run the business. See [Know Your Way Around the Dashboard](./access-dashboard.md).

**The booth's page.** Every booth has a page in the dashboard, under **Booths**, with its templates, screen design, prices, settings and history. You connect the booth PC to it once, with a 6-digit **pairing code**, and from then on everything you set there reaches that booth. See [Pair Your First Booth](./pair-your-first-booth.md).

**Pix Design.** The design studio inside the dashboard. It holds everything customers see:

- **Template**: the print layout, a design with photo slots that the customer's photos are placed into. It becomes the printed photo and the picture on the share page. Made in the **Template Editor**.
- **UI project**: the booth's screen design, every screen the customer touches, from the Start screen to Sharing. Made in the **UI Editor**.
- **Microsite**: the look of the customer's share page, your logo, colours and buttons.
- **Filters and overlays**: colour looks customers can choose, and artwork drawn over GIFs and videos.

**Event.** A dated job, such as a wedding or a launch, with its own booths, templates, look and prices, and an album for your client. See [Events](../dashboard/events.md).

**Payment gateway.** Your own merchant account with a payment gateway (Midtrans, Xendit or DOKU in Indonesia, Stripe in most other countries) that lets customers pay at the booth. Pixture connects to gateways only, never directly to a bank, and never holds the money. See [Create a Payment Gateway](../tutorials/create-a-payment-gateway.md).

**Devices.** The page where you put Pix Pro on your computers. See [Plans & Pricing](../pricing/plans.md).

## On the Customer's Phone {#on-the-guests-phone}

**Share page.** The page that opens when a customer scans the QR code on the booth's Sharing screen. It holds their finished photo, the single shots, the GIF and the live photo, each with a download button. **Microsite** is the name for the share page's design, which you set in Pix Design.

**Album.** For events: one public page with every photo from the event, for your client to share with their guests.

## Words That Sound Alike

| These words | The difference |
|---|---|
| Booth, photobooth | The same thing: the machine customers use at your venue. Its settings live on the booth's page in the dashboard |
| Computer, device | A computer is the PC inside a booth. A device is any computer, phone or tablet that runs your booth. The dashboard's Devices page lists them |
| Template, UI project | A **template** is what gets printed; a **UI project** is what the screen shows |
| Share page, microsite, album | The **share page** is one customer's photos; the **microsite** is how every share page looks; the **album** is every photo of an event |
| Pixture, Pix | **Pixture** is the company and the dashboard; the booth app is **Pixture Photobooth** on a computer and **Pixture Mobile** on a phone or tablet; **Pix** names the other products: Pix Design, Pix Pro, Pix Starter, Pix AI |

## Where Things Are Set

| You want to change | Where |
|---|---|
| Prices, packages, which templates a booth offers | Dashboard, the booth's page |
| What the print looks like | Dashboard, Pix Design > Template Editor |
| What the booth screens look like | Dashboard, Pix Design > UI Editor |
| What the customer's share page looks like | Dashboard, Pix Design > Microsite |
| Camera exposure, printer, coin or card reader | At the booth, operator menu |
| Pix Pro on a computer | Dashboard, Devices |

## Next Steps

- [Getting Started](./overview.md), the fifteen-minute path to your first photo session
- [Use Cases](../use-cases/overview.md), how Pixture fits a self-service booth, event rentals, a multi-booth studio or a pop-up
- [Glossary](../reference/glossary.md), every other word, A to Z
