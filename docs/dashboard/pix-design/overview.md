---
sidebar_position: 1
title: Pix Design Overview
description: Pix Design is where you design everything customers see, from print templates and booth screens to filters, overlays, the share page and AI presets.
tags: [dashboard, pix-design, templates, booth]
---

# Pix Design Overview

**Pix Design** is the design area of the Pixture dashboard. Everything a customer sees or takes home from a photo session comes from here: your brand's logo, colours and fonts, the print template their photos land in, every screen on the booth, the colour filters they can pick, the frame drawn on animated GIFs and event videos, the share page they open on their phone, and (for beta accounts) the AI looks they can choose. Open it from **Pix Design** in the sidebar.

![Pix Design hub with the Brand, Frame Lab, Template Editor, UI Editor, Photo Filters, GIF/Video overlay, Microsite and Pix AI cards](/img/docs/pix-design-hub.webp)

## The Areas

The hub is a set of cards. Each opens one editor.

**Brand.** Your logo, colours and fonts for events, microsites and UI projects. Set them once and they become the default look everywhere else. See [Brand](./brand.md).

**Template Editor.** Design photo layouts with backgrounds, frames, and overlay elements. You upload a PNG with transparent windows, the editor turns the windows into photo slots, and the booth composites the customer's photos into it for printing and sharing. A photo slot can be tilted to any angle in the editor; the whole template is turned in your own design tool. See [Template Editor](./creating-templates.md).

**UI Editor.** Customize the booth UI/UX including buttons, backgrounds, and screen layouts for each page. A UI project holds every booth screen, from the Start Screen to Sharing, together with the session settings that go with them: what starts a session, how long it lasts, how the Payment screen behaves. See [UI Editor](./ui-editor.md).

**Photo Filters.** Upload custom .cube LUT color grading filters next to the 14 built-in ones, then choose which filters each booth offers. See [Photo Filters and Overlays](./filters-and-overlays.md).

**GIF/Video overlay.** Transparent frames burned into animated GIFs and event videos, landscape or portrait. Covered on the same page as the filters.

**Microsite.** Brand the customer photo page: colors, buttons, header banner, promo popup, and menu links. This is the page customers open from the QR code on the Sharing screen. See [Microsite (Share Page)](./microsite.md).

**Frame Lab.** Customers design their own frame on their phone, pay for it and print their session on it at the booth. Set the start screen, the booths that sell, the prices and see the orders. See [Frame Lab](./frame-lab.md).

**Pix AI (Beta).** Manage AI styles for your booths. Customers choose a style and get AI-transformed photos. Available to beta accounts; the card appears once Pix AI is on for your account. See [Pix AI (Beta)](./pix-ai.md).

**Queue display.** On a Pix Pro account with a Multi-Booth group, a card for the TV screen that calls queue numbers. See [Queue Display](./queue-display.md).

**Website.** On a Pix Pro account, your own page at `handle.pixture.io` with your booths, a shop, a Frame Lab link and photo lookup. See [Website](./website.md).

## Pix Starter and Pix Pro

A new account starts with two ready-made 4x6" print templates, Classic Black and Classic White, and one screen design called Default Layout. That is enough to run a booth on day one.

![Pix Design hub on Pix Starter with the banner You are on Pix Starter, its Devices button, and the Brand, Website, Template Editor, UI Editor, Photo Filters, GIF/Video overlay and Microsite cards](/img/docs/pix-design-starter.webp)

On Pix Starter Pix Design is open. In practice:

- Every editor opens and saves. You can upload a PNG, place blocks on booth screens and save your designs.
- Pix Starter holds two print templates and one screen design. At the limit the Template Projects header reads **2 / 2** and its button reads **Upgrade to Create**.
- Prints and shared files carry the Pixture watermark until the computer runs Pix Pro.

Clicking **Upgrade to Create** opens the "Pix Pro keeps your work" modal with three choices: **Not now**, **Start free trial** and **Buy Pix Pro**.

![Pix Pro keeps your work modal with Not now, Start free trial and Buy Pix Pro](/img/docs/pix-pro-modal.webp)

The free trial gives you Pix Pro on one computer for 3 days, no credit card required. After 3 days that computer goes back to watermarked; the designs you saved stay in your account. See [Choose a plan](../../getting-started/choose-plan.md) for what each plan includes.

## Where Designs Go Live

Designing something does not put it on a booth by itself. Each kind of design is attached in its own place:

| Design | Where you attach it |
|---|---|
| Print templates | **Booths > booth > Templates** tab, or **Assign to booths** on the template card |
| Screen design (UI project) | **Booths > booth > UI Project** tab, or **Assign to booths** on the project card |
| Photo filters | **Booths > booth > Filters** tab (every filter by default) |
| GIF/Video overlay | **+ Add to booth** on the GIF/Video overlay page, or **Booths > booth > Settings > GIF templates** |
| Microsite | **Save to booths** on the Microsite page |
| Brand | Nothing to attach: it is the default for every event, share page and UI project |
| AI presets | The booth picker on each saved preset |

Events carry their own template set, screen design and overlay, chosen on the event's **Setup** tab. While an event runs, the booths in it use the event's choices instead of their own, and return to their usual set when it ends. See [Events](../events.md).

Booths pick up a saved design on their next idle refresh, usually within seconds, without a restart. A photo session already in progress finishes on the old design.

:::tip
Duplicate before you experiment. **Duplicate** on a UI project's card menu gives you a copy to try ideas on without touching what customers see; assign the copy when it is ready.
:::

## Related

- [Template Editor](./creating-templates.md)
- [UI Editor](./ui-editor.md)
- [Booth Management](../booth-management.md)
- [Design a print template](../../tutorials/design-a-print-template.md)
