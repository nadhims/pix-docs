---
sidebar_position: 8
title: Pix Pro on the Booth
description: What the Pix Pro badge in the operator menu means, what watermarked and blocked look like on the booth, moving an Event Pass or Pix Pro to this computer, Test mode, how an event computer gets its Event Pass or Pix Pro, pairing with a code, the warnings before it ends, and what signing out does to Pix Pro.
tags: [desktop-app, pix-pro, event-pass]
---

# Pix Pro on the Booth

Pix Pro lives on the computer, not the booth profile, and the booth shows you its state in the operator menu. This page explains each badge value, what a watermarked or blocked computer does, how to use an Event Pass at the venue, the warnings before an Event Pass or trial ends, what happens offline, and what signing out does to Pix Pro. Buying and moving Pix Pro happens on the dashboard's **Devices** page; see [Computers and Pairing](../dashboard/device-management.md).

## The Badge

Open the operator menu (two taps on the top-right corner). The line at the bottom shows a plan badge, next to the account email:

| Badge | Meaning |
|---|---|
| **Pix Pro** | This computer holds a Pix Pro subscription place. Clean output. |
| **Trial until …** | The free 3-day trial is running on this computer. Clean output. |
| **Event Pass until HH:mm** | An Event Pass is running on this computer until that time. Clean output. |
| **Pix Starter** | No Pix Pro on this computer, or Pix Pro that ran out. The booth runs, everything carries the Pixture watermark. |
| **Blocked, all N devices active** | A Pix Pro account whose computer places are all in use. This computer cannot start sessions. |
| **Pix Pro ended, reconnect to check** | Pix Pro expired while the booth was offline. Watermarked until it can check in. From booth 1.2.60 it names what ended (for example **Free trial ended, reconnect to check**) and shows only when the booth has not checked in lately; otherwise the badge reads **Pix Starter**. |

The same states appear as the Plan badge on the dashboard's Booths list (a computer on Pix Starter reads **Watermarked** there) and in the Plan column of the Devices page.

## Watermarked

A watermarked computer keeps working: customers take photos, print and share. The Pixture watermark is placed on the photos, the prints, the GIFs and the videos. The Payment screen is skipped, so a watermarked booth cannot charge. Pix Starter is always watermarked; a computer on Pix Pro or an Event Pass becomes watermarked when that ends and the account has no free place to give it.

## Blocked

On a Pix Pro account, a computer without Pix Pro is blocked rather than watermarked: it refuses to start sessions and shows "Device limit reached". Customers see "Please call the operator." To free it:

1. On the dashboard, open **Devices**.
2. Either open **Manage** on a computer you no longer use and click **Unlink**, which frees its place, or click **Add a computer to Pix Pro** to buy another place.
3. The blocked computer picks up Pix Pro on its next check-in.

You can also do this from the booth with your phone. In the operator menu the plan strip says "This booth can't start". Tap **Fix this**, or **Start Booth**, then **Unlink a computer** or **Add another computer**, and scan the code. The booth notices the change by itself and says "Pix Pro activated".

## Move It to This Computer {#move-it-to-this-computer}

When every Event Pass or Pix Pro you have is running on another computer, **Start Booth** and the plan strip show **Computer limit reached**, with the computer it runs on.

1. Tap the button to move it to this computer. If more than one computer could give theirs, pick which one.
2. Check the confirmation: the other computer will stop, and the end time stays the same. Tap **Yes, move it**, or keep it where it is.
3. The booth says **Active now, no watermark**. Tap **Start Booth**.

You can move as often as you like. Moving never adds hours. The other computer finishes the session it is in and then stops taking new ones.

To run both computers at the same time, buy another Event Pass or add another computer instead. The same popup has the button.

An Event Pass running at an event cannot move to a computer in Kiosk mode. It can move to another event computer.

## Test Mode {#test-mode}

Test mode runs one full session, camera to print, without an Event Pass or Pix Pro. Use it to try your setup before the event day.

1. Open the operator menu and tap **Start test** on the yellow **Test mode** card. The card shows on a computer with no Event Pass, Pix Pro or free trial running.
2. Go through the session as a guest would. A thin yellow **Test mode** strip stays at the top. **Exit** on it ends the test.
3. The booth goes back to the operator menu. Start another test whenever you need one.

- The print and the photos carry the watermark.
- The guest's link works for 1 hour.
- No payment is taken, and the test is not counted in your sales, reports, Gallery or album.
- It never uses an Event Pass.

Test mode needs the latest Pixture Photobooth app: operator menu > **Updates**.

## Start a Trial, an Event Pass or Pix Pro at the Booth {#use-an-event-pass-on-this-computer}

The operator menu shows a **plan strip** under your booth's name, unless the computer already runs Pix Pro. It says what the computer runs on: "Event Pass" or "Free trial" with the end time and a countdown, "Photos have a watermark", what has ended, or "This booth can't start". Its button is the next step:

| Button | When it shows | What it does |
|---|---|---|
| **Use your Pix Pro** / **Use your free trial** | One in your account is on no computer | Asks first, then puts it here with **Turn it on** |
| **Start free trial** | Your free trial is unused, and no Event Pass or Pix Pro is waiting | Starts 3 days of Pix Pro on this computer. Once per account |
| **Get Pix Pro** | A computer in Kiosk mode | Shows a code to buy Pix Pro on your phone |
| **Use an Event Pass** | An event computer, and you have an unused pass | **Use 1 Event Pass** starts its 24 hours here |
| **Add 24 hours** | An event computer with a pass running, and you have an unused one | Uses one pass to run 24 hours longer |
| **Get an Event Pass** | An event computer with no pass left | Shows a code to buy one on your phone |
| **Fix this** | The computer is blocked | Shows how to free or add a computer. See [Blocked](#blocked) |

**An Event Pass on a computer in Kiosk mode:** tap **Get Pix Pro** (or **Fix this**), then the small link **Use an Event Pass (N left)** at the bottom of the popup. It shows when you have an unused pass. Then tap **Use 1 Event Pass**.

**Buying with the code:** scan it with your phone and pay there, or tap the link under it to open the page on this computer. Leave the popup open. The booth checks every few seconds and says "Pix Pro activated" or "Event Pass activated" by itself. If you buy Pix Pro while an Event Pass runs, it starts when the pass ends.

After that, tap **Start Booth** or **Back to menu**.

These buttons sit behind the menu PIN, so a customer cannot use up your Event Passes; the prompt on the Home screen is information only.

A computer on its free trial does not take an Event Pass: the trial already gives clean output, and your passes wait in your account for the next event.

Event Passes are bought on the Devices page: **Add computer**, then **Event Pass**, or **Buy Event Passes** on the **Event Passes** card.

## On an Event

A computer paired to an [event](../dashboard/events.md) never runs watermarked: it needs an Event Pass or Pix Pro before it can start sessions. Until it has one, the booth shows a start screen instead of Home:

- **"Use an Event Pass for today?"** when you have unused Event Passes ("You have 1 Event Pass."). Tap **Use Event Pass** to start one on this computer; its 24 hours start now. If those hours would end before your event starts, the booth warns you first and offers **Use Test mode**.
- **Use Pix Pro** when a Pix Pro in your account is on no computer ("Use Pix Pro for this event?"). The computer runs on it for as long as it is paired.
- **"Start your free trial?"** with **Start free 3-day trial** when your free trial is unused and no Event Pass or Pix Pro is waiting (booth 1.2.60 or newer).
- **"No Event Passes left"** when there is nothing to use. Scan the QR code to **Buy Event Passes on your phone**, then tap **Recheck**.

Both buttons sit behind the menu PIN. Once the computer has an Event Pass or Pix Pro, the booth goes to Home and the event page on the dashboard shows the computer as **Event Pass** with a countdown, or **Pix Pro**. A running Event Pass can be given 24 more hours from the dashboard with **Extend 24h** on the computer's row.

A computer in Event mode, which runs your events from its own event list, starts its Event Pass or Pix Pro with **Start Booth** or the plan strip in the operator menu instead. See [Event Mode](./event-mode.md).

## Pair With a Code

The operator menu has **Pair with a code**. Enter the 6-digit code from the dashboard (an event's **Pair a computer**, or a booth's pairing code) to move this computer there **without signing out**, so its Pix Pro stays with it. The app reloads on the new booth or event.

## Warnings Before It Ends

Sixty minutes and fifteen minutes before an Event Pass or the free trial ends, the booth shows a notice on the idle Home screen. When the time comes, a popup names exactly what ended, for example "Your Event Pass has ended", the free trial, or Pix Pro on this computer. Its **Manage devices** button shows a QR code to your Devices page so you can sort it out from your phone while standing at the booth.

From booth 1.2.60, when the free trial ends on a computer in Kiosk mode and there is nothing to use instead, the operator sees "Your free trial has ended" once, with "Get an Event Pass or Pix Pro on the Devices page of your dashboard." An event computer whose Event Pass or trial has ended stops starting sessions and asks for an Event Pass; it never runs watermarked. About a day before the trial ends, the account owner also gets one email, "Your free trial ends soon".

Two things never happen mid-session: a running photo session is never downgraded or stopped because Pix Pro changed, and a session that started clean finishes clean.

## Offline

The booth does not need the internet every day to keep Pix Pro, but it must check in with Pixture at least once every 30 days (from booth 1.2.61). After 30 days without a check-in, or if Pix Pro expires while the booth is offline, the booth turns watermarked rather than blocked and the badge reads "Pix Pro ended, reconnect to check". The dates follow Pixture's clock, so changing the computer's own clock does not extend Pix Pro. As soon as it reconnects it checks in, and a renewed subscription or a freed place clears the watermark on its own.

## Signing Out and Pix Pro {#logout-and-pix-pro}

**Exit**, then **Sign out** in the operator menu (plus the PIN if one is set) unlinks the computer from its booth:

- **Pix Pro** and the **free trial** return to your account, so the place is free for the next computer that pairs.
- **A running Event Pass leaves the computer but keeps running.** It waits in your account with its end time unchanged, and the next [Event mode](./event-mode.md) computer continues it when you press **Start Booth** (instead of spending a new pass). A computer in Kiosk mode cannot pick it up. Its 24 hours keep counting while it waits.

The same rule applies to **Unlink** on the dashboard (the booth's **Computer** tab, the Booths list, the event page or the Devices page), and to a replacement computer pairing with a new code: Pix Pro follows to the new computer. See [Add or Move a Computer](../tutorials/add-or-move-a-computer.md).

:::info
Say "computer" when talking to support: Pix Pro belongs to the computer, and a booth profile with no computer linked shows a dash instead of a badge.
:::

## Related

- [Computers and Pairing](../dashboard/device-management.md)
- [Add or Move a Computer](../tutorials/add-or-move-a-computer.md)
- [Plans](../pricing/plans.md)
- [Operator Menu](./admin-panel.md)
- [Event Mode](./event-mode.md)
