---
sidebar_position: 8
title: Pix Pro on the Booth
description: What the Pix Pro badge in the operator menu means, what watermarked and blocked look like on the booth, how an event computer gets its Event Pass or Pix Pro, pairing with a code, the warnings before it ends, and what Logout does to Pix Pro.
tags: [desktop-app, pix-pro, event-pass]
---

# Pix Pro on the Booth

Pix Pro lives on the computer, not the booth profile, and the booth shows you its state in the operator menu. This page explains each badge value, what a watermarked or blocked computer does, how to use an Event Pass at the venue, the warnings before an Event Pass or trial ends, what happens offline, and what Logout does to Pix Pro. Buying and moving Pix Pro happens on the dashboard's **Computers** page; see [Computers and Pairing](../dashboard/device-management.md).

## The Badge

Open the operator menu (two taps on the top-right corner). The footer shows the booth name, the account email and a plan badge:

| Badge | Meaning |
|---|---|
| **Pix Pro** | This computer holds a Pix Pro subscription place. Clean output. |
| **Trial until …** | The free 3-day trial is running on this computer. Clean output. |
| **Event Pass until HH:mm** | An Event Pass is running on this computer until that time. Clean output. |
| **Watermarked** | Pix Starter, or Pix Pro that ran out. The booth runs, everything carries the Pixture watermark. |
| **Blocked, all N devices active** | A Pix Pro account whose computer places are all in use. This computer cannot start sessions. |
| **Pix Pro ended, reconnect to check** | Pix Pro expired while the booth was offline. Watermarked until it can check in. From booth 1.2.60 it names what ended (for example **Free trial ended, reconnect to check**) and shows only when the booth has not checked in lately; otherwise the badge reads **Watermarked**. |

The same states appear as the Plan badge on the dashboard's Booths list and in the Plan column of the Computers page.

## Watermarked

A watermarked computer keeps working: customers take photos, print and share. The Pixture watermark is placed on the photos, the prints, the GIFs and the videos. The Payment screen is skipped, so a watermarked booth cannot charge. Pix Starter is always watermarked; a computer on Pix Pro or an Event Pass becomes watermarked when that ends and the account has no free place to give it.

## Blocked

On a Pix Pro account, a computer without Pix Pro is blocked rather than watermarked: it refuses to start sessions and shows "Device limit reached". Customers see "Please call the operator." To free it:

1. On the dashboard, open **Computers**.
2. Either open **Manage** on a computer you no longer use and click **Unlink**, which frees its place, or click **Add a computer to Pix Pro** to buy another place.
3. The blocked computer picks up Pix Pro on its next check-in.

Only the dashboard moves Pix Pro between computers. There is nothing on the booth that takes Pix Pro from another computer.

## Use an Event Pass on This Computer

When the computer is watermarked or blocked, the operator menu shows **Use an Event Pass on this computer**. Tap it to start one of your unused Event Passes on this computer for the next 24 hours. From booth 1.2.60 the button is named after what it will use: **Start free trial** (your trial is unused), **Use an Event Pass**, **Use your free trial** (your trial waits in your account), **Activate Pix Pro**, or **Get Pix Pro or an Event Pass** when there is nothing to use. The button sits behind the menu PIN, so a customer cannot use up your Event Passes; the prompt on the Home screen is information only.

A computer on its free trial does not take an Event Pass: the trial already gives clean output, and your passes wait in your account for the next event.

Event Passes are bought on the Computers page: **Add computer**, then **Event Pass**, or **Buy Event Passes** on the **Event Passes** card.

## On an Event

A computer paired to an [event](../dashboard/events.md) never runs watermarked: it needs an Event Pass or Pix Pro before it can start sessions. Until it has one, the booth shows a start screen instead of Home:

- **"Use an Event Pass for today?"** when you have unused Event Passes ("You have 1 Event Pass."). Tap **Use Event Pass** to start one on this computer; its 24 hours start now.
- **Use Pix Pro** when a Pix Pro in your account is on no computer ("Use Pix Pro for this event?"). The computer runs on it for as long as it is paired.
- **"Start your free trial?"** with **Start free 3-day trial** when your free trial is unused and no Event Pass or Pix Pro is waiting (booth 1.2.60 or newer).
- **"No Event Passes left"** when there is nothing to use. Scan the QR code to **Buy Event Passes on your phone**, then tap **Recheck**.

Both buttons sit behind the menu PIN. Once the computer has an Event Pass or Pix Pro, the booth goes to Home and the event page on the dashboard shows the computer as **Event Pass** with a countdown, or **Pix Pro**. A running Event Pass can be given 24 more hours from the dashboard with **Extend 24h** on the computer's row.

A computer in Event mode, which runs your events from its own event list, starts its Event Pass or Pix Pro with **Start Booth** in the operator menu instead. See [Event Mode](./event-mode.md).

## Pair With a Code

The operator menu has **Pair with a code**. Enter the 6-digit code from the dashboard (an event's **Pair a computer**, or a booth's pairing code) to move this computer there **without logging out**, so its Pix Pro stays with it. The app reloads on the new booth or event.

## Warnings Before It Ends

Sixty minutes and fifteen minutes before an Event Pass or the free trial ends, the booth shows a notice on the idle Home screen. When the time comes, a popup names exactly what ended, for example "Your Event Pass has ended", the free trial, or Pix Pro on this computer. Its **Manage devices** button shows a QR code to your Computers page so you can sort it out from your phone while standing at the booth.

From booth 1.2.60, when the free trial ends on a computer in Kiosk mode and there is nothing to use instead, the operator sees "Your free trial has ended" once, with "Get an Event Pass or Pix Pro on the Computers page of your dashboard." An event computer whose Event Pass or trial has ended stops starting sessions and asks for an Event Pass; it never runs watermarked. About a day before the trial ends, the account owner also gets one email, "Your free trial ends soon".

Two things never happen mid-session: a running photo session is never downgraded or stopped because Pix Pro changed, and a session that started clean finishes clean.

## Offline

The booth does not need the internet every day to keep Pix Pro, but it must check in with Pixture at least once every 30 days (from booth 1.2.61). After 30 days without a check-in, or if Pix Pro expires while the booth is offline, the booth turns watermarked rather than blocked and the badge reads "Pix Pro ended, reconnect to check". The dates follow Pixture's clock, so changing the computer's own clock does not extend Pix Pro. As soon as it reconnects it checks in, and a renewed subscription or a freed place clears the watermark on its own.

## Logout and Pix Pro

**Logout** in the operator menu (a double-click, plus the PIN if one is set) unlinks the computer from its booth:

- **Pix Pro** and the **free trial** return to your account, so the place is free for the next computer that pairs.
- **A running Event Pass leaves the computer but keeps running.** It waits in your account with its end time unchanged, and the next [Event mode](./event-mode.md) computer continues it when you press **Start Booth** (instead of spending a new pass). A computer in Kiosk mode cannot pick it up. Its 24 hours keep counting while it waits.

The same rule applies to **Unlink** on the dashboard (the booth's **Computer** tab, the Booths list, the event page or the Computers page), and to a replacement computer pairing with a new code: Pix Pro follows to the new computer. See [Add or Move a Computer](../tutorials/add-or-move-a-computer.md).

:::info
Say "computer" when talking to support: Pix Pro belongs to the computer, and a booth profile with no computer linked shows a dash instead of a badge.
:::

## Related

- [Computers and Pairing](../dashboard/device-management.md)
- [Add or Move a Computer](../tutorials/add-or-move-a-computer.md)
- [Plans](../pricing/plans.md)
- [Operator Menu](./admin-panel.md)
- [Event Mode](./event-mode.md)
