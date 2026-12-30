---
sidebar_position: 7
title: Staff
description: The Staff page, a phone page for the people at your booths with booth problems, stock and spare paper rolls, orders to hand over, a cashier for cash and scan to pay, check in with a photo, and the camera settings of each photo.
tags: [dashboard, staff, cashier, shifts]
---

# Staff

The people at your booths get their own page. They open it on a phone or a computer, sign in with a username and password you give them, and see what needs doing. They can't open your dashboard. They see their own sales of the day and what a single session paid, but no revenue totals.

Teammates who need the dashboard itself, like a manager or a bookkeeper, are invited as members in [Settings](./settings.md) instead.

## Add Someone

1. Open **Staff** in the sidebar, then the **Team** tab.
2. Click **+ Add staff**.
3. Fill in a name, a username and a password (at least 8 characters). Choose one booth, or **All booths**.
4. **Usual days** and **Usual hours** are optional. Fill them in to see who is late or missed a day.
5. Click **Save**.

Then give them the link: the **Settings** tab has the address of your staff page, with **Copy link** and **QR code**.

## What Your Staff See

| Tab | What it does |
|---|---|
| **Booths** | The booths that need help come first, each with what to do about it. Open one to see its last photos and a check of the printer, paper, camera, internet and app |
| **Stock** | Paper, spare rolls and products at their booths, the low ones first. See [Stock at the booth](#stock) |
| **Hand over** | Type the customer's pickup code, check the items and press **Hand over**. It shows when you sell [products](./products.md#merchandise) |
| **Cashier** | Sell sessions and products at the counter. It shows after you [switch it on](#cashier) |
| **Shift** | **Start shift** and **End shift**, each with a photo from the phone's camera, and their hours of this week |

A problem leaves the list by itself once it is fixed. Booths that weren't opened today, or haven't been used for 7 days, are listed apart, so they don't look broken.

On a booth's page:

- **Last photos** run in one row, newest first. Swipe sideways to see older ones.
- **Last checked** shows when the booth last reported to Pixture.
- **Session numbers are hidden.** Press and hold **Hold to show** to see them. They hide again when you let go.

## Start a Shift

After signing in, a window asks your staff to start their shift: they take a photo with the phone's camera and press **Start shift**. It asks once a day. **Not now** closes it, and a yellow bar with **Start shift** stays on top until they do.

## Stock at the Booth {#stock}

Open **Stock** and pick a booth.

- **Spare rolls** and each product have two choices: add what just arrived, or count what is there.
- **New roll loaded** tells the booth a new roll went into the printer. Its paper count starts again and one spare roll comes off.
- **Last changes** shows who changed what.

Booths of a [Multi-Booth](./products.md#multi-booth-stock) are one place in this list. They share the products and spare rolls, and each printer has its own **New roll loaded** button.

## Camera Settings of Each Photo {#camera-settings}

Open a booth and tap any photo of its last sessions. The page shows the camera, ISO, shutter, aperture, lens, white balance and whether the flash fired. That helps when photos come out dark, bright or blurry.

![A photo from a booth's last session next to its camera settings: Canon EOS R100, ISO 800, shutter 1/60, aperture f/5.6, lens 35 mm, white balance Auto, flash Not fired](/img/docs/staff-camera-settings.webp)

- Settings for each photo need the booth app 1.2.88 or newer. Older versions show one set of settings for the whole session.
- Webcams don't report these settings, so nothing shows for them.

To change the camera's settings, see [Lighting and Flash](../desktop-app/camera-setup/lighting-and-flash.md).

## Let Staff Take Payments {#cashier}

The cashier is off until you switch it on.

1. Open **Staff**, then the **Settings** tab.
2. Under **Cashier**, switch on **Staff take payments**.
3. Click **Choose** and tick the booths. Event booths are not in the list.
4. Switch **Take cash** off if customers should only scan to pay.

![Cashier settings: Staff take payments on, 3 of 17 booths, Take cash on](/img/docs/staff-cashier-settings.webp)

Before the first sale, check two things:

- **Prices** come from [Products](./products.md). Staff can't change a price or give a discount.
- **The booth's payment screen needs the "Have a code?" button.** The list of booths warns you when it is missing. Add it in the [UI Editor](./pix-design/ui-editor.md).

### Make a Sale

1. Open **Cashier** and tap a package, products, or both.
2. Choose **Cash** or **Scan to pay**. Cash shows the change to give back. Scan to pay needs a [payment gateway](../guides/payment-gateway-setup.md) that shows a code to scan.
3. After the payment, the page shows a **start code**. The customer taps **Have a code?** on that booth and types it.
4. Hand over any products right away. They leave your stock.

![Cashier with a Single session and a photo keychain, $15 in cash, and the paid screen with the start code to give the customer](/img/docs/staff-cashier.webp)

A start code works on the booth it was sold for, until the end of the next day.

### Cancel a Sale

Staff open **My sales** and can cancel a sale of today while its start code is unused. The products go back to your stock.

- **Cash** is given back by hand.
- **A scanned payment** is not refunded by itself. Refund it at your payment gateway.
- The booth refuses a cancelled code from the booth app 1.2.88, when it has internet. If a cancelled code is used anyway, a cash sale counts as paid again, so ask for that cash.

### Where You See the Money

The **Today** tab shows the cash each person should hand in. Press the person to see cash, scanned payments and the number of sales. Every sale is in [Transactions](./transactions.md) with the tag **Cashier**, and counts in your revenue.

## Who Is Here and Who Worked {#hours}

- **Today** shows who is on shift, late or not here. Press someone to see their check in and check out photos, correct a time or end a shift they forgot.
- **Hours** shows the hours per person per day for one week. **Download CSV** saves them for your payroll.
- In **Settings**, choose how many minutes still count as on time, and whether to save where they check in.
- To see how far away someone checked in, open a check in that was made at the booth and press **The booth is here** once.

The time comes from Pixture, not from the phone. Photos are deleted after 90 days. The hours stay.

## Forgotten Password, or Someone Leaves

In the **Team** tab, click **Edit** and type a new password, or click the trash icon to remove the person. Both sign them out everywhere right away. Hours of a removed person stay.

Five wrong passwords lock the sign in for 15 minutes.

## Who Can Open This Page

A member opens this page when their role has **Staff** on **View**, and can change it on **Manage**. Set it in **Settings > Members > Manage Roles**. It is separate from **Members**, which is about who can sign in to the dashboard. A member who is limited to some booths only sees the staff of those booths.
