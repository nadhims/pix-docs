---
sidebar_position: 5
title: Capture Modes
description: How the booth takes the photos, what can trigger a shot, the Session Time countdown, the Preview Cards block, and the outputs a session produces.
tags: [desktop-app, photo-session, capture, gif, live-photo, composite]
---

# Capture Modes

The Capture screen is where the photos are taken: a countdown, a shot for each slot in the chosen template, and a quick review after each one. This page explains what triggers a shot, how the countdown and the Session Time work, what the Preview Cards block shows, and which outputs the booth makes from the session. Capture settings are page settings on the **Capture** tab of the UI Editor, not on the booth.

## The Countdown

When a shot is triggered, the booth counts down on the live view and fires the camera. The countdown length and how it looks are set on the Capture page in the UI Editor. At an event, the event's own Countdown is used instead: on the event page, **Edit appearance** > **Countdown**. If the camera is still starting, the booth waits on "Camera is warming up" rather than firing blind; after 30 seconds without a camera it shows "Camera not responding / Returning to home..." and ends the session. If no frame arrives within 15 seconds of a shot, the customer sees "Hmm, the camera didn't respond — let's try again" and the booth retries that slot.

## What Triggers a Shot

The **Starts with** dropdown under **Camera trigger** on the Capture page (also on the Live View block panel) decides how the first shot starts:

- **Tap**: the customer taps the screen. The default for a photobooth.
- **Shutter button**: an on-screen shutter button in your design.
- **Camera shutter**: the physical shutter button on a Canon body, for a photographer-run booth.
- **Auto**: every slot starts on its own. Photobooth mode only.

**Tap once, the booth runs the rest.** On a multi-slot template only the first shot waits for the trigger; slots 2 onwards start their own countdown after each review, unless you turn that off in the trigger panel. A remote plugged into the booth (Space, S, Page Up, Page Down or F13) also takes a shot when the matching key trigger is on.

**In Mingle sessions** (an event mode where the operator carries the booth to guests), tapping the screen counts down, the camera's own shutter shoots right away, and the remote keys follow the Mingle **Remote clicker** setting. See [Mingle](../../dashboard/events.md#mingle).

## Session Time

The Capture page has a **Session Time** setting: a countdown for the whole session that starts at the first shot, with or without a timer on screen. When it runs out the booth does what the setting says, for instance moving on with the photos it has. Add a **Session Timer** block if you want the customer to see it; the block only displays the time, always as MM:SS, and never changes the limit. When the time reaches zero the Retake button disappears from Review.

## Preview Cards

The **Preview Cards** block (version 1.1.114 or newer) shows one square card per template slot, numbered while empty and filled as each shot lands, with the current slot ringed. It scrolls when a design has many slots. Customers can see at a glance how many shots are left.

## Per-shot Review

After each shot the booth shows the photo with **Next** and **Retake**. This is also where the customer scales, mirrors or moves the photo within its slot. See [Review and Adjust](./review-and-adjust.md).

## What a Session Produces

One session makes up to four outputs. Which ones are made is set per booth under **Booths > booth > Settings > Photos & sharing**:

| Output | Switch | What it is |
|---|---|---|
| Composite | **Print** and always shared | The photos laid into the template, printed and shared |
| Singles | **Single photos** | Each shot as its own photo on the share page |
| GIF | **GIF** | An animation that cycles through the shots. Guests pick its frame (GIF template) on their photo page |
| Live photo | **Live Photo** | A short clip built from the live view around each shot, laid into the template |

The number of shots is the template's slot count, minus any slot set to **Copy of** another slot: a 2-up strip with 6 slots and 3 copies takes 3 shots. The chosen filter is applied to the composite, the GIF and the live photo alike, and any per-photo adjust (zoom, pan, mirror) carries into all of them, so every output matches the print.

## Fill the Box or Whole Picture {#camera-frame-ratio}

The **Live View** block's **Camera** setting decides how the camera fits. **Fill the box** fills the block edge to edge and crops what does not fit. **Whole picture** shows everything the camera sees, with bars when the shapes differ.

The **Review Photo** block has a **Camera Frame** ratio instead (16:9, 9:16, 4:3, 3:4, 3:2, 2:3 or 1:1). Pick the one that matches your camera to show the shot without cropping.

A camera mounted on its side (**CAMERA ROTATION** 90 or 270) does not need **Whole picture** from Pixture Photobooth 1.2.83. A wide Live View shows its whole picture with bars at the sides, black on Dark and Classic designs and the page's own colour on Light. A tall Live View fills itself. Older versions zoom in and cut the top and bottom of the picture on screen; the photos and prints are complete.

## Recorded Motion

**RECORDED MOTION (EXPERIMENTAL)** on the booth's Camera Settings page builds the live photo from a recording of the live view, including hand sign effects. With it off, which is the default, live photos are still made from the live view frames around each shot, just without the effects. See [Camera Settings](../camera-setup/camera-settings.md).

## Related

- [Review and Adjust](./review-and-adjust.md)
- [Camera Settings](../camera-setup/camera-settings.md)
- [UI Editor](../../dashboard/pix-design/ui-editor.md)
- [Studio Sessions](../studio-sessions.md)
