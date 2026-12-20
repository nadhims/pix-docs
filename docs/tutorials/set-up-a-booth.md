---
sidebar_position: 1
title: Set Up a Booth From Scratch
description: Create a booth in the Pixture dashboard, give it templates, a screen design, filters and pricing, pair the booth PC and run a test photo session.
tags: [tutorials, booths, setup, pairing]
---

# Set Up a Booth From Scratch

In this tutorial you will create a booth in the Pixture dashboard, assign print templates, choose the booth's screen design and filters, set a price or make photo sessions free, check the outputs, pair the booth PC and run a test session. Allow about 30 minutes, plus the time to install the Pixture Photobooth app.

## When to Use It

- **Your first booth.** Start here after creating your Pixture account.
- **A new place or a new client.** A mall kiosk, a second studio room or a partner's venue gets its own booth, with its own prices, templates and screen design.
- **A booth that moved.** Rebuild its settings for the new venue instead of copying the old ones by hand.

Not the right page when you only add a second computer to Pix Pro: see [Add a Second Computer or Move Pix Pro](./add-or-move-a-computer.md). For a one-off event, see [Run an Event](./run-an-event.md).

## Before You Start

- A Pixture account, with the dashboard open at pixture.io.
- The [Pixture Photobooth app](../getting-started/download-desktop-app.md) installed on the booth PC, with the camera and printer connected.
- On Pix Starter, one computer can be paired and every photo, print and GIF carries the Pixture watermark. Pix Pro removes the watermark and unlocks payments at the booth. See [Plans & Pricing](../pricing/plans.md).

## Step 1: Create the booth

1. In the sidebar click **Booths**, then **+ New Booth**.
2. On the **Single booth** tab, type a **Booth Name** that tells you where the booth is or what it is for, and a **Location** if you like.
3. Click **Create**.

![Create Booth modal on the Single booth tab with Booth Name and Location filled in](/img/docs/steps/tutorials-set-up-a-booth--booths-create-modal.webp)

The new booth appears in the list with a dash under **COMPUTER** and **PLAN**, because no computer is paired yet. Click **Configure** to open it. The first time it opens, the popup "Pair your booth first" offers **Pair a computer**. Click **Maybe later** for now; you pair the computer in Step 7, once the booth is ready for customers.

## Step 2: Assign print templates

1. Open the **Templates** tab and click **Manage Templates**.

![Booth Templates tab with the Assigned Templates card and the Manage Templates button](/img/docs/steps/tutorials-set-up-a-booth--booth-templates-tab.webp)

2. Tick every template this booth should offer. The **Assigned / Not Assigned**, **All Categories**, **All Sizes** and **All Media** filters narrow the list.
3. Click **Save Templates**.

![Manage Templates modal listing templates with their size and media type and the Save Templates button](/img/docs/steps/tutorials-set-up-a-booth--booth-manage-templates-modal.webp)

A new account comes with two ready-made 4x6 templates, Classic Black and Classic White. On Pix Starter these are the two templates you can use; Pix Pro lets you design as many as you like in Pix Design (see [Design a Print Template](./design-a-print-template.md)). Assign at least one template, or customers have nothing to pick.

## Step 3: Choose the booth's screen design

1. Open the **UI Project** tab.
2. Pick a design from the dropdown. It is grouped by **Several modes**, **Photobooth mode**, **Studio mode**, **Simple mode**, **Newspaper mode** and **Decor**, and the tab shows the resulting **Booth mode**.
3. Click **Save**.

![Booth UI Project tab with the grouped project dropdown open on Several modes, Photobooth mode, Studio mode and Decor, and the Save button](/img/docs/steps/tutorials-set-up-a-booth--booth-ui-project-tab.webp)

Every account starts with the default screen design, so you can leave this as it is and come back once you have built your own (see [Customise the Booth Screens](./customise-kiosk-screens.md)). Studio mode needs Pixture Photobooth 1.1.98 or newer on the booth PC, and a project with several modes needs 1.2.4 or newer.

## Step 4: Choose filters

1. Open the **Filters** tab. With no explicit assignments, every filter is available on the booth by default, so you can skip this step.
2. To offer only some filters, click **Manage Filters**, tick the ones you want (or **Select all**), and click **Save Filter Assignments**.

![Booth Filters tab with the booth's filters and Manage Filters](/img/docs/steps/tutorials-set-up-a-booth--booth-filters-tab.webp)

Pixture ships 14 built-in filters. **Pix Design > Photo Filters** lets you upload your own .cube files, which then appear here under **Custom**.

## Step 5: Set the price, or make sessions free

1. Click **Products** in the sidebar, then **Edit** on the booth's row.
2. Set the **Payment on this booth** switch. On, customers pay the prices below at the booth. Off, every session is free and your prices are kept for later. The booth then skips the Payment screen. Booths on app 1.2.20 or older still show a voucher screen when the Payment page has the Voucher method on: update the app from [pixture.io/download](https://pixture.io/download).
3. Under **Packages**, enter the **Single** price. Pick the **Print format** that matches your paper (Standard, 2 inch cut or Triple strip), and turn on **Double**, **Group** or **Extra session** if you offer packages.
4. Click **Save changes** in the save bar.

![Products page with a booth picked: the kiosk preview, Payment on this booth, Packages and Extras](/img/docs/products-booth.webp)

Time to pay, tax and fees are on the booth's **Payment** tab. See [Booth Prices and Payment](../dashboard/booth-pricing.md).

Taking payments at the booth needs a payment gateway under **Settings > Payment Gateway**, or a coin or card reader (see [Connect a Coin Acceptor or Card Reader](./connect-a-coin-or-card-reader.md)). On Pix Starter the booth skips the Payment screen, so sessions stay free until the computer runs Pix Pro. The booth's **Payment** tab sets **Time to pay**, tax and fees, and **Extras** on Products sets **Extra prints** for the sharing screen. See [Booth Prices and Payment](../dashboard/booth-pricing.md).

## Step 6: Check outputs and the operator PIN

1. Open the **Settings** tab.
2. Under **Photos & sharing**, switch on what the booth should make: **Single photos**, **GIF**, **Live Photo** and **Print**. A bar appears at the bottom; click **Save changes**.
3. Under **Booth lock > Menu PIN**, enter a PIN of 4 to 8 digits and click **Set PIN**, so customers cannot open the operator menu on the booth. One PIN for every booth goes in **Settings > Security** instead: see [Lock the Booth and Use the Operator Menu](./operator-menu.md).

![Booth Settings tab with one switch changed under Photos & sharing and the Save bar at the bottom: You changed 1 setting, Discard, Save changes](/img/docs/steps/tutorials-set-up-a-booth--booth-settings-tab.webp)

The same tab sets the booth's **Region**, **Currency** and **Time zone** (under **Booth**) and its **Payment gateway** (under **Payments**, **Same as organization** unless this booth needs a different one). Every change there is saved with the one **Save changes** bar.

## Step 7: Pair the computer

1. Open the **Computer** tab and click **Pair a computer**.
2. The **Pair a computer** popup shows a 6-digit code and **Waiting...** with a countdown from 10 minutes. **Copy** puts the code on the clipboard; **New code** issues a fresh one. If your free trial is unused and no Pix Pro or Event Pass is free for the computer, the popup first offers **Start free trial** (your 3 days start when the computer connects) or **Pair without the trial**.

![Pair a computer popup with the 6-digit code, Waiting... with the countdown, Copy and New code](/img/docs/booth-pair-popup-code.webp)

3. On the booth PC, open the Pixture Photobooth app and enter the code on its **Pair this booth** screen, then tap **Pair**.
4. Back in the dashboard, the popup says "Pixture Photobooth paired!" and the page reloads.

If the popup shows "All N computers are in use" or "Pix Starter runs on one computer" instead of a code, every place on your subscription is taken. See [Add a Second Computer or Move Pix Pro](./add-or-move-a-computer.md).

## Step 8: Run a test photo session

1. On the booth, tap the Start screen to begin a session.
2. Pick a template, pose for the shots, choose a filter and continue to the Sharing screen.
3. Scan the QR code with your phone and check that the print comes out.

:::tip Testing with payment on
If **Payment on this booth** is on, either switch it off for the test or create a voucher under **Vouchers > + Create > Single Voucher** with **What is it?** set to **Staff pass**, and enter its code on the Payment screen.
:::

## Check It Worked

- The booth page header shows **Online** and the plan for the computer: **Pix Pro until** a date, **Trial until** a date, or Watermarked on Pix Starter.
- **Booths** lists the computer under **DEVICE** and the plan under **PLAN**.
- **Gallery** shows the test photos, and the dashboard home shows a banner saying your booth is live, with **View gallery**.
- **Health** lists the booth as Healthy, with its paper level and last seen time.

![Booth page of a paired booth showing Online, the Pix Pro badge, the property grid and the tab bar](/img/docs/booth-overview.webp)

## Tips

- **Next, get the booth computer ready** so the booth runs on its own once customers arrive:
  - [Make the Booth Start by Itself After a Power Cut](./start-after-a-power-cut.md): the computer powers on, signs in and opens the booth with nobody there.
  - [Lock the Screen to the Booth](./lock-the-screen.md): no taskbar, notifications or swipes on a touchscreen.
  - [Lock the Booth and Use the Operator Menu](./operator-menu.md): a PIN, and the pages you will use during a day of work.
  - [Get a Bright Live View with Flash](./bright-live-view-with-flash.md): only if you light with a flash.
- **Set up the booth in the dashboard before you go to the venue.** Templates, screen design and prices are all online; at the venue you only pair the computer and run a test.
- **Name booths after the place**, for example "Sunny Side Mall Kiosk 1". Reports, Health and partner statements use the name.
- **Keep one test voucher** (a staff pass) for checking a booth with payment on, so you never pay for your own test.
- **Run the test session with the real paper loaded.** It is the only way to see that the print size and alignment are right.

## Troubleshooting

| Problem | Why | Fix |
|---|---|---|
| The pairing code is refused | Codes expire after 10 minutes | Click **New code** and enter the new code |
| "All N computers are in use" or "Pix Starter runs on one computer" instead of a code | Every place on your subscription is active, or this is a second computer on Pix Starter | Unlink a computer on the Devices page, add a computer, or use an Event Pass. Pix Starter runs one computer |
| The booth shows Offline or Unknown | No contact from the computer in the last 12 minutes | Check the computer's internet connection and that the Pixture Photobooth app is running |
| Customers see no templates | Nothing is assigned on the Templates tab | Assign at least one template and click **Save Templates** |
| Every session is free | **Payment on this booth** is off, or the computer is on Pix Starter | Turn the switch on and connect a gateway; Pix Starter skips the Payment screen |
| Photos carry a Pixture watermark | The computer is on Pix Starter | Start the free trial or buy Pix Pro on the Devices page |

## Related

- [Booth Management](../dashboard/booth-management.md)
- [Booth Prices and Payment](../dashboard/booth-pricing.md)
- [Your First Photo Session](../getting-started/your-first-session.md)
- [Pair Your First Booth](../getting-started/pair-your-first-booth.md)
