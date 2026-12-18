---
sidebar_position: 3
title: Camera Settings
description: Every control on the booth's Camera Settings page, from live view aids and camera exposure for Canon, Sony, Nikon and Fujifilm to digital zoom, rotation and hand sign detection.
tags: [desktop-app, camera, settings, exposure]
---

# Camera Settings

This page walks through the Camera Settings page on the booth, section by section, so you can dial the camera in once and leave it. Open it from the operator menu: tap the top-right corner twice, enter the PIN if one is set, then tap **Camera Settings**. Everything here is saved on the booth PC and survives re-pairing and updates.

## Live Preview Aids

Toggles at the top of the page overlay helpers on the live preview while you set up. They are for you, not the customer:

- **Grid Lines** for framing.
- **Center Marker** to line up the subject.
- **Histogram** to spot blown highlights and crushed shadows.
- **Camera Level** to check the camera is straight.
- **Zebra (Overexposure)** stripes over areas that are clipping.

## CAMERA DEVICE

Choose **Auto-detect** or a specific camera from the list, then tap **Set as Default** so the booth uses the same one after every restart. With Auto-detect on, the app connects the first camera it finds, normally a connected camera body before a webcam. With more than one camera plugged in, pick the one you want and tap **Set as Default** so there is no guessing. See [Webcam Fallback](./webcam-fallback.md).

## CAMERA ANGLES

This list shows only on a booth with [Multi camera](./multi-camera.md) switched on. It has one row per camera from the dashboard: open **Choose a camera** on a row to pick the camera for that angle, and tap a row to see it in the preview. Zoom, rotation and exposure below are then saved for that camera on its own. The first row is the booth's default camera, so **Set as Default** is hidden while the list shows.

## CAMERA SETTINGS (Canon, Sony, Nikon, Fujifilm)

With a Canon EOS, Sony Alpha, Nikon Z or Fujifilm camera connected, this section shows the camera's exposure properties: ISO, aperture, shutter speed and white balance (Fujifilm adds exposure compensation). The page reminds you to put the camera in a manual-capable mode: "Set camera to M / Av / Tv mode for manual control" on a Canon, "M / A / S" on the others. In other modes the camera ignores what the app sends. Focus mode is set on the camera body, not here. With a webcam, this section is called **CAMERA CONTROLS** and shows what the webcam allows.

Each list shows only the values the camera allows right now, so the aperture list follows the lens, and it updates when you turn the mode dial or change lens (app 1.2.37 or newer). A setting the camera's current mode does not let the app change shows only its current value.

When white balance is set to a colour temperature (**K**), a **COLOR TEMPERATURE** slider appears so you can match the venue lighting exactly.

Starting points that work for most booths:

- **ISO** 100 to 400 with studio flash or strong continuous light; 800 to 1600 in ambient venue light.
- **Aperture** f/5.6 to f/8 keeps a group sharp; f/2.8 to f/4 gives a softer background for single portraits.
- **Shutter speed** 1/125 or faster so moving customers are not blurred.
- **White balance** Auto for mixed lighting, Flash with strobes, or K when you want it fixed.

Sliders on this page (and on the Printer and Capture pages) accept a typed value, and a double-click resets one to its default.

## CAPTURE

- **DIGITAL ZOOM** crops into the frame when you cannot move the camera closer. It applies to the live view, the stills and the live photo.
- **EXTERNAL FLASH** (Canon only, app 1.2.37 or newer) pauses the live view for each photo so a hot-shoe flash or a wireless trigger fires. The page says: "Pauses the live view for each photo so a flash or wireless trigger fires." Turn it on when the flash fires by hand but not from the booth, as on a Canon EOS 600D and other Canon DSLRs. Each photo takes about 0.6 seconds longer and the preview blinks once. See [Lighting & Flash](./lighting-and-flash.md).
- **CAMERA ROTATION** (0, 90, 180 or 270) turns the picture when the camera is mounted sideways or upside down. The page says it plainly: "Rotate the picture when the camera is mounted sideways or upside down." Leave it at 0 when you turn the camera by hand between portrait and landscape shots: each photo comes out upright (Pixture Photobooth 1.2.73 or newer). The test photo shows the rotation and zoom you set.
- **HAND SIGN DETECTION** watches the live view for hand gestures. The page describes it as detecting hand gestures on the live view to trigger capture and visual effects. It has two sub-options:
  - **PEACE SIGN TRIGGER**: holding a peace sign for about 1.5 seconds starts the capture countdown, so customers can shoot without touching the screen.
  - **RETRO PORTAL EFFECT**: adds a visual effect on the live view when a sign is detected. Off by default.
- **RECORDED MOTION (EXPERIMENTAL)** builds live photos from a recording of the live view, including the hand effects. With it off, live photos are still made from the live view frames around each shot, just without the effects.

:::tip
For a fixed booth, set exposure once, switch the lens to manual focus and leave everything alone. Consistent settings are what make a day's prints look like one set.
:::

## STATUS and CAMERA LOG

The **STATUS** block shows **Sidecar** (the camera helper process), **Camera**, **Camera Name**, **Live View** and the last **Error**. When a camera is not behaving, this is the first place to look, followed by the **CAMERA LOG** at the bottom of the page, which lists what the app has seen from the camera. Support may ask you for this log.

Tap **Back to Menu** to leave the page. Camera settings only cover the camera itself; countdown length, session time and capture triggers are page settings in the Pix Design UI Editor (at an event, the countdown and session time are set on the event page, in **Edit appearance**), and video recording settings live on the booth's Capture Settings page during an event. See [Capture Modes](../session-flow/capture-modes.md).

## Related

- [Canon EOS Setup](./canon-eos.md)
- [Sony Alpha Setup](./sony-alpha.md)
- [Nikon Z Setup](./nikon-z.md)
- [Fujifilm Setup](./fujifilm.md)
- [Webcam Fallback](./webcam-fallback.md)
- [Multi Camera](./multi-camera.md)
- [Capture Modes](../session-flow/capture-modes.md)
- [Troubleshooting](../troubleshooting.md)
- [Color grades](../../dashboard/pix-design/color-grades.md): one color look for every photo, with a Color grade card and test shot here
