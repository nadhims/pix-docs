---
sidebar_position: 12
title: Frame Lab
description: Frame Lab has its own page in Pix Design. Set the start screen, see each booth's paper, turn on perforated paper, choose which booths sell custom frames and at what price, and follow the orders.
tags: [dashboard, pix-design, frame-lab, pix-pro]
---

# Frame Lab

Frame Lab lets a customer design their own frame on their phone, pay for it and print their session on it at the booth. Everything you set up for it lives on one page: open **Pix Design** and click the **Frame Lab** card.

![Pix Design hub with the Frame Lab card](/img/docs/pix-design-hub.webp)

The page has four tabs on the left: **Home**, **Studio**, **Selling** and **Orders**. On the right, a phone shows what customers see as you change things. Every change saves by itself, and the status line next to it says **Saving**, then **Saved**.

At the top you find:

- A tag with how many booths sell frames: **Off**, **On at every booth** or **On at 3 of 21 booths**.
- Your customer link, `pixture.io/m/your-handle`, with **Copy link** and **QR code** (the QR downloads as a PNG for a sign or a sticker on the booth). It is one link for the whole account. When more than one booth sells frames, the page first asks the customer "Which booth are you at?".

The whole journey, from switching it on to the customer printing their frame, is in the tutorial [Let Customers Design Their Own Frame](../../tutorials/frame-lab.md).

## Home

![Frame Lab Home tab: Picture, Layout, Words and the upload page banner, with the phone preview](/img/docs/framelab-page-home.webp)

The start screen customers see when they open the link.

| Setting | What it does |
|---|---|
| **Picture** | **Lucy**, **Website photo** (when your Website has a home photo), **Logo**, **Yours** (upload your own) or **None** |
| **Layout** | **Side by side**, **Picture on top** or **Full photo** |
| **Words** | The **Headline** (up to 40 characters), the **Line under it** (up to 90) and the **Button** text (up to 24). Leave them empty to keep "Make your own frame" and "Start Crafting" |
| **Upload page banner** | An image on top of the page for customers who upload their own design. Cropped to 3:2, up to 10 MB |

The colours follow your published [Website](./website.md), or your [Brand](./brand.md) when you have no Website. The tag at the top of the tab says which.

## Studio

![Frame Lab Studio tab: Paper, Perforated paper with Choose booths, Guests can pick 2-inch cut, Backgrounds and Graphics](/img/docs/framelab-page-studio.webp)

**Paper** shows the paper your booths print on, for example **4x6 · Photo paper** or **4x6 · Perforated**. Each booth's paper comes from the print template assigned to it in Pix Design, so the frame a customer makes always fits the booth they use it at. When booths print on different paper, a tag says **Different on 2 booths**.

What customers can make depends on that paper:

| Booth paper | What the customer gets |
|---|---|
| **4x6 Photo paper** | A full 4x6 frame. With **Guests can pick 2-inch cut** on, they choose **One 4x6** or **Two strips** |
| **4x6 Perforated** | A 4x6 frame with the tear line shown on screen. Photos, stickers and text stay off it, so nothing is torn through |
| **4x6 with 2-inch cut** | One 2x6 strip, printed twice on the sheet and cut into two strips |
| **2x6 strip** | A 2x6 strip frame |
| **Any other size** | No studio. The customer uploads a finished design instead |

**Perforated paper** appears when at least one booth prints on 4x6 photo paper or perforated paper. Pixture turns it on by itself for a booth that has a 4x6 template with the **Perforated** media type. To change it, click **Choose booths**, tick the booths that use perforated paper and click **Save**. Your choice wins over what the templates say.

**Guests can pick 2-inch cut** appears when at least one booth prints on plain 4x6 photo paper. Turn it on only for booths whose printer cuts 2-inch strips (a DNP printer with the 2-inch cut setting, for example). When some booths have it on and others off, a tag says **On at 2 of 5 booths**.

Customers start from six ready-made templates and can add 71 built-in stickers. **Backgrounds** and **Graphics** are your own textures and stickers on top of those. Click **+** to add one (PNG, JPG or WebP, up to 5 MB each, up to 60 for the account) and **×** to remove it. They are shared by every booth and make home-made frames look like yours.

## Selling

![Frame Lab Selling tab: the Frame Lab switch with Choose booths, Price and Frame works for](/img/docs/framelab-page-selling.webp)

| Setting | What it does |
|---|---|
| **Frame Lab** | Turns selling on or off. It shows how many booths sell, for example **1 of 21 booths**. Click **Choose booths** to pick them |
| **Price** | What a customer pays for one frame, in the booth's currency |
| **Frame works for** | How long the customer has to use their frame after paying: **6 hours**, **12 hours**, **24 hours**, **48 hours**, **3 days** or **7 days** |
| **+ Another price for some booths** | A different price for a set of booths, such as a mall branch. They show under **Booths with their own price** with **Edit** |

![Choose booths: search, Select all, and each booth with its price and paper](/img/docs/framelab-page-choose-booths.webp)

**Choose booths** lists every booth with its price and its paper. Use the search, the group filter and **Select all**, then **Save**. A booth that cannot sell yet is locked and says why:

- **No template**: assign a print template to the booth first.
- **Needs Pix Pro or an Event Pass**: the booth's computer needs one. Add it on the Devices page.

Event booths are not listed. On Pix Starter the switch is locked with a **Pix Pro** badge.

## Orders

Every frame sold, newest first, with the frame, its code and date, the customer's email and booth, the price and the status: **Waiting for payment**, **Paid**, **Printed** or **Expired**. Above the list: **Frames sold**, **Revenue** and **Printed** over the last 30 days. Pick a booth in the filter to see only its orders, and click **More** for older ones.

Frame Lab sales also show on **Transactions** as their own rows.

## Where a Code Works

A customer's code works once, until the time set in **Frame works for**:

- **At the booth they made it for.** Always.
- **At every booth in the same group** (see [Multi-Booth Group](../../tutorials/multi-booth-group.md)) when the frame is on plain photo paper, or when every booth in the group prints on the same special paper (all perforated, or all able to cut 2-inch strips).
- **Only at the booth they made it for** when the group mixes papers, so a perforated frame never lands on a booth that cannot print it.

## Other Places That Open Frame Lab

- **Marketing Studio > Frame Lab** opens the **Selling** tab of this page.
- The Website editor's **Frame Lab** tab links here. The start screen look now lives on the **Home** tab.
- Each booth page still has its own **Frame Lab** settings in the property grid, with **Open Frame Lab** to come here.

## Who Can Use It

The account owner, and members whose role has **Frame Lab tab** (in the **Marketing Studio** group of the role editor). See [Team and Roles](../../tutorials/team-and-roles.md).

## Related

- [Let Customers Design Their Own Frame](../../tutorials/frame-lab.md)
- [Website](./website.md)
- [Marketing Studio](../marketing-studio.md)
- [Design a Print Template](../../tutorials/design-a-print-template.md)
