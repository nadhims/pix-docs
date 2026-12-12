---
sidebar_position: 3.5
title: Event Start Screen
description: Pick the modes guests can choose at your event and design the look of every guest screen, with the Light default look, Darkroom, Start layouts, background, text, logo, gallery and lock, colours, countdown and session timer, plus where print settings live.
tags: [dashboard, events, start-screen, booth-modes]
---

# Event Start Screen

Every new event gets a **start screen**. It is the first screen guests see on the booth. What you set in **Edit appearance** styles it and every other guest screen of the event, from the camera to Share (Pixture Photobooth 1.2.44 or newer). Your own custom UI projects, set on a booth, still work as before.

## Where to Set It Up

Create the event first. The create form asks which modes to offer; its **Screens** step only says "You set up the start screen on the event page, after you create the event." Then open the event page and, on the **Appearance** tab under Booth mode, click **Edit appearance**. **Try it full screen** previews the whole event. Step by step: [Design an Event Start Screen](../tutorials/event-start-screen.md).

Events created before the start screen keep working as they are, with one booth mode and a screen design.

## The Editor

**Edit appearance** opens the editor: a live preview of the booth with **Landscape** and **Portrait** switches, and a rail of settings on the side: **Modes**, **Background**, **Text**, **Logo**, **Gallery & lock**, **Colours**, **Countdown**, **Timer** and **Steps**. Click a part of the preview, like the title or the logo, to open its settings. **Preview** at the top tries the whole event full screen with your changes, saved or not. **Save** saves it. Booths pick it up for their next session: a booth waiting on its start screen right away, a booth in the middle of a session when that session ends.

## The Default Look

New events start on the **Light** look (Pixture Photobooth 1.2.63 or newer): bright studio paper, Outfit type, and sharp corners on photos. With your [Brand](./pix-design/brand.md) set up, a Light event picks up your Brand logo (shown on the Start and Sharing screens only), accent colour, and dark ink automatically.

Existing events stay on **Darkroom** (a warm red-brown gradient, prints on cream paper, the Bricolage Grotesque and Instrument Sans fonts, and a big number countdown) until you tap **Switch to Light** in **Edit appearance**. Switching is one click, and you can switch back any time by picking **Darkroom** under **Colours**. On Darkroom, an unstyled event with a Brand takes your Brand colours (a dark Brand gets a soft **Gradient** background; a light Brand keeps its light background).

Booths running Pixture Photobooth older than 1.2.63 automatically fall back to Darkroom so live events never break. Booths on 1.2.43 or older show the older event look.

Your first change in **Edit appearance** keeps the rest of the look as it is.

## Light, Dark or a UI Project

On the event page's **Appearance** tab, pick the event's look:

- **Light**: the bright studio look, the default for new events.
- **Dark**: the same screens in a dark style (Pixture Photobooth 1.2.66 or newer; older booths show it in Light).
- **UI project**: the event runs one of your UI projects instead of its start screen. Pick the project in the window that opens. Picking Light or Dark again brings the start screen back.

**Your design** shows when the event has its own look, like a photo background, its own colours or Darkroom.

On Pixture Photobooth 1.2.67 or newer, a Light or Dark event's Pick a frame, Capture, Adjust, Filter, Decor and Sharing are the pages of the event's UI project, with the event's colours, logo and timers on top. On 1.2.68 or newer, so are the Start screen (still showing what you set in **Edit appearance**) and the Mingle, Studio, AI, Video and Slow-mo sessions. Photographer keeps its own screens.

## Modes

The modes are **Photo**, **Video**, **360/Slow-mo**, **Studio**, **Decor**, **Photographer** and **Mingle**, plus **AI** for accounts in the Pix AI beta. Each one you turn on becomes a round button, and guests pick one every session, except **Photographer** and **Mingle**. They do not show as buttons to guests: a Photographer computer skips the start screen and opens straight into shooting, and a Mingle computer goes straight into Mingle (see [Photographer](./events.md#photographer) and [Mingle](./events.md#mingle)). The event page shows the modes you picked as cards under Booth mode; turn them on or off with **Edit modes** there (the editor's **Change modes on the event page** leads to it).

On Light events, **Event Decor** is on by default and runs after Filter on both **Photo** and **Studio** modes rather than as a separate mode button. You set **Decorate** (**The print** or **Its own template**) and **Decor goes** (**On the print** or **Soft file only**) on the event's Setup tab. See [Run a Decor Session](../tutorials/notes-session.md).

With **AI** on a Light event (as well as on phones and tablets), guests confirm **"Keep this photo?"** before AI generation starts, so retaking a photo never uses an extra AI credit.

**Photo**, **Studio** and **Decor** need at least one template on the event.

In the editor's **Modes** group:

- **Start shows**: **Mode buttons** (the default), a round button per mode, or **Templates**, where guests see the event's templates, filled with a sample photo, and tap **Start**. With two or more modes, guests pick the mode on the same screen.
- **Hint line** turns the small "Tap a mode to start" line above the buttons on or off.
- **Button style** sets the pictures on the mode buttons: **Illustration**, **Mono** or **Icon**, on both Start layouts. Click a mode's picture to use your own.
- **Button names** shows or hides the name under each mode button, on both Start layouts.

**Templates** needs Pixture Photobooth 1.2.44 or newer; an older booth shows the mode buttons.

## Look

### Background

Pick **Photo or video** (upload a JPG, PNG or WebP photo, or an MP4 or WebM video), **Colour**, **Gradient**, or **Live view**, where guests see themselves behind the buttons like a mirror.

- **Colour** is one flat colour.
- **Gradient** is a soft glow from a **Top** colour into a **Bottom** colour. The bottom one is also the Background colour under **Colours**. A booth on 1.2.43 or older shows the bottom colour on its own.
- With a photo, video or Live view, **Darken** (0 to 80%) keeps the words easy to read, and **Blur** (0 to 100%) softens the picture.

### Text

Three lines, in the screen's order: **Subtitle** (a lead-in such as "Wedding of"), **Title** and **Date**. Each line has its own switch (off hides it and keeps its words), font, size from 60% to 200%, and colour: **Auto** picks one that stays easy to read on your background, or set your own. **Use event date** fills the Date line from the event.

Pick a built-in font or upload your own (WOFF2, WOFF, TTF or OTF, up to 4 MB). Uploaded fonts are saved for your other events too.

### Logo

Upload a PNG, SVG or WebP; a see-through background looks best. **Position** is **Above**, **Instead** (of the title), **Corner**, **Bottom** or **Free**, where you drag it anywhere on the screen. **Size** goes from 60 to 320 px. On Light events, your Brand logo appears on the Start and Sharing screens only.

### Gallery & Lock

- **Gallery button**: guests can reopen photos taken on this booth during this event, to scan or print again.
- **Lock button**: "Always on". It opens the admin menu on the booth, behind the PIN. Pick its **Corner on the Start screen** and **Opacity** (20 to 100%).
- **During a session**: where the lock sits while guests take photos. **In the timer** (the default) puts it inside the time-left chip; **In its corner** keeps a separate lock button in its corner. With In the timer, **Timer** places the chip **Top right** or **Top centre**. Needs Pixture Photobooth 1.2.44 or newer.
- **Tags**: the words under the buttons. Switch **Gallery**, **Filter names** and **Scan QR and Print** off for a picture-only look. Mode names are **Button names** in the **Modes** group.

### Colours

Pick a theme: **Light**, **Your brand** (when your brand is set up), **Pixture**, **Forest**, **Ink blue**, **Plum**, **Cream** or **Darkroom** (which also sets its fonts and Gradient background). Or set your own **Primary**, **Secondary**, **Background** and **Mode circles** colours. Primary buttons can be **Gradient** or **Flat**.

### Countdown

The seconds the booth counts down before each photo, from 1 to 10. 3 seconds by default. Every booth running the event uses it, in place of the countdown in the booth's own UI Editor design. It is not in the booth's own menu.

### Timer

- **Session time**: how long guests have to take their photos: **Booth's own** (the session time from each booth's Pix Design layout), **No limit**, **60 s**, **90 s**, **2 min** or **3 min**. When time is up, the booth moves on with the photos taken.
- **Photo review** (with Photo, Decor or Mingle on): how long each photo stays on screen with Retake and Next before the booth moves on: **3 s**, **5 s**, **10 s**, **15 s** or **30 s**. 10 seconds by default.
- **Decor time** (with Decor on): how long guests have to write their note, from 30 seconds to 3 minutes. 90 seconds by default.

### Steps

Three switches for the Photo and Decor sessions, all on for a new event. Turn one off for quicker sessions:

- **Adjust your photos**: after the last photo, guests move, zoom and swap their photos. Off goes straight to the next screen.
- **Choose a filter**: guests pick a filter. Off keeps the photos as taken.
- **Retake**: a Retake button after each photo and on Adjust your photos. Off keeps every photo as taken.

Booths need Pixture Photobooth 1.2.24 or newer for these switches; an older booth keeps all three steps, and the event page names it.

## Printing

**Auto print**, **Max prints per session** (counted in sheets) and **Show a Print button on Share** are not part of the start screen design. Set them on the event page, in the **Output** window when **Prints** is ticked, or on the **Printing** line under Start screen when the event page has no Output window. **Show a Print button on Share** is on by default: "Guests can print again up to the limit. Turn off to only auto print."

**Price per extra print** (in the same Output window and Printing line) lets guests buy more prints after their free ones. Leave it empty to stop at the limit. See [Extra prints](#extra-prints).

### Extra prints {#extra-prints}

With a **Price per extra print** set, a guest who has used the prints included by **Max prints per session** sees **More prints** on the Share screen instead of "No prints left". It opens **Extra prints**: pick 1 to 8 copies, see the total, pay, and the copies print. Guests pay by QR (needs a payment gateway) or by Card or Cash (a card reader, coin or bill acceptor set up on that computer). The event Gallery sells extra prints too, for the session the guest reopened. It works with **Pay Per Session** on or off.

- The computer needs Pix Pro or an Event Pass. A Pix Starter computer keeps "No prints left".
- Booths on an older Pixture Photobooth keep "No prints left". Update the app to sell extra prints.
- Events that do not use the event start screen keep their current behaviour.
- A card reader that always charges one fixed price cannot charge a total that changes with the copies. See [Take Card, Coin and Cash Payments](../tutorials/connect-a-coin-or-card-reader.md).
- Sales show in Transactions as **Extra print** and count in the event's revenue.

## Payment and Staff

When the event takes payment, guests pay after tapping a mode, and turning payment on needs a session price. Each mode can have its own price; see [Editing and Deleting](./events.md#editing-and-deleting). Staff can start a free staff session with the booth PIN. It shows as **Staff** on Transactions, is counted in the event's "staff sessions" chip, and is never counted as revenue.

## Booths and Versions

Booths in the event pick up your changes for their next session. A booth needs Pixture Photobooth 1.2.1 or newer to show the start screen as designed, 1.2.2 or newer to charge each mode its own price (an older one sells every mode at the event price), 1.2.44 or newer for the Darkroom look, a Gradient background, the Templates Start and the lock in the timer, and 1.2.63 or newer for the Light look, Light Event Decor with stickers, and AI photo review. Booths running older than 1.2.63 automatically fall back to Darkroom so live events never break. The event page names each booth that needs an update, for example "Booth 1 runs an older Pixture Photobooth. Update it to show this start screen as designed." A booth older than 1.2.0 keeps running Photo strip from the event's default UI project. Update the app on any booth that should show the mode buttons.

## Related

- [Events](./events.md)
- [Event Video Modes](../desktop-app/event-video-modes.md)
- [Run an Event](../tutorials/run-an-event.md)
