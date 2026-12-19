---
sidebar_position: 4
title: Booths
description: The Booths list, creating single and Multi-Booth setups, and every tab on a booth's page from Templates to Settings.
tags: [dashboard, booths, management]
---

# Booths

A **booth** is one photobooth station: a place, a computer and the templates, design and prices it runs. Booths are free profiles, so create one per station or venue. What a booth can do depends on the computer paired to it: Pix Pro, watermarked on Pix Starter, or blocked when a Pix Pro account has more computers than its subscription covers.

![Booths page of a Pix Pro account: Booth, Type, Region, Device, Plan, Templates columns and Configure buttons](/img/docs/booths-list.webp)

## The Booths List

| Column | What it shows |
|---|---|
| BOOTH | Name and location |
| TYPE | Single or Multi-Booth |
| REGION | The region set on the booth's Settings tab |
| COMPUTER | The paired computer, or a dash |
| PLAN | **Pix Pro**, **Blocked**, **Watermarked**, or a dash when no computer is linked |
| TEMPLATES | How many templates are assigned |

Search by name, region, computer or plan. The chips above the list (**All**, **Online**, **Offline**, **No computer**) and **Filter** narrow it by status, region and plan. Each row has **Configure**, which opens the booth page, and a chevron with **Rename**, **Unlink** (or **Pair a computer** on a booth with no computer) and **Delete booth**. **Unlink** asks the same question as on the booth page; see [Computers and Pairing](./device-management.md#unlink-or-remove).

![Booths row chevron menu on a paired booth: Rename, Unlink, Delete booth](/img/docs/booths-row-menu-unlink.webp)

**Delete booth** takes two steps: **Send verification code**, then the 6-digit code from your email and **Delete**. Photo sessions already captured stay in Gallery and Transactions. A booth whose computer is running Pix Pro cannot be deleted: "This booth's computer is on Pix Pro. Unlink it on its booth page first."

## Creating a Booth

1. Click **+ New Booth**.
2. On the **Single booth** tab, enter a **Booth Name** and an optional **Location**. Name it by place, not by plan: "Grand Mall L2" ages better than "Pro Booth 1".
3. Click **Create**.

![Create Booth modal, Single booth tab, with Booth Name and Location filled](/img/docs/booths-create-modal.webp)

The **Multi-Booth** tab creates a group instead: a **Name** and **How many photo booths?**. A group is several booths at one venue sharing a queue line and, if you want, a central cashier. Its page has the tabs Photo Booths, Templates, UI Project, Queue (the [queue line](../guides/queue-line.md) and its display), Cashier (**Pay at the booth** or **Central cashier**, with products) and Settings, plus **Save for all booths**. See [Multi-Booth Setup](../guides/multi-booth-setup.md).

![Create Booth modal, Multi-Booth tab: Name and How many photo booths](/img/docs/booths-create-multibooth.webp)

## The Booth Page

![Booth page of a paired Pix Pro booth: Online status, Pix Pro until, property grid and tabs](/img/docs/booth-overview.webp)

The header shows the status pill (**Online** when the computer has checked in within the last 12 minutes, **Offline** when it has not, **No computer** when no computer is paired), the plan badge ("Pix Pro until", "Event Pass until", "Trial until", Watermarked, Blocked, or a dash), "Last seen", and a menu with **Rename Booth**. The property grid below jumps to each part of the setup: Templates, Filters, UI Project, Frame Lab, Session Price, Payment Gateway, Computer, Booth lock and Photos & sharing.

### Templates

**Assigned Templates**, with a category filter and **Manage Templates**. The modal filters Assigned / Not Assigned, categories, sizes and media; tick the templates and click **Save Templates**. See [Assigning Templates](./pix-design/assigning-templates.md).

![Booth Templates tab: Assigned Templates, category filter, Manage Templates](/img/docs/booth-templates-tab.webp)

![Manage Templates modal on a booth: Assigned and Not Assigned, sizes, media, Save Templates](/img/docs/booth-manage-templates-modal.webp)

### Filters

**Booth Filters** and **Manage Filters**: Select all, Assigned / Not Assigned, All Types / Custom, then **Save Filter Assignments**. With no explicit assignment, every filter is available on the booth.

![Booth Filters tab: Booth Filters, Manage Filters](/img/docs/booth-filters-tab.webp)

### UI Project

The screen design this booth runs, grouped by **Several modes**, **Photobooth mode**, **Studio mode**, **Simple mode**, **Newspaper mode** and **Decor**. Pick one and click **Save**; the tab then shows "Booth mode" with the project's modes. Studio mode needs Pixture Photobooth 1.1.98 or newer, and "A choice of modes on the start screen needs Pixture Photobooth 1.2.4 or newer." Until the booth updates, every session runs the project's first mode. See [UI Editor](./pix-design/ui-editor.md) and [Studio Sessions](../desktop-app/studio-sessions.md).

![Booth UI Project tab: the grouped project dropdown open on Several modes, Photobooth mode, Studio mode and Decor, and Save](/img/docs/booth-ui-project-tab.webp)

### Pricing

Session price, packages, print format, timeout, extra prints, tax and fees, and the **Payment on this booth** switch. See [Booth Pricing](./booth-pricing.md).

### Activity Log

Time, Event and Description for everything that happened on this booth: pairing, online and offline changes, settings saved.

![Booth Activity Log tab](/img/docs/booth-activity-log-tab.webp)

### Computer

Pair, rename, unlink or remove the computer, all from one card. See [Computers and Pairing](./device-management.md).

### Settings

![Booth Settings tab: the section links on the left and the Booth, Photos & sharing, Multi camera, Payments, Booth lock, Import transactions and Deactivate booth sections](/img/docs/booth-settings-tab.webp)

The links at the top (on a wide screen, on the left) jump to each section. Change anything in Booth, Photos & sharing, Cameras or Payments and a bar appears at the bottom with the number of changes: click **Save changes** to save them all at once, or **Discard** to put everything back. There are no Save buttons inside the sections. If one section cannot be saved, the bar stops there and shows why in that section; the sections before it are already saved. The PINs, the import and Deactivate have their own buttons, because they act straight away.

| Section | Controls |
|---|---|
| **Booth** | **Name**; **Region** (**No region**, or **+ New** to create one); **Currency** (**Same as organization**, or another currency for this booth, see [Booth Pricing](./booth-pricing.md#currency)); **Time zone** (**Same as organization**, or another zone; promo schedules run on this booth's clock) |
| **Photos & sharing** | What each session makes and sends to the guest's share page: **Single photos**, **GIF** with its **GIF templates** (up to 3 frames guests pick from on their photo page, 1 on Pix Starter; see [GIF templates on the photo page](./pix-design/filters-and-overlays.md#gif-templates-on-the-photo-page)), **Live Photo**, **Print** and **Enable Motion** (a free 4-second clip of one photo with stars circling around the people, saved as its own video on the share page; no credits, not part of [Pix AI](./pix-design/pix-ai/index.md)). Marked Pix Pro on Starter |
| **Cameras** | **Multi camera**: a switch that lets the guest choose the camera before every photo on a booth with two or more cameras, the list of cameras (name, picture, order) and the steps to finish on the booth. Pix Pro. See [Multi Camera](../desktop-app/camera-setup/multi-camera.md) |
| **Payments** | **Payment gateway**: **Same as organization**, or one gateway from Settings; **Payment PIN** (4 to 8 digits staff enter to mark a session paid): **Set PIN**, **Change**, **Remove** |
| **Booth lock** | **Menu PIN**, 4 to 8 digits asked before the booth's operator menu opens: **Set PIN**, **Change**, **Disable** |
| **Data** | **Import transactions**: add sales from before Pixture. **Import file** opens **Download CSV Template**, drop a .csv or .xlsx (10 MB, 10,000 rows), **Confirm Import**. **Delete All Imported Data** undoes it |
| **Danger zone** | **Deactivate**: takes the booth off your active booths, the same two-step delete as the list. Sales history stays |

## Frame Lab

Click the **Frame Lab** cell in the property grid. The page explains the customer flow (Upload, Pay, Get Voucher, Use at Booth, See Result), has the enable switch (Pix Pro), the customer link with **Download QR**, page branding with a live preview, and the configuration: **Price**, **Canvas size** and **Voucher expiry** in hours, then **Save changes**. Recent uploads are listed below. **Canvas size** is only used when the booth has no template; the paper and size of a customer's frame come from the booth's template.

To choose several booths at once, set a price for a group of booths, or see the orders, click **Open Frame Lab** to go to **Pix Design > Frame Lab**. See [Frame Lab](./pix-design/frame-lab.md).

![Booth Frame Lab page: How Frame Lab Works, share link and QR, configuration](/img/docs/booth-frame-lab.webp)

## Related

- [Booth Pricing](./booth-pricing.md)
- [Computers and Pairing](./device-management.md)
- [Set Up a Booth](../tutorials/set-up-a-booth.md)
- [Multi-Booth Setup](../guides/multi-booth-setup.md)
