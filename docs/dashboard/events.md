---
sidebar_position: 3
title: Events
description: Create an event for a wedding, expo or festival with its own dates, modes, start screen, outputs, pricing, templates and public album, pair the computers that run it, and let it run itself from creation to the day after its last date.
tags: [dashboard, events, album, event-pass]
---

# Events

An **event** is a booking: a set of dates, a client and a venue, with its own modes, outputs, pricing, templates, screen design and a public album of everything captured. You **pair the computers** that run it, straight from the event page. The event runs itself. It is **ONGOING** from the moment you create it and shows **ENDED** from 06:00 the morning after its last date (your organization's time). There is no Start or End button: an ended event can still be edited and paired until you archive it with **Archive event**.

![Events page with one ongoing event card](/img/docs/events-list.webp)

:::note Pixture Event
Events lives in the **Pixture Event** workspace. Pick it with the switcher at the bottom of the sidebar; opening Events switches to it for you. See [Pixture Event, Pixture Kiosk and Overview](./views.md).
:::

## The Events List

Each event is a card with its cover photo, name, client, venue, dates, status, a **Landscape UI** or **Portrait UI** chip, its computers, the session count and, for paid events, the revenue. The bar above it has a search box ("Search name, client, venue..."), **Day / Week / Month** pills, **Select** for bulk actions, **Delete** for the selected events, and **+ Create Event**.

## Creating an Event

**+ Create Event** opens one form. Your choices are on the left; the booth's own start screen for the event is on the right and follows what you type.

![New Event form with Details and Modes on the left and the booth's start screen on the right](/img/docs/event-create-form.webp)

| Section | What you set |
|---|---|
| **Details** | **Name**, **Date** (prefilled with today, one day or a range), **Start time** and **End time** (both optional), **Venue** and **Client** |
| **Modes** | What guests can make: **Photo** is on. See [Modes](#modes) |
| **Output** | What guests get: **Prints**, **GIF**, **Live photo** and **Singles**, all on |
| **Templates** | **Pick**: tick at least one template for guests to pick from. **Later**: create the event now and add one on the event page. A booth can't start a photo event without a template; an event with only **Video**, **360/Slow-mo** or **Photographer** doesn't need one |
| **Screens** | Nothing to set here: "Set up on the event page, after you create it." See [Event Start Screen](./event-start-screen.md) |
| **Price** | **Charge guests**: on, guests pay at the booth with the **Session price**, plus **Double session price**, **Group session price** and **Additional session price**, each behind its own switch and on only if you sell it; off, every session is free, for a hosted wedding or a sponsored booth. **Payment gateway**: leave it on **Organization default** unless the client needs another. Without a connected gateway, turning it on tells you to connect one first in **Settings > Payment Gateway** |

**Create Event** saves it and opens the event page with **Pair a computer** ready.

### Modes

:::tip Looking for the Pixture Event / Pixture Kiosk switcher?
That is a different thing. The switcher at the bottom of the sidebar changes which workspace you see (see [Pixture Event, Pixture Kiosk and Overview](./views.md)). The modes below are how the booth takes photos.
:::

Every new event gets the [event start screen](./event-start-screen.md): guests pick the mode on the booth every session. The form's **Modes** offers **Photo**, **Video**, **360/Slow-mo**, **Studio**, **Decor**, **Photographer** and **Mingle**. Pick one or more. Each one becomes a button on the start screen, and guests pick one every session. **Photographer** and **Mingle** are carried to guests and are not buttons (see [Photographer](#photographer) and [Mingle](#mingle)).

### Booth Mode (Older Events)

An event created before the start screen has **one booth mode**, changed with **Change** on the event page ("One mode per event. Booths pick it up at their start screen."). The picker groups the modes:

| Group | Mode | What guests do |
|---|---|---|
| Photo | **Photobooth** | Pick a template and shoot one photo per slot |
| Photo | **Studio** | A timer runs the session; guests shoot freely, then pick their photos. Needs a Studio UI project from Pix Design first |
| Photo | **AI Photobooth** | Marked **Soon** |
| Video | **Video** | Record a short clip with your overlay, for a video guest book. See [Event Video Modes](../desktop-app/event-video-modes.md) |
| Video | **360 Slow-mo** | Marked **Soon** |

### Photographer

**Photographer** is for a photographer who shoots each group: "A photographer shoots each group; every group gets its print and QR." It was called **Roaming** before. A Photographer computer skips the start screen and opens straight into shooting.

Turn it on under **Modes** on the Create Event form or with **Edit modes** on the event page, then set it on the **Photographer** tab:

| Setting | What it does |
|---|---|
| Print template | Pick one print template for the event, or **Camera photo**. Only photo print templates already on the event, with at least one photo slot, can be picked. **+ Manage Templates** adds templates to the event right there. **Camera photo** (the first tile) uses no template: each shot prints as the camera took it, fitted to the printer's paper. A DSLR photo fills 4x6 paper; on other sizes it can leave white edges. For strips, pick a template |
| **QR time** | How long the Share screen shows |
| **Auto print** | Prints each group once when it is saved |
| **Photographer computers** | Only when the event also has guest modes: tick the computers that go round with the photographer |

The tab shows a "!" with "Pick the template" when neither a template nor **Camera photo** is picked, or "Pick which computers shoot" when guest modes are on and no computer is picked. When Photographer is the event's only mode, every computer is a Photographer computer. A Photographer computer carries a **Photographer** badge in the Computers list. Phones and tablets can be Photographer computers. Photographer needs Pixture Photobooth 1.2.29 or newer (the event page warns about older computers).

On the booth:

- With a real camera (Canon, Sony, Nikon or Fujifilm) there is no live view. The template shows large with the next slot lit and a chip such as "Photo 1 of 3". The photographer shoots with the camera's own shutter.
- On a phone, tablet or webcam there is a live view, an on-screen shutter and a small template in the corner.
- After each shot, **Check it** shows the photo cropped as it sits in its slot, with **Retake** and **Use photo**, and no timer. Pressing the camera's shutter on Check it counts as **Use photo**, and the new shot goes to the next slot. **Start over** clears the group so far.
- After the last slot the group is composed into the template and saved as one session. Photographer sessions are free, with no payment. It is printed once if **Auto print** is on (this print counts toward the guest's print limit). Then the normal Share screen with the print animation and QR shows for the **QR time**.
- Shots taken while a group is saving or on the Share screen become the next group's first shots.
- Accepted shots survive a restart. After an app restart the group comes back at the next slot.

Without a template picked, the booth keeps the old single-photo behaviour: each photo is its own session with its own QR. Each photo shows **Retake** and **Use photo** and waits for the tap (Pixture Photobooth 1.2.73 or newer; older versions kept the photo after a few seconds).

### Mingle

**Mingle** is its own mode: "Carry the booth to your guests." It runs the Photo session (templates, filters, prints, share) on a computer you carry to your guests.

Turn it on under **Modes** on the Create Event form or with **Edit modes** on the event page. With Mingle on, the event has a **Template** tab (pick the guest templates as for Photo) and its own **Mingle** row under **Price per mode**. A package that Mingle leaves empty uses Photo's price for that package, then the event price.

Which computers mingle:

- When Mingle is the event's only guest mode, every computer mingles, except Photographer computers. The **Mingle** tab says "Every computer mingles. Turn on another mode to pick."
- When other guest modes are on, tick the computers under **Mingle computers** on the **Mingle** tab. Until you do, none mingle.
- A computer is Mingle or Photographer, never both. Picking it on one tab takes it off the other.
- Mingle computers carry a **Mingle** badge in the Computers list.

On the booth:

- A Mingle computer shows only Mingle, with no mode choice.
- Tapping the screen always counts down.
- The camera's own shutter always shoots right away, and cuts a running countdown short.
- A remote clicker (a Bluetooth or USB presenter key) follows the **Remote clicker** setting on the **Mingle** tab: **Shoots right away** (the default) or **Starts the countdown**. The tab's hint reads: "Your camera's shutter always shoots right away. Tapping the screen always counts down."
- A photo taken by a camera-shutter or clicker press has no Live photo clip for that slot. The still photo is fine. Live photo clips come from shots taken at the end of a countdown.
- **Decor after Photo** does not run on Mingle computers.
- Mingle works on phones and tablets too, with a tap and a countdown. The phone's volume key as a shutter is not supported yet.
- Sessions are recorded as Mingle sessions.

Mingle needs Pixture Photobooth 1.2.29 or newer. An older computer runs a Mingle event as plain Photo at Mingle's price.

On an older event, changing the booth mode keeps the paired computers paired. Each booth picks the new mode up the next time it shows its Start screen. If the event's screen design does not fit the new mode, the event switches to one that does (a Studio design for Studio, the Default Layout for Photobooth and Video) and says so.

### Output

**Output** is what guests get from a photo session, and it follows the booth mode. For photo modes, tick any of four, all on by default:

| Output | What it is |
|---|---|
| **Prints** | The printed strip or card from the booth's printer |
| **GIF** | The shots as a short looping animation to share |
| **Live photo** | A moving clip of each shot, like a phone Live Photo |
| **Singles** | The raw photos straight from the camera, without the template |

For Video the output is the video itself. Every computer paired to the event follows the event's outputs, whatever its booth had before.

## The Event Page

![Event page: name, date, ONGOING chip, FREE FOR GUESTS badge, Link Sharing switch, overview cards, Album, Setup and Report tabs](/img/docs/event-detail.webp)

The header shows the name, dates and times, the status chip (**ONGOING** from creation, **ENDED** after the last date, **ARCHIVED** once archived), a **PAID SESSIONS** or **FREE FOR GUESTS** badge, "for" followed by the client's name, the venue and **Edit**.

The overview cards count **Sessions**, **Prints**, **Revenue** (paid events only) and **Booths** (the event's computers), with an **Analytics** link to an activity chart and, when staff ran any, a "N staff sessions" chip ("Started by staff with the booth PIN. Not counted as a sale."); show the upload queue (**Uploaded**, **Uploading**, then "All photos uploaded"); and hold the **Link Sharing** switch with the album URL and **Copy**.

Link Sharing is on by default. The public album lives at `pixture.io/album/<slug>`; share the link or the QR with the client and their guests. It shows 48 files a page, with **Previous** and **Next**, and a menu to switch between **Prints**, **Live photos**, **Decor** and **Singles** when the album has more than one kind. Switch it off to make the album private. The booth always shows the album's QR code on the share screen.

The toolbar has **Download all** (every photo as one zip), **Embed** (an iframe snippet for the client's website), **Analytics** (sessions and prints by hour), **Slideshow** (a full-screen loop of the album, shown while sharing is on; see [Slideshow](#slideshow)), **Archive event** and **Delete Event**. **Archive event** is how you finish with an event: "Archived events leave every computer's list. Computers running it go back to their list."

![Embed modal for the public event album](/img/docs/event-embed-modal.webp)

## Where Each Setting Lives

Everything about an event is set on its event page: **Events**, then open the event. The booth's own menu only covers the camera, the printer and its **Capture** page.

| To change | Go to |
|---|---|
| The modes guests can pick | **Setup** tab > **Booth mode** > **Edit modes** |
| How Decor prints | **Edit modes**, under Decor |
| The start screen: background, text, logo, Gallery and lock buttons, colours | **Appearance** tab > **Edit appearance** |
| The countdown before each photo (1 to 10 seconds) | **Edit appearance** > **Countdown** |
| Session time, photo review time and note time | **Edit appearance** > **Timer** |
| Turning off Adjust your photos, Choose a filter or Retake | **Edit appearance** > **Steps** |
| The templates guests pick from | **Template** tab |
| The GIF frames guests pick from | **GIF template** tab |
| Mirroring photos, like a selfie | **Mirror** tab |
| Video settings and overlays | **Video** tab |
| 360/Slow-mo settings and overlays | **360/Slow-mo** tab |
| A photographer who shoots each group | **Photographer** tab |
| Carrying the booth to guests | **Mingle** tab |
| AI styles (Pix AI beta) | **AI** tab |
| The note template | **Decor** tab |
| The fonts guests can type their note with | **Decor** tab > **Text fonts** |
| What guests get: prints, GIF, live photo, singles | **Output** tab > **Change** |
| Auto print, max prints per session, the Print button on Share | The **Output** window, with **Prints** ticked |
| The album slideshow | **Slideshow** tab |
| Session prices, price per mode, payment gateway | **Edit** at the top of the event page |
| The public album link | The **Link Sharing** switch |
| The computers running the event | **Computers** card > **+ Pair a computer** |

On the booth, the **Capture** page shows the running event's Video and 360/Slow-mo settings, and a save there changes them on the event too. It has no photo countdown, session time or print settings: those are only on the event page.

## Tabs

### Album

Everything captured during the event, newest first, with a filter by computer, **Select** and **Delete**. "Photos are kept for 60 days." After that a session's files are deleted: its tile shows **Expired** (it can still be selected and deleted), and it leaves the public album and the guest's page. See [Gallery](./gallery.md).

### Setup

![Event Setup tab: the Computers card with a computer on an Event Pass, Booth mode with the Photo and Studio cards and Edit modes, the Appearance tab with Edit appearance, and the Preview](/img/docs/event-setup-computers.webp)

- Everything on this tab saves as you go; a small "Saving…" then "Saved" confirms it.
- **Setup progress.** What is left before the event is ready. Click a step to jump to the part of the page where it is done. The bar disappears once every step is done.
- **Computers.** Every computer paired to the event, with its state:

  | State | Meaning |
  |---|---|
  | **Pix Pro** | The computer runs on Pix Pro |
  | **Event Pass** with a countdown | An Event Pass is running; the countdown shows the hours left, and the info icon shows when it ends |
  | **Needs Pix Pro or Event Pass** | Paired, but it has no Event Pass or Pix Pro yet. The booth will not start sessions until it has one |
  | **On its event list** | The computer ran this event and is back on its event list, on no booth |
  | **Not paired** | A pairing code was made but no computer used it yet |

  Each row has **Extend 24h** (for a running Event Pass; with no unused pass it opens the Event Pass checkout), **Use Pix Pro** (on a **Needs Pix Pro or Event Pass** row, when a Pix Pro is free in your account) and **Unlink**. **Unlink** takes the computer off the event: it signs out at its next idle moment, and Pix Pro or the trial goes back to your account for the next computer you pair. It needs the **manage booths** permission. A **Not paired** row, named "Waiting for a computer", has **Show code**. Once a computer is paired, a line above the list says "This computer has an Event Pass or Pix Pro." (or "All N computers have an Event Pass or Pix Pro."), or "N computers need an Event Pass or Pix Pro." with **Get Pix Pro or an Event Pass**. On a multi-day event it counts an Event Pass per computer for each day left, so a computer with a running pass can still be counted as short.

  In a photo mode each row also says **Designs ready** when that computer has saved every design of the event, or **Downloading designs, 2 of 3** while it is still saving them. Check it before guests arrive. It needs Pixture Photobooth 1.2.87 or newer; an older computer shows nothing.

  ![Event Computers card: one computer needs an Event Pass or Pix Pro, with Use Pix Pro and Unlink on the rows](/img/docs/event-computers-unlink.webp)

  Before any computer is paired the card reads "No computers paired yet": "Pair the computers you'll run at this event. Each one needs an Event Pass or Pix Pro."
- **+ Pair a computer.** Opens the **Pair a computer** popup with "Enter this Pairing Code in Pixture Photobooth.", a 6-digit code, **Waiting...** with a countdown, **Copy**, **New code** and **Pair later**. A line under the code names the Event Pass or Pix Pro waiting for it, for example "You have Pix Pro or an Event Pass ready for a computer." A code is only given when an Event Pass or a spare Pix Pro is available for the computer: an unused Event Pass, or a Pix Pro that is on no computer. Otherwise:
  - **Your free trial is unused:** the popup first shows the **You have a 3-day free trial** card with **Start free trial**, **Get Pix Pro or an Event Pass** and **Later**; on your event day, an Event Pass or Pix Pro keeps the computer running.
  - **Your free trial runs on a booth computer and the event runs today:** the popup gives a code and names that computer, for example "Enter it on Studio PC. Its free trial runs this event." Enter the code on that computer to bring the trial to the event. Below it, "Using another computer? It needs an Event Pass or Pix Pro." with **Get Pix Pro or an Event Pass**.
  - **Your Pix Pro is on a computer at a booth or another event:** the popup gives a code and names that computer, for example "Enter it on Studio PC. Its Pix Pro comes along, and it leaves its current booth or event." You do not buy or unlink anything. Below it, "Using another computer? It needs an Event Pass or Pix Pro." with **Get Pix Pro or an Event Pass**.
  - **Nothing to use:** the popup says "Get Pix Pro or an Event Pass first": "To run this event, each computer needs an Event Pass or Pix Pro. Buy one, then pair here.", with **Get Pix Pro or an Event Pass**.

  After you pay, the dashboard brings you back to the event and the popup shows "Finishing your payment" until the license lands, then the code.

  ![Pair a computer popup on an event: the 6-digit code, Waiting... with the countdown, Copy, New code, "You have Pix Pro or an Event Pass ready for a computer." and Pair later](/img/docs/event-pair-popup-code.webp)

  ![Pair a computer popup when the free trial runs on Studio PC: "Enter it on Studio PC. Its free trial runs this event." and "Using another computer? It needs an Event Pass or Pix Pro."](/img/docs/event-pair-trial-computer.webp)

  A computer paired with an event's code goes into Event mode: it keeps a list of your events and runs whichever one you launch, until you archive it. See [Event Mode](../desktop-app/event-mode.md).
- **Booth mode** (every new event). The event's modes are cards with their picture and name; hover one for its one-line description. Clicking a card opens its settings tab and brings the tab bar to the top: **Photo** and **Studio** open **Template**, **Video** opens **Video**, **360/Slow-mo** opens **360/Slow-mo**, and **Photographer**, **Mingle** and **Decor** open their own tabs. **Edit modes** opens the **Booth mode** popup ("The modes guests pick from on this event's start screen."), where you tick modes on or off, choose how Decor prints (**Print with the note**, **No print, QR only** or **Decor after Photo**) and **Save**. One mode always stays on. The tabs under the cards:

  | Tab | What it holds |
  |---|---|
  | **Appearance** | The start screen, with **Edit appearance** and **Try it full screen**. See [Event Start Screen](./event-start-screen.md) |
  | **Template**, **Mirror**, **GIF template** | Photo modes: the templates, mirroring and the GIF frames (below) |
  | **Video**, **360/Slow-mo** | The video settings and each mode's Overlays list. See [Event Video Modes](../desktop-app/event-video-modes.md) |
  | **Photographer** | See [Photographer](#photographer) |
  | **Mingle** | See [Mingle](#mingle) |
  | **AI** | The AI styles guests pick from (accounts in the Pix AI beta) |
  | **Decor** | The **Decor template** guests write on, and the **Text fonts** they can type with (below) |
  | **Output** | The outputs, with **Change** when the event has a photo mode. With **Prints** ticked, the Output window also holds **Auto print**, **Max prints per session** (1 to 99 sheets, 2 by default; booths on app 1.2.37 or older stop at 10), **Show a Print button on Share** and **Price per extra print** (empty = guests stop at the limit; see [Extra prints](./event-start-screen.md#extra-prints)) |
  | **Slideshow** | How the album slideshow looks on a venue screen (while Link Sharing is on). See [Slideshow](#slideshow) |

  A tab that needs something shows a "!": **Template** until a template is added, **GIF template** while GIF is an output and no frame is ticked, **Output** when no output is on, **Photographer** until a template or **Camera photo** is picked (and, with guest modes on, a computer) and **Mingle** until a computer is picked to mingle (when other guest modes are on). The **Preview** card beside the tabs shows what the open tab sets.
- **Booth mode**, **Output** and **Appearance** (older events, created before the start screen). Each is a box showing the current choice, with **Change**. Appearance lists only screen designs made for the event's booth mode.
- **Template**, **Mirror** and **GIF template** (photo modes; the countdown before each photo and the session and note timers are set in **Edit appearance**, and on an older event the countdown is the one on the Capture page of the event's screen design in the UI Editor). **Template** reads "Assign at least 1 template. Until you do, guests at this event have nothing to pick." **Create new template** opens the create popup right on the event page, then the Template Editor. **Save** brings you back to the event with the design already added, and the pencil on its card opens it again. A design made this way belongs to the event: it is not in your library and never asks for booths. **Manage Templates** picks from your own templates; the popup's **Browse template packs** tile opens Pixture's free template packs ("Choose a template"), when packs are available: each pack brings its print layouts, a GIF overlay and a matching booth look. The event's template set is exclusive: the booth's own templates are not offered while the event runs. Templates a pack adds from the event belong to that event too. Sessions at events are left out of template usage rankings. Video shows its own settings instead; see [Event Video Modes](../desktop-app/event-video-modes.md). **Template** opens with "Which designs guests can pick at this event. Assign at least one: booths on this event offer only these, not their own library." and a **Preview** card on the right. **Mirror** is "Mirror captured photos": it mirrors the live preview and the saved result, like a selfie. It shows on, like the booths. Until you change it, each booth keeps its own **Mirror live view** setting; once you change it, every booth on a new event follows it.
- **GIF template.** The frames guests pick from on their photo page: "Pick up to 3. Guests choose one on their photo page." With no GIF templates yet, the tab shows "No GIF templates yet" and **Add a GIF template**; otherwise it shows your frames (a check marks each ticked one, up to 3) and an **Add GIF template** tile. Ticking none leaves the GIF without a frame. While the event runs, its frames replace the booth's own. See [GIF templates on the photo page](./pix-design/filters-and-overlays.md#gif-templates-on-the-photo-page). **Add a GIF template** opens a popup ("For this event only"): choose a transparent PNG (1280×720 or 720×1280, up to 10 MB), whose shape sets the orientation and whose file name fills **Name**, then **Add**. The frame belongs to this event: Pix Design and your other events never list it, and it is ticked for the event at once (after any frames already ticked). A frame that belongs to the event has a trash button: "Delete this GIF template? It comes off this event and its guests stop seeing it." Deleting it also takes it out of the event's video Overlays lists. Frames from Pix Design are deleted in Pix Design.

#### Decor

The **Decor** tab holds two things:

- **Decor template.** The design guests write their note on. **Default** is a lined page with their photo on top. It saves as you pick it.
- **Text fonts.** Guests can type on their note as well as draw. The row lists the fonts they get; click **Change** to pick them. The popup shows every font in its own typeface, built-in ones first, then **Your fonts**. Tick up to 8, and at least one. **+ Upload font** adds your own (WOFF2, WOFF, TTF or OTF, up to 4 MB) and ticks it. Click **Save** to keep the changes; **Cancel** leaves them as they were. A font you upload and save is kept for your other events too. An event where you change nothing offers four fonts: Caveat, Inter, Pacifico and Bebas Neue.

Typing on a note needs Pixture Photobooth 1.2.39 or newer. An older computer shows the pens only.

#### Slideshow

**Change** on the **Slideshow** tab opens the slideshow settings, with a live preview and **Open full screen**. New photos join the slideshow on their own.

| Setting | What it does |
|---|---|
| **Screen** | **Fit screen**, **16:9**, **9:16**, or **TV on side** for a screen turned on its side |
| **Background** | **Blurred** (the photo itself, blurred), **Solid** (one colour), **Glow** (a glow of the accent colour) or **Image** (your own background) |
| **Text & colour** | The text and accent colours, or **Match microsite**, and the slideshow font |
| **Caption** | The label ("Photo album" by default; empty hides it), the event name and the date, each with its own font and colour |
| **Show** | Which kinds play: **Prints**, **Singles**, **GIF** and **Live photo** |
| **Timing** | How long each photo stays on screen, 3 to 20 seconds (6 by default) |
| **On screen** | **Event name** and **QR to the album** |

**Save slideshow** keeps the changes.

### Report

Per-computer health for the event, with an Online or Offline badge and the app version: camera, printer, paper remaining, CPU temperature, memory, free storage, API latency, monitor, sessions, prints, active hours, incidents and the printer unit, followed by "Incidents during the event".

![Event Report tab](/img/docs/event-report.webp)

If your role can see Finance, the tab starts with the **Money** card: the event's booking fee, guest sales, costs and net profit. See [Booking Fees](./finance.md#booking-fees).

## Editing and Deleting

**Edit** opens the Edit Event modal with the name, client, dates, times, venue, Pay Per Session prices and, once Pay Per Session is on, the payment gateway. On a paid event with a start screen, **Price per mode** gives each mode its own price: **Single**, **Double** and **Group** for Photo, Studio and Decor, and **Single only** for Video, 360/Slow-mo and AI. "Leave empty to use the event price." A booth needs Pixture Photobooth 1.2.2 or newer for these prices; the event page warns about an older one, which sells every mode at the event price until you update it. It stays available after the event ends, until you archive it: give an ended event a new date and it opens again. Computers, booth mode, outputs, screen design and templates are changed on the Setup tab, which stays editable after the event ends, until you archive it. **Delete Event** on the event page, or **Select** then **Delete** on the list, works at any time, even while the event is live. Its computers leave it (an Event Pass or Pix Pro stays on them; an Event mode computer goes back to its event list) and the photos stay in your Gallery; only the event and its album go away.

## Licenses, Pricing and Transactions

- **Each computer on an event needs Pix Pro or an Event Pass**. An **Event Pass** is 24 hours of Pix Pro on one computer, starting when you use it at the booth. **Get Pix Pro or an Event Pass** opens a choice between **Event Pass** (for an event) and **Pix Pro** (for regular use), each with its own checkout on the [Devices](./billing.md) page. A computer without Pix Pro or an Event Pass stays paired but does not start sessions; there is no watermarked mode on an event.
- **At the booth**, a computer that needs Pix Pro or an Event Pass shows "Use an Event Pass for today?" with **Use Event Pass**, or **Use Pix Pro** if a Pix Pro is free in your account. See [Pix Pro on the Booth](../desktop-app/licence-on-the-booth.md).
- **Every Event Pass or Pix Pro in use?** **+ Pair a computer** gives a code for the computer that already has one: enter it there and it comes along. To use a different computer, click **Move it or buy another**, then **Move it to another computer**, and enter the code on the new one. You confirm on the new computer before anything moves, and the end time stays the same.
- **Testing before the day** needs no Event Pass: use [Test mode](../desktop-app/licence-on-the-booth.md#test-mode) on the booth.
- **Longer events.** When an Event Pass is running, **Extend 24h** on its row adds 24 hours from one of your unused Event Passes, or opens the Event Pass checkout if you have none.
- **Bringing a computer that already has Pix Pro**: click **+ Pair a computer** on the event and enter the code on that computer. It leaves its booth and runs the event on its own Pix Pro. In the Pixture Manager phone app, unlink the computer from its booth first.
- While the event runs, its session price, packages and gateway replace the booth's own. Tax, fees and currency stay the booth's. The booth shows the Payment screen when the event charges and skips it when the event is free.
- Photo sessions captured during the event carry an event chip on [Transactions](./transactions.md), so the client's takings are easy to pull out.
- **After the event.** The event shows **ENDED** from 06:00 the morning after its last date, but the dates never stop an Event mode computer: it stays signed in and keeps running the event it launched, and you can still pair computers to it, until you click **Archive event**. When the event is archived or deleted, or the computer is unlinked from the event page, the computer goes back to its event list, still signed in. A computer paired to an event before Event mode (an older station) still follows the dates: at 06:00 the morning after the last date it is unlinked and returns to its pairing screen. Each computer's Event Pass or Pix Pro stays on it.

## Related

- [Run an Event](../tutorials/run-an-event.md)
- [Devices](./billing.md)
- [Pix Pro on the Booth](../desktop-app/licence-on-the-booth.md)
- [Event Start Screen](./event-start-screen.md)
- [Event Video Modes](../desktop-app/event-video-modes.md)
- [Public Links](../reference/public-links.md)
