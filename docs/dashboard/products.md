---
sidebar_position: 4.5
title: Products
description: The Products page, with a card for everything you sell and its price at every booth, one booth's prices with the kiosk preview, paid digital files, merchandise with pickup codes, and stock for paper and products with filters by booth, region and status, shared by the booths of a Multi-Booth.
tags: [dashboard, pricing, payments, paper, digital files, merchandise, pickup]
---

# Products

**Products** in the sidebar, under Booths, is where you set what guests pay at each booth, sell digital files and merchandise, and keep an eye on stock. It has three tabs: **Prices**, **Stock** and **Pickups**.

The **Staff page** button at the top right opens the page [your staff](./staff.md) sign in on, in a new tab. If you haven't added any staff yet, it opens **Staff > Team**, where you add them.

## Prices

![Products page, Prices tab: cards for Single, Double, Group, Extra session and Extra print, then Digital files, then a card per merchandise product and Add product](/img/docs/products-cards.webp)

Everything you sell has a card with its price, from the lowest to the highest across your booths, and how many booths sell it. Merchandise cards also show how many are left, and a **Low** or **Sold out** label.

Press a card to see its price at every booth. **Single**, **Double** and **Group** also show the sessions and prints each booth gives.

![The Double card open, renamed Couple: the pencil next to its name, Every booth with Set all, then one row per booth with its sessions, prints and price](/img/docs/products-card.webp)

- **Change a price, sessions or prints** in a booth's row and press **Save**. Only the booths you changed are saved.
- **The same at every booth**: type it in the top row, press **Set all**, check the rows and **Save**. A price for all shows when your booths use one currency.
- **Sessions**: Double runs 2 to 5 and Group 3 to 10, always more than Double. Single is always 1. A booth needs Pixture Photobooth 1.2.81 or newer to sell a package whose sessions you changed.
- **Prints** can't be fewer than the sessions, and go up to 20. Empty means your printer's default.
- **The pencil** next to the title renames Single, Double or Group at every booth that sells it, up to 20 characters. Press **Save** to keep the new name. Empty means your design's own words. To give one booth its own name, pick that booth in the **Booth** menu.
- **Leave a price empty** and that booth doesn't sell it. **Single** always has a price.
- **Free** means payment is off on that booth, or it has no price yet. Press the booth's name to change that.

Tax and fees stay as each booth has them. When booths use different names for a package, each booth's name shows under it.

### One Booth's Prices

Pick a booth in the **Booth** menu above the cards, or press its name in a card, to see everything that booth sells on this page.

![Products page with Pix Back Bay picked: the kiosk preview on the left, the Payment on this booth switch, Packages and Extras, and the save bar](/img/docs/products-booth.webp)

- **The kiosk preview** on the left shows the booth's own payment screen (the How many? page on Light and Dark designs, the package popup on others) with your prices, and changes as you type.
- **Payment on this booth** switches payment on or off, the same switch as on the booth's [Payment tab](./booth-pricing.md#payment-on-this-booth).
- **Packages**: Single, Double, Group and Extra session, each with its sessions, prints and price, plus the **Print format**, **Price per mode** and **Print types**. See [Packages](./booth-pricing.md#packages).
- **Extras**: what guests buy after the photos, **Extra prints** on the sharing screen and, with Pix AI, **AI portrait** on the share page. See [Extras](./booth-pricing.md#extras).

Changes show the save bar: **Cancel** and **Save changes**. Prices reach the booth on its next check-in. Time to pay, tax and fees are on the booth's [Payment tab](./booth-pricing.md#checkout).

Editing prices needs the **Manage booths** permission. Team members without it see the cards and prices but can't change them.

### Digital Files

Every digital file is free for your customers until you give it a price. The finished print picture is always free.

![The Digital files cards: Singles, Live Photo, GIF, AR Print and All files, each with its price](/img/docs/products-digital-files.webp)

| Card | What the customer pays for |
|---|---|
| **Singles** | Each photo on its own, all of them together |
| **Live Photo** | The short moving clip |
| **GIF** | The animation of the shots |
| **AR Print** | The live photo playing on the print |
| **All files** | Everything that is still locked, for one price |

1. Press a card and type a price for each booth, or type one price and press **Set all**.
2. Press **Save**. Photos taken from now on follow the new price.
3. To make a file free again, empty its price. It opens for everyone, older photos included.

![The Singles card open: one row per booth with its price, Free where the price is empty](/img/docs/products-card-digital.webp)

On the customer's page a file with a price has a small lock. Tapping it opens a payment sheet with the price. After they pay, the file opens right away and stays open on that page.

<div className="phone-row">
  <figure><img src="/img/docs/share-paid-files.webp" alt="The customer's page: Prints and GIF are free, Live Photo, Singles and AR Print have a small lock" /><figcaption>A lock on every file you sell.</figcaption></figure>
  <figure><img src="/img/docs/share-paid-files-pay.webp" alt="The payment sheet: Singles for $3 or All files for $5, and the Pay button" /><figcaption>The price shows when they tap one.</figcaption></figure>
</div>

Good to know:

- The booth needs its own payment gateway. Without one, every file stays free.
- Photos taken before you set the price stay free. So do files from events.
- **All files** shows only while two or more files are locked and it costs less than buying them one by one.
- **AR Print** plays the live photo, so a price on **Live Photo** locks AR Print too.
- **AirDrop**: a booth app older than 1.2.84 can still send the live photo by AirDrop or Share for free. The page tells you how many of your booths do.
- Tax and percentage fees are added as on [extra prints](./booth-pricing.md#extras). Sales show in [Transactions](./transactions.md) with the label **Digital files**.

The colours of the lock and the payment sheet are in [Microsite](./pix-design/microsite.md#paid-files).

### Merchandise

Sell physical products such as keychains, envelopes and magnets. Customers buy them on the booth, before the payment or on the Sharing screen, or later on their share page, and collect them from your staff with a pickup code. Selling on the Sharing screen needs Pixture Photobooth 1.2.82, and before the payment 1.2.85; the share page needs no update.

Press **Add product** at the end of the cards:

| Field | What it does |
|---|---|
| **Photo** and **Name** | What customers see. The same at every booth |
| **Description** | Optional, up to 120 characters: what the customer gets, like its size or material. Customers see it on the booth and the share page, and your staff see it too |
| **Sell it on** | **Booth and share page**, **Booth only** (its Payment and Sharing screens), **Share page only**, or **Not on sale** to stop selling without removing the product |
| **Low stock alert at** | You get an alert when a booth has this many left. Empty means no low alert |
| **Price** | Per booth, in the booth's currency. Empty means the booth doesn't sell it |
| **In stock** | Per booth, how many are on the shelf now, with items waiting for pickup |

![A product's card open: photo, name, Sell it on and Low stock alert at, then the price and stock at every booth](/img/docs/products-card-merchandise.webp)

To sell it at another booth later, open its card and type a price there. To stop at one booth, empty its price. The bin icon removes the product from every booth; orders already paid can still be collected.

To sell a product in a different place at one booth, for example on the share page only, pick that booth in the **Booth** menu and press **Edit** in its **Merchandise** list.

![Merchandise card with a photo, name, price and Edit button per product, and one product not sold at this booth](/img/docs/products-merchandise.webp)

Good to know:

- The booth needs its own payment gateway. Without one the page says so and customers see no products.
- Merchandise is for Kiosk sessions. It is not sold for events.
- Products added before 1.2.82 sell on the share page only, until you set **Sell it on** to **Booth and share page**.
- The booth sells while it is online, on computer booths. The page tells you when a booth's app is too old for it.
- Sales show in [Transactions](./transactions.md) with the label **Merchandise**. Products paid together with the session are part of that session's row, as **incl. add-ons**.

#### Before the payment

After the customer picks a package and presses **Pay**, the booth asks **Add something extra?** and shows your products with the total.

- **Pay** charges the package and the products together, in one payment.
- **Skip** charges the package only.
- **X** goes back to the packages.

The pickup code shows on the Paid screen and again on the Sharing screen. If a product sells out while the customer is choosing, the booth says so and asks again; the amount never changes without them seeing it.

The booth asks only when the customer pays by QR or on its Stripe card reader. With coins, another card machine or a free voucher it goes on as before. There is nothing to switch on: every product that sells on the booth is offered. Needs Pixture Photobooth 1.2.85.

![The Add something extra popup: products with photo and price, the total, Skip and Pay](/img/docs/payment-add-ons.webp)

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

![Stock tab, Paper list: search, booth, region, status and order on top, then each booth's printer count, spare rolls and sessions left](/img/docs/products-stock-paper-filters.webp)

Search by booth or product, or pick a **booth** or a **region**. The booth menu shows when you have two or more booths, the region menu when your booths have regions. The order menu puts what runs out first on top, or sorts by name, spare rolls or best sellers. Each list shows ten rows a page.

| List | What it shows |
|---|---|
| **Needs restock** | Booths whose printer roll is low (**Change roll**, the same rule as the [Health](./health.md) page) or that have 1 spare roll or none (**Buy paper**), and merchandise that is low or sold out |
| **Paper** | Per booth: the sheets left **In the printer** (from the booth's paper counter or its printer), the **Spare rolls** on your shelf, and about how many **Sessions left** that covers, based on the booth's prints per session over the last 30 days |
| **Merchandise** | Per booth: how many are left, the alert number, how many sold this week and how many paid items wait for pickup |
| **History** | Paper and merchandise together: rolls, sales, restocks and counts, with who did it |

Each list has its own filter next to the order menu:

| List | What you can filter by |
|---|---|
| **Needs restock** | Paper or merchandise |
| **Paper** | **Low** (the roll is low, or 1 spare roll or none), **Enough paper**, **Not reported** (the booth hasn't sent a paper count) or **Offline** |
| **Merchandise** | **Low**, **Sold out**, **In stock** or **Waiting for pickup** |
| **History** | The kind of change (paper, sold, restocked, counted or order cancelled), and the last 7, 30 or 90 days |

**Spare rolls** is a count you keep: type how many rolls you have for that booth and press **Save**. One roll comes off by itself when the booth reports a new roll, whether you press **New roll loaded** here, on the booth, or on the Health page. Leave the box empty to stop counting.

### Stock of a Multi-Booth {#multi-booth-stock}

The booths of a [Multi-Booth](../guides/multi-booth-setup.md) stand in one place, so they share one stock. They are one line in the lists, and the arrow opens each booth.

- **Products and spare rolls are shared.** A sale, a restock or a count at one booth changes the number for all of them.
- **Paper in the printer stays per booth**, with its own **New roll loaded** button.
- **When a booth joins the group**, its stock is added to the shared stock. **When it leaves**, it starts at 0 and the others keep what is there.

### Merchandise Stock

![Merchandise list on the Stock tab: left, alert at, sold this week, and the Count and Restock buttons](/img/docs/products-stock-merchandise-filters.webp)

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
- [Microsite (Share Page)](./pix-design/microsite.md)
- [Health](./health.md)
