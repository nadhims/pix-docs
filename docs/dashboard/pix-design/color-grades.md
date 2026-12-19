---
sidebar_position: 13
title: Color grades
description: Grade one test shot once, like in Lightroom, and every photo from that booth or event comes out with the same color look. Set it per booth or per event, and edit it on the dashboard or on the booth.
tags: [dashboard, pix-design, color-grades, pix-pro]
---

# Color grades

**Prefer video?** Watch Pixture Academy [Lesson 12: Color Grade Your Photo Booth Photos (One Look on Every Photo)](https://www.youtube.com/watch?v=3QcKln_LxNQ&list=PLZTf3mqbG8po).

A color grade is one color look for your photos, like warm skin tones or a soft film feel. You make it once on a real photo from your own camera. After that, every photo the booth takes comes out with the same look, with no touch-up by hand.

The grade goes on each photo's original, as soon as it is taken. Singles, strips, prints, GIFs, the gallery and the share page all carry it. The guest's **Filter** still works and goes on top of the grade. Your frames, stickers and text are never graded.

:::note
Color grades are for photos only. They do not change **Beautify**, and they do not smooth skin.
:::

## Where to find it

Open **Pix Design** and click the **Color grades** card. The page lists your grades as cards with a **Before** and **After** picture, how many booths and events use each one, and when it last changed. Click **New color grade** to make one, or click a card to edit it.

<!-- screenshot: Pix Design hub with the Color grades card -->
<!-- screenshot: Color grades list with a few cards, each showing Before / After -->

The **⋯** menu on a card has **Edit**, **Use on booths...** and **Delete**. A grade that booths or events still use cannot be deleted. Photos already taken keep their look when you delete a grade.

## Pictures to grade on

You grade on a real, ungraded photo from the booth's own camera, so what you see is what guests get. The **Pictures** list in the editor shows, for each booth:

| Picture | Where it comes from |
|---|---|
| **Test shot** | In **Camera Settings** on the booth, take a test shot and tap **Use for Color grades**. The last 20 per booth are kept |
| **Session picture** | The first shot of each session, a small copy kept before any grade or Filter. The last 20 per booth are kept |
| **Upload a photo** | Any JPEG or PNG from your computer, for when no booth has shot anything yet |
| **Sample photo** | A Pixture sample, as a last resort |

Session pictures are private. They never show in the gallery, on the share page or in downloads. Only the Color grades editor reads them. Session pictures reach the dashboard when the booth is online, so an offline booth catches up later.

There is no button on the dashboard to take a test shot. Someone has to stand at the booth.

<!-- screenshot: editor Pictures list with Test shot and Session pictures per booth -->

## The editor

The editor has a big preview, a **Before / After** button to compare, a histogram and a panel of sections on the right. Type a name at the top. Click **Reset all** to go back to neutral, and **Save** when you are happy. Under **Start from** you can begin with **Neutral**, **Warm studio**, **Korean airy**, **Soft film** or **Black & white**.

<!-- screenshot: Color grade editor with preview, Before / After and the right panel -->

| Section | What it does |
|---|---|
| **Light** | **Exposure**, **Contrast**, **Highlights**, **Shadows**, **Whites**, **Blacks** |
| **Color** | **Temperature**, **Tint**, **Vibrance**, **Saturation** |
| **Curve** | A curve for **RGB**, red, green or blue. Click to add a point, drag it off the box to remove it |
| **Color mixer** | Eight color bands, each with **Hue**, **Saturation** and **Luminance** |
| **Color wheels** | **Shadows**, **Midtones** and **Highlights** wheels, plus **Balance** |
| **Effects** | **Grain**, **Grain size**, **Vignette**, **Vignette size**, **Vignette softness**, **Sharpening**, **Clarity** |
| **Masks** | **+ Radial** and **+ Linear**, up to four. Each has its own **Exposure**, **Temperature**, **Contrast** and **Saturation**, and **Invert** |

Double-click a slider's name to reset it. Each section has its own reset button.

**Highlights**, **Shadows**, **Whites** and **Blacks** change the whole photo by brightness. They are not local edits. To color only the dark parts, use **Shadows** together with the **Shadows** wheel.

**Masks** stay where you put them, so keep guests in about the same spot. Use them to brighten a face area or darken the floor.

The grade is saved in one place and looks the same on the dashboard and on the booth.

## Use a grade on a booth

Open **Booths**, pick the booth, go to the **Settings** tab and choose a grade in **Color grade**. Choose **No color grade** to switch it off. One grade is used for every camera of the booth, also on Multi camera booths.

You can also give a grade to many booths at once: click **Use on booths...** on a grade's card, or **Use on booths** in the editor, next to **Save**. Tick the booths and click **Apply**. The booths already using the grade are ticked. The editor shows the button once the grade is saved.

The booth needs app version 1.2.79 or newer. On an older booth, the dashboard says so. The grade is applied to new sessions only. Past sessions are not changed.

<!-- screenshot: booth Settings tab with the Color grade picker -->

## Use a grade on an event

Open the event and pick a grade in **Color grade**. While the event runs, the event's grade **replaces** the booth's grade on every booth at that event. The grades do not stack. **None (each booth uses its own)** lets every booth use its own grade again.

<!-- screenshot: event detail with the Color grade picker -->

## A grade used in many places

Several booths and events can use the same grade. When you save changes to one of them, Pixture asks **Change it everywhere?**

- **Change for all** updates the grade for every booth and event that uses it.
- **Save as new grade** (on the booth: **Copy for this booth**) makes a copy for this booth only. The others stay as they are.

On the booth, editing the grade of a **running event** asks **Change it for the event?** There is no copy, because a copy would do nothing while the event runs. The change goes to all booths at the event.

## Edit on the booth

The operator can grade without the dashboard.

1. In **Camera Settings**, press the shutter for a test shot. It shows with the grade applied.
2. Tap **Use for Color grades**. The booth says **Sent. It's in Color grades here and on the dashboard.**
3. Tap **Edit grade now**, or later open **Menu > Color grades**.

<!-- screenshot: booth test shot with Close and Use for Color grades -->

**Camera Settings** also has a **Color grade** card with the grade in use and **Edit color grade**. With graphics acceleration on, the live view carries a small tag, for example "Soft film on live view".

The **Color grades** screen on the booth has the same editor as the dashboard, with a picture strip of this booth's own test shots and sessions. At the top of the right panel, **Grade on this booth** lets the operator pick another grade for the booth, or **No grade**. During an event whose grade applies, a note takes its place: "The event is running. Its grade is used on this booth until the event ends."

<!-- screenshot: booth Color grades screen -->

## What the live view shows

| | Live view | Photos |
|---|---|---|
| Color and tone | Yes, with graphics acceleration on | Always |
| Grain, vignette, sharpening, clarity, masks | No | Yes, with graphics acceleration on |

The live view shows the color of the grade only. Grain, vignette and masks go on the photos only.

## Graphics acceleration

Color always applies. Grain, vignette, sharpening, clarity and masks need graphics acceleration. If it is off on the booth, those parts are skipped, the photos still get the color, and the booth's operator checklist shows **Color grading: Grain, vignette and sharpening need graphics acceleration**. The booth also cannot open the editor without it. You can still edit the grade on the dashboard.

If anything goes wrong while grading a photo, the booth keeps the plain photo. A guest is never held up.

## Offline

A booth that is offline keeps using the last grade it knew. Saving a grade from the booth needs a connection.

## Pix Pro and Event Pass

- Color grades work on **Pix Pro**, and with an **Event Pass** for 30 days after you buy it. That covers making and changing grades, giving one to a booth or an event, and the booths using them.
- On Pix Starter you can open the page and try the editor. Saving opens the upgrade prompt.
- If Pix Pro ends, or the Event Pass time is over, booths stop using grades. Your grades and picks are kept, and come back when you are on Pix Pro or buy an Event Pass again.

## Good to know

- **Phones and tablets**: a booth running on a phone or tablet does not use color grades yet. The dashboard says so on that booth.
- **Video capture mode**: not graded yet. Event video modes keep their usual look.
- **Past photos**: a grade is applied when the photo is taken. Changing a grade does not change photos already taken.

## Related

- [Photo Filters and Overlays](./filters-and-overlays.md)
- [Camera Settings](../../desktop-app/camera-setup/camera-settings.md)
- [Booth Management](../booth-management.md)
