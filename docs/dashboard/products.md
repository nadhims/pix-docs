---
sidebar_position: 4.5
title: Products
description: The Products page, with every booth's prices in one table, one booth's prices with the kiosk preview, merchandise with pickup codes, and stock for paper and products.
tags: [dashboard, pricing, payments, paper, merchandise, pickup]
---

# Products

**Products** in the sidebar, under Booths, is where you set what guests pay at each booth, sell merchandise and keep an eye on stock. It has three tabs: **Prices**, **Stock** and **Pickups**.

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

### Merchandise

Sell physical products such as keychains, envelopes and magnets. Customers buy them after the session, on the booth's Sharing screen or on their share page, and collect them from your staff with a pickup code. Selling on the Sharing screen needs Pixture Photobooth 1.2.82; the share page needs no update.

![Merchandise card with a photo, name, price and Edit button per product, and one product not sold at this booth](/img/docs/products-merchandise.webp)

Pick a booth, scroll to **Merchandise** and press **+ Add product**:

| Field | What it does |
|---|---|
| **Photo** and **Name** | What customers see. The same at every booth |
| **Price at this booth** | In the booth's currency. Each booth has its own |
| **In stock** | How many this booth has now. Later changes are made on the [Stock](#stock) tab |
| **Alert at** | You get an alert when this many are left. Empty means no low alert |
| **Sell it on** | **Booth and share page**, **Booth only** (its Sharing screen), **Share page only**, or **Not on sale** to stop selling at this booth without removing the product |

To sell the same product at another booth, pick that booth and press **Sell here**. The bin icon in the product window removes it from every booth; orders already paid can still be collected.

Good to know:

- The booth needs its own payment gateway. Without one the page says so and customers see no products.
- Merchandise is for Kiosk sessions. It is not sold for events.
- Products added before 1.2.82 sell on the share page only, until you set **Sell it on** to **Booth and share page**.
- The Sharing screen sells while the booth is online, on computer booths. The page tells you when a booth's app is too old for it.
- Sales show in [Transactions](./transactions.md) with the label **Merchandise**.

#### On the booth

The customer taps **Add-ons** on the Sharing screen, picks products and pays by QR, or on the booth's Stripe card reader if it has one. The pickup code shows on the screen and on their share page. The Sharing page's timer waits while they shop.

If the booth also sells [Extra prints](./booth-pricing.md#extras), they are the first item in **Add-ons**. The customer pays once for both: the prints come out right away, and the pickup code is for the products. **Add-ons** then takes the place of the **Extra Prints** button, next to **Finish**. Needs Pixture Photobooth 1.2.83; on 1.2.82 the two are separate buttons.

![The booth's Sharing screen with the Add-ons button next to Finish](/img/docs/sharing-add-ons.webp)

![The Add-ons window: Extra prints with the customer's own print, then products with photo, price and quantity, the total with tax, and Pay](/img/docs/sharing-add-ons-list.webp)

#### On the share page

<div className="phone-row">
  <figure><img src="/img/docs/share-shop.webp" alt="The customer's page: the pickup code 7KQ2 with the paid items, and products to add" /><figcaption>What the customer sees after paying.</figcaption></figure>
</div>

## Stock

![Stock tab, Paper list: search, region and order on top, then each booth's printer count, spare rolls and sessions left](/img/docs/products-stock-paper.webp)

Search by booth or product, or pick a region. The order menu puts what runs out first on top, or sorts by name, spare rolls or best sellers. Each list shows ten rows a page.

| List | What it shows |
|---|---|
| **Needs restock** | Booths whose printer roll is low (**Change roll**, the same rule as the [Health](./health.md) page) or that have 1 spare roll or none (**Buy paper**), and merchandise that is low or sold out |
| **Paper** | Per booth: the sheets left **In the printer** (from the booth's paper counter or its printer), the **Spare rolls** on your shelf, and about how many **Sessions left** that covers, based on the booth's prints per session over the last 30 days |
| **Merchandise** | Per booth: how many are left, the alert number, how many sold this week and how many paid items wait for pickup |
| **History** | Paper and merchandise together: rolls, sales, restocks and counts, with who did it |

**Spare rolls** is a count you keep: type how many rolls you have for that booth and press **Save**. One roll comes off by itself when the booth reports a new roll, whether you press **New roll loaded** here, on the booth, or on the Health page. Leave the box empty to stop counting.

### Merchandise Stock

![Merchandise list on the Stock tab: left, alert at, sold this week, and the Count and Restock buttons](/img/docs/products-stock-merchandise-list.webp)

- **+ Restock** adds new items to the count.
- **Count** sets the number after you count the shelf by hand. Type everything on the shelf, including items that wait for pickup.
- Sold items come off by themselves when the customer starts to pay, and go back if the payment isn't finished.

Low and sold out alerts follow the same notification switch as paper alerts.

Changing stock, spare rolls or pressing **New roll loaded** needs the **Operate booths** permission.

## Pickups

![Pickups tab: orders waiting for pickup with items, code, time, and Open and Hand over buttons](/img/docs/products-pickups.webp)

1. Ask the customer for the code on their share page, for example `7KQ2`.
2. Type it in the box and press **Find**. Only that order opens.
3. Give the items and press **Hand over**.

![One order: the code, each product with its quantity, Hand over and Cancel order](/img/docs/products-pickup-order.webp)

Each code works once. Type it again and the page shows who handed it over and when.

**Cancel order** puts the items back in stock. It does not send the money back: refund the customer in your payment gateway.

**Sold too many** means a payment arrived after the last item was sold. Give the item if you still have one, or cancel the order and refund it.

Handing over needs the **Operate booths** permission. A code for an [AI portrait print](../desktop-app/session-flow/sharing.md#the-share-page) is typed on the booth, not here.

## Related

- [Booth Prices and Payment](./booth-pricing.md)
- [Set Prices, Packages and Extra Prints](../tutorials/prices-and-packages.md)
- [Health](./health.md)
