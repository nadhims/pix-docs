---
sidebar_position: 6
title: Photo Filters and Overlays
description: Add your own .cube colour filters next to the built-in ones, choose which filters each booth offers, and upload transparent overlays for GIFs and event videos.
tags: [dashboard, pix-design, filters, overlays, gif]
---

# Photo Filters and Overlays

Two pages in Pix Design change the look of the photos themselves rather than the layout around them. **Photo Filters** holds the colour grades a customer can pick on the Filter screen. **GIF/Video overlay** holds transparent frames drawn on animated GIFs and event videos. By the end of this page you will have a custom filter on a booth and an overlay ready for its GIFs.

## Photo Filters

![Photo Filters page with the built-in filters and Upload Filter](/img/docs/pix-design-filters.webp)

Pixture ships 14 built-in filters. You can add up to 50 of your own as .cube LUT files, the colour-grading format most photo and video tools export. A filter is applied to everything the customer takes home: the print, the animated GIF and the live photo all get the same grade.

### Upload a filter

**Upload Filter** takes a **Filter Name** (the label under the card on the booth) and a **.cube File**: a 3D LUT with a `LUT_3D_SIZE` of 2 to 256, up to 50 MB. The filter appears under **Custom Filters** with a preview on a sample photo; **Delete Filter** removes it. Uploading needs Pix Pro.

![Upload Filter modal with Filter Name and .cube File](/img/docs/pix-design-upload-filter-modal.webp)

### Choose which filters a booth offers

A booth with no filters chosen offers every filter, built-in and custom. **Booths** > booth > **Filters** > **Manage Filters** picks a shorter list; **Save Filter Assignments** keeps it. Once a booth has a list, filters you upload later are not added to it.

Step by step, with how to make a .cube that works at a booth: [Add Filters to Your Booth](../../tutorials/add-filters.md).

### What the customer sees {#what-the-guest-sees}

The Filter screen comes after capture. The **Filter Strip** block lists the booth's filters as cards, in the grid you shaped in the UI Editor, and the **Filter Preview** block shows the customer's photo with the chosen filter applied. The screen can be turned off with **Enabled in session flow**, in which case photos go out unfiltered. See [UI Editor](./ui-editor.md#filter) and [Filters on the booth](../../desktop-app/session-flow/filters.md).

:::tip
A brand look usually needs one or two filters, not fourteen. Assign a short set per booth so the Filter screen stays quick to use.
:::

## GIF/Video Overlay

![GIF/Video overlay page with + Add overlay](/img/docs/pix-design-overlays.webp)

An overlay is a transparent PNG drawn over every frame of a session's animated GIF, and over the guest video at an event in Video or 360 Slow-mo mode. Use it for a frame, a logo corner or an event name.

### Add an overlay

**+ Add overlay** takes a **Transparent PNG** (Landscape 1280×720 or Portrait 720×1280, up to 10 MB), a **Name** (from the file name if left empty) and an **Orientation**, set from the file. **Delete** removes an overlay. Step by step, with design know-how: [Add GIF and Video Overlays](../../tutorials/gif-and-video-overlays.md).

![Add overlay window with Transparent PNG, Name, Orientation and the Add overlay button](/img/docs/steps/dashboard-pix-design-filters-and-overlays--pix-design-add-overlay-modal.webp)

### Choose where it is used

- **On booths, from here:** **+ Add to booth** on an overlay opens a list of your booths. Tick the booths and click **Save**. A booth that already has 3 GIF templates shows **3 of 3** and is skipped. A booth on Pix Starter has one, so ticking it swaps that one.
- **On one booth:** **Booths > booth > Settings > Photos & sharing**, under **GIF templates**, click **+ Add GIF template** and pick the overlay. The trash button takes one off.
- **On an event:** on the event's **Setup** tab, open **GIF template** and tick up to 3. The event's GIFs carry them while the event runs, instead of the booth's own. For videos, see [Event Video Modes](../../desktop-app/event-video-modes.md). Free template packs from Pixture bring a matching overlay of their own.

### GIF templates on the photo page

The booth uploads each GIF without a frame. On the guest's photo page, under the GIF, **Pick a frame** shows **Original** and each GIF template. The guest taps one to see it, and the download (and **Download All**) gives the GIF with that frame. With no GIF templates, the page shows the GIF as it is.

- **Pix Pro and Event Pass:** up to 3 GIF templates per booth or event.
- **Pix Starter:** 1. A booth that drops to Pix Starter keeps its list; guests see only the first one, and the others are marked **Pix Pro**.
- Only frames with the same shape as the GIF are offered: a portrait GIF does not get landscape frames.
- Sessions taken before a booth runs Pixture Photobooth 1.2.80 keep the frame they were made with, and have no **Pick a frame**.

Match the orientation to the booth's camera framing: a landscape booth needs a landscape overlay.

## Pix Starter

Both pages open on Pix Starter. Uploading your own .cube filter needs Pix Pro. The built-in filters are available to every booth.

## Related

- [Color grades](./color-grades.md): one color look for every photo of a booth or event, applied before the guest's Filter
- [UI Editor](./ui-editor.md)
- [Booth Management](../booth-management.md)
- [Filters on the booth](../../desktop-app/session-flow/filters.md)
- [Event video modes](../../desktop-app/event-video-modes.md)
