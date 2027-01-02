---
sidebar_position: 6
title: Computers and Pairing
description: The Computer tab of a booth, pairing a computer with a 10-minute code, replacing a computer, and what Unlink and Remove do.
tags: [dashboard, computers, pairing]
---

# Computers and Pairing

Each computer running the Pixture Photobooth app is paired to exactly one booth with a code from the dashboard. Everything about the computer lives on the booth's **Computer** tab, in one card.

![Booth Computer tab with no computer: No computer yet, Pair a computer, and the open code with its countdown](/img/docs/booth-computer-card-unpaired.webp)

## Pair Your Booth First

A booth with no computer shows the status **No computer**, a dash for the plan and "No computer" in the grid. The first time you open it, a popup says "Pair your booth first: [booth name] has no computer yet." with **Pair a computer** and **Maybe later**.

## Pairing a Computer

1. Install the Pixture Photobooth app on the booth PC. See [Install the Pixture Photobooth app](../getting-started/download-desktop-app.md).
2. On the booth's **Computer** tab, click **Pair a computer**. The **Pair a computer** popup shows a 6-digit code with "Enter this Pairing Code in Pixture Photobooth.", **Waiting...** and a countdown from 10 minutes. Until the app is installed on one of your computers, the popup shows two steps instead: "Install Pixture Photobooth on the booth computer" with **Download for Mac** and **Download for Windows**, then "Open it and enter this code". Use **Copy**, or **New code** if it expires. If your free trial is unused and no Pix Pro or Event Pass is free for the computer, the popup first offers **Start free trial** or **Pair without the trial**.
3. Type the code on the booth's pairing screen.
4. The popup says "Pixture Photobooth paired!" and the page reloads. The computer downloads the booth's templates, screen design, filters and prices and goes to the start screen.

![Pair a computer popup: the 6-digit code, Waiting... with the countdown, Copy and New code](/img/docs/booth-pair-popup-code.webp)

If you close the popup before the code is used, the code stays open: the card shows it ("Code 181 122 · expires in 9:48"), and **Pair a computer** opens the same code again until it expires.

While one of your events runs today, the card and the popup add "Running an event? Pair from the event page." An event computer is paired from the event page instead. See [Events](./events.md).

On a Pix Pro account, a spare place on your subscription attaches itself at this first check-in, so the computer runs Pix Pro straight away. An Event Pass is never started automatically: use one at the booth when the day starts.

## The Computer Card

![Booth Computer card with a paired computer: Lobby PC, Online, Pix Pro until, Unlink and the open menu with Rename, Pair a different computer, Copy fingerprint and Remove](/img/docs/booth-computer-card-paired.webp)

The card shows the computer's name, whether it is **Online** or **Offline**, and its plan, for example "Pix Pro until 7 Jan 2027". Next to it:

| Button | What it does |
|---|---|
| **Unlink** | The computer leaves this booth. See below |
| **⋯** > **Rename** | Name it by place ("Mall Kiosk PC 2"); the Devices page lists it by this name |
| **⋯** > **Pair a different computer** | Opens the pairing popup for a new computer. The old one is unlinked when the new one enters the code |
| **⋯** > **Copy fingerprint** | Copies the computer's hardware id |
| **⋯** > **Remove** | Forgets the computer for good |

Unlink, Rename and Remove need the **manage booths** permission.

## Unlink or Remove

Only two actions take a computer away, and they mean the same on every page: the booth page, the Booths list, the event page and the Devices page.

| Action | What happens |
|---|---|
| **Unlink** | The computer leaves this booth or event and signs out at its next idle moment. Pix Pro from a subscription, or the free trial, goes back to your account for the next computer you pair. A running Event Pass keeps running with the same end time, and the next event computer that starts its booth continues it. Photo sessions already uploaded stay in your account |
| **Remove** | Forgets the computer for good and signs it out. Use it for a computer you have sold or scrapped. "This cannot be undone." Pix Pro on it can be reused, and a running Event Pass moves on the same way as with **Unlink** |

![Unlink confirm: It signs out at its next idle moment. Pix Pro goes back to your account for the next computer you pair. Cancel or Unlink](/img/docs/computer-unlink-dialog.webp)

Logging out of the booth does the same as **Unlink**. Unlink a computer before you sell it, repurpose it or send it for repair. A computer in Kiosk mode cannot continue a running Event Pass; only an event computer can.

## Replacing a Computer

1. Open the booth's **Computer** tab and click **⋯** > **Pair a different computer**. (Or click **Unlink** first, then **Pair a computer**.)
2. Enter the code on the new computer. The old computer is unlinked from the booth.

The booth's settings live in the dashboard, not on the computer, so the new machine is identical after pairing. Pix Pro from a subscription or the trial reaches it at its first check-in. A running Event Pass waits for the next event computer that starts its booth. Replacing a booth PC always works, even on Pix Starter.

## One Computer per Booth

Two computers cannot be paired to the same booth at once. Pairing a new one takes the booth from the old one.

## When Pairing Is Refused

- **Pix Starter runs one computer.** Once one booth has a paired computer, **Pair a computer** on a second booth says "Pix Starter runs on one computer: Add Pix Pro to pair a second computer." with **Buy Pix Pro** and **Manage computers**. It does not offer the free trial there. Add Pix Pro or an Event Pass first.
- **Pix Pro with every computer in use.** The popup says **Computer limit reached** and names the computer. Click **Move it to another computer** for a code to enter on the new computer, or **Add another computer**. You confirm on the new computer before anything moves. If nothing can move, it says "All N computers are in use" instead: unlink a computer on the [Devices](./billing.md) page, or add one there, then pair again. If you hold an unused Event Pass, the computer pairs anyway and waits, blocked, until you use the Event Pass on it at the booth.
- **Event booths** are never refused at pairing. An event computer never runs watermarked: it starts sessions only once it has an Event Pass or Pix Pro. See [Events](./events.md).

:::caution Pix Pro never moves from the booth
Taking Pix Pro off one computer and giving it to another happens only on the dashboard: **Unlink** the first, and the next computer you pair picks it up. The booth's operator menu can use an Event Pass, but only for the computer it runs on.
:::

## Related

- [Devices](./billing.md)
- [Add or Move a Computer](../tutorials/add-or-move-a-computer.md)
- [Pix Pro on the Booth](../desktop-app/licence-on-the-booth.md)
- [Offline Mode](../desktop-app/offline-mode.md)
