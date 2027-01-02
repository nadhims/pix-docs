---
sidebar_position: 11
title: Operator Menu
description: How to open the booth's hidden operator menu, protect it with a PIN, read what it says about the camera, printer, paper and plan, and use each of its pages including the Admin Panel.
tags: [desktop-app, admin, settings, operator]
---

# Operator Menu

Every booth-side setting sits behind a hidden operator menu so customers never see it. This page shows how to open it, what the Menu page itself tells you, and what each of its sub-pages does, with a link to the page that covers each in depth. The Admin Panel, the upload queue, print history and app controls are described in full here.

## Opening the Menu

1. Tap the top-right corner of the screen twice within three seconds. The zone is 120 by 120 pixels and carries a faint lock icon. To move it to another corner, set **Lock button** on the Start screen in the Pix Design UI Editor. It works on Home, Tutorial, Payment, Template Selection, Capture, Pool Assignment, AI, Filter and Sharing.
2. If the booth has a PIN, the **Enter Admin PIN** pad appears. Type the PIN. A wrong one shows "Incorrect PIN".

Set the PIN in the dashboard under **Booths > booth > Settings > Menu PIN** (4 to 8 digits, **Set PIN**, **Change**, **Disable**). A booth without one shows the notice "Your admin menu is not PIN-protected. Set a PIN in Dashboard > Booths > Settings…". Set a PIN on every booth in a public place.

On the Login screen, before pairing, five taps within two seconds on a hidden area open the Admin Panel directly.

## The Menu Page

The Menu page has a bar at the top with **Start Booth**, your booth and its checks in the middle, the settings list on the right and a status line at the bottom.

This page describes Pixture Photobooth 1.2.89 on a computer. An older version has the same settings under longer names, such as **Camera Settings** and **Printer Settings**. Phones and tablets have their own, shorter menu.

### Top bar

**Start Booth** is in the corner: it goes back to the customer screens. On a computer in Event mode, **Back to events** is next to it. See [Event Mode](./event-mode.md).

If the computer is blocked, **Start Booth** opens **Computer limit reached** or "All N computers in use" instead. See [Pix Pro on the Booth](./licence-on-the-booth.md#blocked).

The yellow **Test mode** card shows while no Event Pass, Pix Pro or free trial runs on this computer. **Start test** runs one watermarked session. See [Test Mode](./licence-on-the-booth.md#test-mode).

### Your booth, its plan and its checks {#the-ready-card}

At the top is a small picture of what customers see first, the booth's name, "Kiosk mode" (or the event's name and "Event mode") and pictures of its templates.

**The plan strip** is under it, unless the computer runs Pix Pro. It says what the computer runs on, for example "Event Pass" with the time left, or "Photos have a watermark", and has one button for the next step, such as **Start free trial** or **Get Pix Pro**. See [The Plan Strip](./licence-on-the-booth.md#use-an-event-pass-on-this-computer).

**Three cards** show what a session needs. A green check means it is fine. Red with a warning sign means it needs you. Tap a card to open the page or popup that fixes it.

| Card | What it says |
|---|---|
| **Camera** | The camera's name, or "Not connected" with **Connect** |
| **Printer** | The selected printer, "Not selected" with **Choose**, or "Prints are off" |
| **Paper** | "About N of N left", or "Not counted yet" with **Set count**. When it is low, "Probably out" or "The printer ran out", the card is red with **New roll**. Only when the booth prints and a printer is selected. See [Paper Counter](./printer-setup.md#paper-counter) |

**Anything else that needs you** is a line under the cards:

| Line | What it says |
|---|---|
| **Session price** | "No price set, so sessions run free." |
| **Payments** | "No payment gateway is connected, so paid sessions cannot charge." |
| **Storage running low** / **Storage almost full** | "N GB free. Photos and printing can fail when the disk is full.", with **Free Up Space**. Shows below 3 GB free, and says "almost full" below 1 GB |
| **Clock** | "This computer's clock is … behind" (or ahead). "Fix the date and time in the system settings. Photos and payments are timed by it." Shows when the clock is more than 2 minutes off |
| **Color grading** | "Grain, vignette and sharpening need graphics acceleration" |
| **Menu PIN** | "Your admin menu is not PIN-protected. Set a PIN in Dashboard > Booths > Settings to prevent unauthorized access." Can be dismissed |
| **Layout** | "You're using the default Pix Starter layout. Customize your booth's appearance in Pix Studio." On Pix Pro, until dismissed |

When a new version has been downloaded, "Version … is ready" with **Update** shows at the top. See [Software Updates](./software-updates.md).

At the bottom, a banner has a QR code for the Pixture Manager app, to see your booths on your phone. Tap the X to hide it on this computer.

### Settings list {#settings-column}

| Button | What it opens |
|---|---|
| **Camera** | The camera, its exposure, zoom, turn, mirror, hand signs, and a test photo. See [Camera Settings](./camera-setup/camera-settings.md) |
| **Printer** | The printer, paper, copies, position of the print, test print. See [Printer Setup](./printer-setup.md) |
| **Color grades** | One color look for every photo. See [Color grades](../dashboard/pix-design/color-grades.md) |
| **Capture** | Video and 360 slow-mo settings for a running event. See [Event Video Modes](./event-video-modes.md) |
| **Hardware API** | Local API, CASH-Interface2 F13, keyboard coin input. See [Hardware Payments](./hardware-payments.md) |
| **Admin Panel** | Language, start on boot, uploads, print history, preflight check. See below |
| **Pair with a code** | Moves this computer to another booth or event without signing out, so its Pix Pro moves with it. After the PIN, if one is set, type the 6-digit code on **Enter pairing code**. A wrong code shows "That code didn't work. Check it, or make a new one on the dashboard." The app then reloads on the new booth or event |
| **Updates** | The version, and a check for a new one. See [Software Updates](./software-updates.md) |
| **Exit** | The Exit popup, below |

On a phone or tablet the menu is shorter: camera, printer once printing is available, **Send logs to Pixture**, the Event Pass button, pairing and signing out.

### The Exit popup {#the-exit-card}

**Exit** asks "Close the booth?":

- **Exit app**: closes the app.
- **Sign out**: unlinks the computer from the booth. If the menu has a PIN, type it to confirm. What this does to Pix Pro and an Event Pass is on [Pix Pro on the Booth](./licence-on-the-booth.md#logout-and-pix-pro).

To stay in the menu, tap the X, tap outside the popup or press Esc.

### Status line {#footer}

At the bottom of the menu, left to right:

- **Internet: Online** or **Internet: Offline**.
- **API:** the server's response time, for example "API: 120ms", or "API: Offline".
- **Uploads:** "N waiting" while photos are still queued, or "up to date". See [Offline Mode](./offline-mode.md).
- The plan badge: **Pix Pro**, **Pix Starter**, **Trial until …**, **Event Pass until …**, **Blocked, all N devices active** or **Pix Pro ended, reconnect to check**. Shortly before a license ends it reads **Event Pass ends at …**, **Trial ends at …** or **Pix Pro ends …**; the last one also shows when the card payment for Pix Pro did not go through. See [Pix Pro on the Booth](./licence-on-the-booth.md).
- The account email and the app version, for example "Version 1.2.90". Support will ask for that version.

Something that is wrong is red with a warning sign.

## The Admin Panel

From the top:

- **Info strip**: the booth, organisation and device IDs. Support may ask for the device ID; it is also on the booth's Computer tab in the dashboard.
- **Language**: the language of the staff screens on this computer, one of 15, or **Same as your account**. Guest screens keep the design's language. Needs Pixture Photobooth 1.2.90 or newer. See [Staff screens in another language](../tutorials/country-currency-language.md#staff-language).
- **Start on boot**: launches the app when the computer starts, so a booth recovers from a power cut on its own. It is on by default. Turn it off here to stop the app opening at startup: the app writes this choice into the Windows Startup list or macOS Login Items every time it opens, so removing it there alone does not last.
- **Graphics acceleration**: **Auto**, **On** or **Off**. Tap **Restart to apply** after a change.
- **Uploads**: the sessions of **Today**, **Yesterday**, **Last 7 days** or **All time**, counted as **Uploaded**, **Uploading**, **Waiting** and **Failed**. **Upload now** sends what is waiting. **Clean storage** removes the photo files kept on this computer. **Retry failed** and **Clear failed** appear when anything has failed. See [Offline Mode](./offline-mode.md).
- **Print history**: recent sessions, each with **Print again**. Use it after "Print issue, photo saved." or when a customer asks for another copy.
- **Preflight Check**: runs the booth's own checks (camera, printer, connection, and whether every design is saved on the booth) and reports what is not ready. Run it before opening.
- **Back to Menu**.

## Leaving the Menu

Tap **Start Booth**. The booth returns to the Home screen and nothing from the menu is visible to customers. A session that was running when you opened the menu is not affected by anything you changed; changes apply from the next session.

:::tip
Two taps top-right, PIN, **Admin Panel**, **Print again** is the fastest reprint. Teach it to whoever staffs the booth.
:::

## Related

- [Pix Pro on the Booth](./licence-on-the-booth.md)
- [Offline Mode](./offline-mode.md)
- [Booth Management](../dashboard/booth-management.md)
- [Software Updates](./software-updates.md)
- [Event Mode](./event-mode.md)
- [Lock the Booth and Use the Operator Menu](../tutorials/operator-menu.md)
