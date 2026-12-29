---
sidebar_position: 3
title: Camera Settings
description: Every control on the booth's Camera page, from live view aids and camera exposure for Canon, Sony, Nikon and Fujifilm to zoom, turn, mirror, external flash and hand signs.
tags: [desktop-app, camera, settings, exposure]
---

# Camera Settings

This page walks through the **Camera** page on the booth, section by section, so you can dial the camera in once and leave it. Open it from the operator menu: tap the top-right corner twice, enter the PIN if one is set, then tap **Camera**. The live view is on the left and the settings are on the right (under it on an upright screen). Tap **Save** at the bottom when you are done. Everything here is saved on the booth PC and survives re-pairing and updates.

## Live Preview Aids

The small buttons on the live view put helpers over the picture while you set up. They are for you, not the customer:

- **Grid Lines** for framing.
- **Center Marker** to line up the subject.
- **Histogram** to spot blown highlights and crushed shadows.
- **Camera Level** to check the camera is straight.
- **Zebra (Overexposure)** stripes over areas that are clipping.

The round button takes a test photo.

## Choosing the Camera {#camera-device}

The card at the top of the settings shows the camera and how it is: "Connected" (with the battery level when the camera reports it), "Connecting..." or "Not connected. Check the cable and that it is on." Tap it to choose **Auto-detect** or a specific camera, then turn on **Always use this camera** so the booth uses the same one after every restart. The round button next to it looks for cameras again.

With **Auto-detect**, the app connects the first camera it finds, normally a connected camera body before a webcam. With more than one camera plugged in, pick the one you want and turn on **Always use this camera** so there is no guessing. See [Webcam Fallback](./webcam-fallback.md).

## Camera angles {#camera-angles}

This list shows only on a booth with [Multi camera](./multi-camera.md) switched on. It has one row per camera from the dashboard: open **Choose a camera** on a row to pick the camera for that angle, and tap a row to see it in the preview. Zoom, turn and exposure below are then saved for that camera on its own. The first row is the booth's default camera, so **Always use this camera** is hidden while the list shows.

## Picture (Canon, Sony, Nikon, Fujifilm) {#camera-settings-canon-sony-nikon-fujifilm}

With a Canon EOS, Sony Alpha, Nikon Z or Fujifilm camera connected, this section shows the camera's exposure properties: ISO, aperture, shutter speed and white balance (Fujifilm adds exposure compensation). Put the camera in a manual-capable mode. If it is not, the page tells you: "To change these here, turn the camera dial to M, Av or Tv." on a Canon, "M, A or S" on the others. In other modes the camera ignores what the app sends. Focus mode is set on the camera body, not here. With a webcam, this section shows what the webcam allows.

Each list shows only the values the camera allows right now, so the aperture list follows the lens, and it updates when you turn the mode dial or change lens (app 1.2.37 or newer). A setting the camera's current mode does not let the app change shows only its current value.

When white balance is set to a colour temperature (**K**), a **Color temperature** slider appears so you can match the venue lighting exactly.

Starting points that work for most booths:

- **ISO** 100 to 400 with studio flash or strong continuous light; 800 to 1600 in ambient venue light.
- **Aperture** f/5.6 to f/8 keeps a group sharp; f/2.8 to f/4 gives a softer background for single portraits.
- **Shutter speed** 1/125 or faster so moving customers are not blurred.
- **White balance** Auto for mixed lighting, Flash with strobes, or K when you want it fixed.

Sliders on this page (and on the Printer and Capture pages) accept a typed value, and a double-click resets one to its default.

## Live view and photos {#capture}

- **Zoom** crops into the frame when you cannot move the camera closer. It applies to the live view, the stills and the live photo.
- **Turn** (0°, 90°, 180° or 270°) turns the picture when the camera is mounted sideways or upside down. Leave it at 0° when you turn the camera by hand between portrait and landscape shots: each photo comes out upright (Pixture Photobooth 1.2.73 or newer). The test photo shows the turn and zoom you set.
- **Mirror** flips the picture like a mirror, and the saved photo with it. It is part of the booth's screen design, so it is the same on every booth with that design. It saves right away.
- **External flash** (Canon only, app 1.2.37 or newer) pauses the live view for each photo so a hot-shoe flash or a wireless trigger fires. The page says: "Live view pauses for each photo". Turn it on when the flash fires by hand but not from the booth, as on a Canon EOS 600D and other Canon DSLRs. Each photo takes about 0.6 seconds longer and the preview blinks once. See [Lighting & Flash](./lighting-and-flash.md).
- **Live view too dark?** (Canon, Sony, Nikon and Fujifilm, app 1.2.93 or newer) shows which setting to change in your camera's own menu when the live view looks dark with a flash, and tells you when your camera has no such setting. A QR code opens [Get a Bright Live View with Flash](../../tutorials/bright-live-view-with-flash.md).

## Color grade

Shows the grade in use on this booth, when there is one. Tap **Edit** to open [Color grades](../../dashboard/pix-design/color-grades.md).

## Extras

- **Hand signs** watches the live view for hand gestures. It needs a strong graphics card. It has two sub-options:
  - **Peace sign takes the photo**: holding a peace sign for about 1.5 seconds starts the capture countdown, so customers can shoot without touching the screen.
  - **Retro portal**: adds a visual effect on the live view when both hands are raised. Off by default.
- **Recorded motion** (experimental) builds live photos from a recording of the live view, including the hand effects. With it off, live photos are still made from the live view frames around each shot, just without the effects.

:::tip
For a fixed booth, set exposure once, switch the lens to manual focus and leave everything alone. Consistent settings are what make a day's prints look like one set.
:::

## Camera details and the log {#status-and-camera-log}

When a camera is not behaving, look at the card at the top first: it says whether the camera is connected, and the camera's own error shows under it.

Then open **Camera details** at the bottom of the settings. It shows **Camera service** (the camera helper process), **Live view** and the camera log, which lists what the app has seen from the camera. Support may ask you for this log: tap **Copy today's log**. On Windows, **Install Sony driver** is here too.

Tap **Back to Menu** to leave the page. Camera settings only cover the camera itself; countdown length, session time and capture triggers are page settings in the Pix Design UI Editor (at an event, the countdown and session time are set on the event page, in **Edit appearance**), and video recording settings live on the booth's **Capture** page during an event. See [Capture Modes](../session-flow/capture-modes.md).

## Related

- [Canon EOS Setup](./canon-eos.md)
- [Sony Alpha Setup](./sony-alpha.md)
- [Nikon Z Setup](./nikon-z.md)
- [Fujifilm Setup](./fujifilm.md)
- [Webcam Fallback](./webcam-fallback.md)
- [Multi Camera](./multi-camera.md)
- [Capture Modes](../session-flow/capture-modes.md)
- [Troubleshooting](../troubleshooting.md)
- [Color grades](../../dashboard/pix-design/color-grades.md): one color look for every photo, with a test shot and the grade in use here
