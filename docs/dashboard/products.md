---
sidebar_position: 4.5
title: Products
description: The Products page, with every booth's prices in one table, one booth's prices with the kiosk preview, and the Stock tab for paper and spare rolls.
tags: [dashboard, pricing, payments, paper]
---

# Products

**Products** in the sidebar, under Booths, is where you set what guests pay at each booth and keep an eye on its paper. It has two tabs: **Prices** and **Stock**.

## Prices

![Products page, Prices tab: one row per booth with Single, Double, Group, Extra session and Extra print, and an Edit link](/img/docs/products-prices.webp)

The table has one row per booth with its **Single**, **Double**, **Group**, **Extra session** and **Extra print** prices, and where they come from:

| Source | Meaning |
|---|---|
| **Own prices** | The booth has its own prices |
| **Account default** | The booth uses the account's default prices |
| **Free** | Payment is off on the booth, or no price is set |

### One Booth's Prices

Press **Edit** on a row, or pick a booth in the **Booth** menu above the table, to change that booth's prices on this page.

![Products page with Pix Back Bay picked: the kiosk preview on the left, the Payment on this booth switch, Packages and Extras, and the save bar](/img/docs/products-booth.webp)

- **The kiosk preview** on the left shows the booth's own payment screen (the How many? page on Light and Dark designs, the package popup on others) with your prices, and changes as you type.
- **Payment on this booth** switches payment on or off, the same switch as on the booth's [Payment tab](./booth-pricing.md#payment-on-this-booth).
- **Packages**: Single, Double, Group and Extra session, each with its sessions, prints and price, plus the **Print format**, **Price per mode** and **Print types**. See [Packages](./booth-pricing.md#packages).
- **Extras**: what guests buy after the photos, **Extra prints** on the sharing screen and, with Pix AI, **AI portrait** on the share page. See [Extras](./booth-pricing.md#extras).

Changes show the save bar: **Cancel** and **Save changes**. Prices reach the booth on its next check-in. Time to pay, tax and fees are on the booth's [Payment tab](./booth-pricing.md#checkout).

Editing prices needs the **Manage booths** permission. Team members without it see the table only.

## Stock

![Products page, Stock tab: Needs restock, then Paper with each booth's printer count, spare rolls and sessions left, and History](/img/docs/products-stock.webp)

| Section | What it shows |
|---|---|
| **Needs restock** | Booths whose printer roll is low (**Change roll**, the same rule as the [Health](./health.md) page) or that have 1 spare roll or none (**Buy paper**) |
| **Paper** | Per booth: the sheets left **In the printer** (from the booth's paper counter or its printer), the **Spare rolls** on your shelf, and about how many **Sessions left** that covers, based on the booth's prints per session over the last 30 days |
| **History** | Spare roll changes and rolls used |

**Spare rolls** is a count you keep: type how many rolls you have for that booth and press **Save**. One roll comes off by itself when the booth reports a new roll, whether you press **New roll loaded** here, on the booth, or on the Health page. Leave the box empty to stop counting.

Changing spare rolls or pressing **New roll loaded** needs the **Operate booths** permission.

## Related

- [Booth Prices and Payment](./booth-pricing.md)
- [Set Prices, Packages and Extra Prints](../tutorials/prices-and-packages.md)
- [Health](./health.md)
