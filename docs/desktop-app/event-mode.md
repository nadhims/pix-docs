---
sidebar_position: 5
title: Event Mode
description: How a computer runs the events made on the dashboard's Events page, from pairing or signing in to the event list, Launch event, Start Booth, the operator menu, the license and what happens when an event is archived.
tags: [desktop-app, events]
---

# Event Mode

Pixture Photobooth runs a computer in one of two setups. A **Kiosk** is one self-service photobooth: the computer is paired to a booth from the **Booths** page and runs that booth every day. An **Event computer** runs the events you make on the dashboard's [Events](../dashboard/events.md) page: between events it waits on its own list of your events, and you launch the one you are working today.

Event mode needs Pixture Photobooth 1.2.9 or later. This page describes 1.2.15 and later; update older computers first. See [Software Updates](./software-updates.md).

## Event Look and Session Flow (1.2.63+)

Starting with Pixture Photobooth 1.2.63, new events open in the **Light** look: bright studio paper, Outfit type, and sharp corners on photos. If your account has a [Brand](../dashboard/pix-design/brand.md), your Brand logo (shown on the Start and Sharing screens only), main colour, button style and fonts apply automatically. Pick **Light** or **Dark** for each event on the dashboard (Dark needs 1.2.66 or later).

- **Events made with an older look** (such as **Darkroom**) now show as **Dark**, or **Light** when the old look was light, keeping their text, logo and settings.
- **Older booth apps:** a computer running older than 1.2.63 shows the older **Darkroom** look until you update it, and 1.2.63 to 1.2.65 shows a Dark event in Light.
- **Event Decor:** on by default for new Light events, running after Filter on both **Photo** and **Studio** modes, with 24 stickers, 15 pen colours plus a colour wheel, and 8 fonts. In event Setup, you choose **Decorate** (**The print** or **Its own template**) and **Decor goes** (**On the print** or **Soft file only**).
- **AI photo review:** on Light events, phones, and tablets, guests confirm **"Keep this photo?"** before AI generation starts, so retaking a photo never uses an extra AI credit.

| | Kiosk | Event computer |
|---|---|---|
| Set up from | A booth's pairing code on the **Booths** page, or email sign-in and a booth from the list | An event's **Pair a computer** code, or email sign-in and **Event mode** |
| Runs | Its one booth | Whichever event you launch, one at a time |
| Without a license | Watermarked, or blocked on a Pix Pro account | Does not start sessions. There is no watermarked mode |
| Prices | The booth's prices on **Products** | The event's **Pay Per Session** setting |

An **Event Pass** is a license, not a setup: 24 hours of Pix Pro on one computer. It works on a Kiosk and on an Event computer alike. Buying one does not put a computer in Event mode.

## Putting a Computer in Event Mode

### With an Event's Pairing Code

1. On the dashboard, open the event and click **+ Pair a computer** on the **Setup** tab.
2. On the computer, enter the 6-digit code on the **Pair this booth** screen and tap **Pair**. On a computer that is already running, open the operator menu and use **Pair with a code** instead, so its Pix Pro moves with it.

The computer goes into Event mode and opens its event list with that event selected. Pairing does not start the event; you still launch it.

### With Email Sign-in

1. On the login screen, tap **Sign in with email instead** and sign in.
2. **Choose a booth** lists your free kiosk booths. Above them is the **Event mode** row: "Shows this account's events. Pick one to launch." Tap it.

The booth says "Switching to event mode..." and the event list opens. An account with no free kiosk booth, such as one that only runs events, still gets this page when the row is offered: the **Event mode** row alone, with **Back to sign-in**.

Whether the row is offered:

| Situation | What the picker shows |
|---|---|
| You have the **Manage events** permission and this computer is not a kiosk | The **Event mode** row |
| This computer is the kiosk on an active booth, in your account or any other | The row greyed out, under a red banner: "This computer is the kiosk at [booth]. To use it for events, open the menu → Pair with a code, with a code from the Events page." |
| You do not have the **Manage events** permission | No row, only booths. With no booths either, sign-in stops at "No booths found for this account" |

If the switch is refused, the banner reads "This computer is on a kiosk booth. Unlink it first.", "This computer doesn't match its record. Pair it with a code instead." or "Couldn't switch this computer to Event mode. Please try again."

### Going Back to Kiosk

Pair the computer with a booth's code from the **Booths** page (**Pair with a code** in the operator menu), or tap **Exit**, then **Sign out**, and pair or sign in to a booth. Pix Pro stays on the computer when you pair with a code. An Event Pass running on it is set aside for your next Event computer (see [Sign out](#exit-and-logout)); it never licenses a kiosk.

## The Event List

An Event computer stays signed in between events. When it is not running one, it opens on **Events**, in a normal window.

- **The list** groups your events under **Ongoing**, **Upcoming** and **Ended**, each with a count. An event is ongoing from its first date until 06:00 the morning after its last date, in your organisation's time zone; an event with no date is always ongoing. Each row shows a small preview of the event's start screen, the date and the town, plus **Last run here** for the event this computer launched last and **Not set up** for an event with no templates. Ended events stay on the list, and can be launched, until you archive them. "Events are created and edited on the dashboard. Archived events don't show here."
- **The card** on the right shows the selected event: a picture of its start screen, its date, time and venue, **Capture**, **Prints** and **Sharing**, the **Booth modes**, and its **Templates** with pictures. An event with no templates says "No templates yet" with **Add templates**, which opens the dashboard in your browser.
- **The top bar** has **Manage event**, which opens that event's page on the dashboard in your browser, and **Launch event**.
- **The line at the bottom** shows Internet, API and Uploads, a license badge (**No pass running**, or the same badge as the operator menu, such as **Event Pass until HH:mm** or **Pix Pro**), your email and the app version.

The list refreshes each time you come back to the window, so an event you just made on the dashboard appears. An empty account shows "No events yet".

## Launch an Event

1. Pick the event on the list.
2. Click **Launch event**. If your account has a **Menu Access PIN** (dashboard **Settings**), type it first.

The computer joins its own station for that event; Launch itself uses no license. Then:

- With an Event Pass or Pix Pro already running on this computer, the booth goes straight to the event's start screen, full screen.
- Otherwise the operator menu opens, so you can choose how to license it with **Start Booth**.

**Launch event** is greyed out with "Add templates on the dashboard first" for an event that has a photo mode and no templates. If the event was archived in the meantime, the list says "This event is no longer available." and reloads. A computer that has never loaded your account settings says "Connect to the internet to launch this event."

Several computers can run the same event: each one pairs or launches on its own and gets its own station.

## The Operator Menu on an Event Computer

On the start screen, open the menu with the lock button in the screen's corner: double-tap it, or, when your account has a Menu PIN, tap it and type the PIN. The hidden corner of the [Operator Menu](./admin-panel.md) works too.

The menu shows a small picture of the start screen, the event's name and "Event mode". Under it, the plan strip says what the computer runs on. Its button gets the license ready before you start:

| Strip | Button |
|---|---|
| "Event Pass", "Ends Sat 18 Oct, 14:32" and a countdown | **Add 24 hours** when you have an unused Event Pass, else **Get an Event Pass** |
| "Free trial", when it ends and a countdown | None |
| "You have a Pix Pro that no computer uses" | **Use your Pix Pro** |
| "Your free trial is running with no computer" | **Use your free trial** |
| "Your free 3-day trial is unused" | **Start free trial** |
| "You have N Event Passes" | **Use an Event Pass** |
| "An Event Pass removes it for 24 hours" | **Get an Event Pass** |

A computer on Pix Pro shows no strip. When a pass, the trial or Pix Pro has ended, the strip says so, with the button for the next step. Each button opens a popup first: nothing is spent until you confirm there.

The top bar has **Back to events** and **Start Booth**. The settings list is the same as on any computer: **Camera**, **Printer**, **Color grades**, **Capture**, **Hardware API**, **Admin Panel**, **Pair with a code**, **Updates** and **Exit**.

### Start Booth

**Start Booth** takes the booth to the event's start screen, full screen. It checks the license in this order:

1. An Event Pass or Pix Pro already running here: straight to the start screen.
2. No internet: "Connect to the internet to start the booth" shows under the strip. Nothing is used.
3. A Pix Pro in your account that is on no computer: it goes on this computer, no question asked, and the booth starts.
4. An unused Event Pass: "Start with an Event Pass?" shows when it would end and how many passes you have. Its **Start Booth** starts the pass; **Not yet** closes the popup. If the pass would end before your event starts, the booth says so first and offers **Use Test mode**, **Start the pass anyway** or **Not yet**. If a pass was set aside when another Event computer signed out, that one continues first, with its own end time.
5. Your free trial, still unused (booth 1.2.60 or newer): "Try Pix Pro free for 3 days" shows when it would end. "Once per account." **Start free trial** starts it on this computer; **Not yet** closes the popup.
6. Everything you have runs on another computer: **Computer limit reached**. [Move it here](./licence-on-the-booth.md#move-it-to-this-computer) or buy another.
7. Nothing: "Scan to get an Event Pass", with a QR code and a link to `pixture.io/licenses`. Leave it open: the booth checks every few seconds and moves on by itself once your purchase lands.

When a license has just started, the booth says so, for example "Event Pass activated", and then opens the start screen by itself.

A computer started this way comes back to the start screen after a restart or power cut, never to the menu.

### Test Mode

To try the event before the day, tap **Start test** on the yellow card in the operator menu. It runs one watermarked session and uses no Event Pass. See [Test Mode](./licence-on-the-booth.md#test-mode).

### Back to Events

**Back to events** takes the computer off its station and back to the event list. The event keeps running for any other computer on it, and the license stays on this computer for the next event you launch. Without a connection it stays put: "Couldn't leave the event. Check the connection and try again."

### Exit and Sign Out {#exit-and-logout}

**Exit** asks "Close the booth?" with **Exit app** and **Sign out**. Neither ends the event, and the booth never asks whether the event is over.

- **Exit app** closes the app. The computer stays signed in and reopens where it was: the start screen, the menu (behind the PIN) or the event list.
- **Sign out** (then the PIN if one is set) signs the computer out of Event mode and returns it to the login screen. Pix Pro goes back to your account. A running Event Pass leaves the computer but keeps its end time, and the next Event computer that uses **Start Booth** continues it.

## The License on an Event Computer

An Event computer runs on an Event Pass or Pix Pro and never watermarked. The badges, the warnings before a pass ends and the Devices page are the same as on any computer; see [Pix Pro on the Booth](./licence-on-the-booth.md).

- **When a pass runs out mid-event**, the next guest who taps start keeps the booth going: the booth puts a free Pix Pro on the computer, or else starts one of your unused Event Passes, with no question asked. When it next sits idle, a notice tells the operator, for example **New Event Pass started** with "Runs until … · 1 left". It does this only at a guest's tap, after checking that templates and the camera are ready, never on the idle screen.
- **When there is nothing to use**, or the booth is offline, the guest's tap opens the license screen instead ("Use an Event Pass for today?", **Use Pix Pro**, "Start your free trial?" with **Start free 3-day trial** while the trial is unused, or "No Event Passes left" with **Buy Event Passes** and **Recheck**). Its buttons sit behind the menu PIN. From booth 1.2.60 this also happens when the Event Pass or free trial on this computer has ended: an event computer never starts a watermarked, unpaid session. See [On an Event](./licence-on-the-booth.md#on-an-event).
- **Add 24 hours** on the menu's plan strip shows while an Event Pass runs on this computer and you have an unused one. It asks first, then uses that pass to add 24 hours and says "24 hours added". **Extend 24h** on the event page does the same from the dashboard.

## When an Event Is Archived or the Computer Is Removed

An Event computer is never stopped by the event's dates: an ended event keeps running on a computer that launched it until you archive it. The server's answer always waits for the booth to be idle on the start screen; a guest mid-session finishes first.

| On the dashboard | What the Event computer does |
|---|---|
| **Archive event**, or the event deleted | Stops taking new guests, then goes back to the event list, still signed in. **Start Booth** in the menu reads "This event was closed on the dashboard." |
| **Unlink** on the computer's row on the event page, or in its **Manage** menu on the **Devices** page | Leaves the event and signs out at its next idle moment. Pix Pro or the trial goes back to your account for the next computer you pair |
| **Remove** on the computer's menu on the **Devices** page | Signs out to the login screen |

## Payment

On an Event computer guests pay as the event says. With **Pay Per Session** on, the booth asks for the event's session price (or the mode's own price, when the event sets one per mode), with its packages and payment gateway, in a payment popup on the start screen. With it off, every session is free. The booth's own prices on Products, its **Payment** tab and the **Payment Screen** page of a UI project do not apply. See [Events](../dashboard/events.md) for the event's payment settings.

## Related

- [Events](../dashboard/events.md)
- [Event Start Screen](../dashboard/event-start-screen.md)
- [Pix Pro on the Booth](./licence-on-the-booth.md)
- [Operator Menu](./admin-panel.md)
- [Event Video Modes](./event-video-modes.md)
- [Computers and Pairing](../dashboard/device-management.md)
