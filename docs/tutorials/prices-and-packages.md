---
sidebar_position: 7
title: Set Prices, Packages and Extra Prints
description: On Products, set what a session costs at one booth, sell Double and Group packages and extra sessions, charge for extra prints, sell 2 prints of one session at a set price, price each mode, and add tax and fees, with the preview showing what customers will see.
tags: [tutorials, payments, pricing, packages, tax]
---

# Set Prices, Packages and Extra Prints

In this tutorial you will set a booth's session price, add packages for couples and groups, sell extra prints after the photos, and add tax and fees, while the preview shows the booth's payment screen exactly as customers will see it. It takes about 15 minutes per booth.

## When to Use It

- **A self-service mall booth.** One clear price per session, plus a **Double** and a **Group** package so friends who come together spend more in one go.
- **A multi-booth studio.** Each booth has its own prices on **Products**, so the themed booth can cost more than the plain one. A Multi-Booth group has its own prices on its group page, applied to every booth in the group.
- **A pop-up box at a festival.** Sell **Extra prints** on the Sharing screen: customers who love the strip pay for copies for their friends, right there.
- **A business that must show tax.** Add the tax rate and label, and choose whether it is added on top or already in the price.

Not needed for an event that the client pays as a flat fee: switch **Payment on this booth** off (or run the booth in an Event that is free for guests) and nobody sees a price.

## Before You Start

- **Pix Pro on the booth computer.** On Pix Starter the booth never shows the Payment screen, so prices are not used.
- **A payment gateway, connected and Active**, that charges in the booth's currency. See [Create a Payment Gateway](./create-a-payment-gateway.md).
- **The booth's currency set** on its **Settings** tab before you type prices.
- Owner or admin access to the dashboard.

## Prepare

- **Work out the package prices first.** A package should cost less per session than buying singles, or nobody picks it. For example, in Indonesia: Single Rp 35.000, Double Rp 60.000 (Rp 30.000 each), Group of 4 Rp 100.000 (Rp 25.000 each).
- **Count prints as sheets of paper.** The printer counts sheets. A 4x6 sheet cut into two 2x6 strips is one sheet to the printer and two prints to the customer. Set **Print format** to **2 inch cut** and the booth shows 2 prints per sheet; the number you type stays the number of sheets.
- **Know your paper cost** before you price **Extra prints**: one extra print is one more sheet, so the price should cover the sheet and leave a margin.
- **Coin box or pulse card reader?** Every price must be a whole number of pulses (see [Take Card, Coin and Cash Payments](./connect-a-coin-or-card-reader.md)), and fixed-price readers cannot charge packages.

## Step 1: Open the Booth's Prices

1. Click **Products** in the sidebar. The **Prices** tab shows a card for each thing you sell. To change one price at many booths, press its card; see [Prices](../dashboard/products.md#prices).
2. Pick the booth in the **Booth** menu above the cards. The left side is a live preview of the booth's payment screen; the right side holds **Packages** and **Extras**.

![Products page, Prices tab: the Booth menu, then a card per product with its price, digital files and merchandise](/img/docs/products-cards.webp)

## Step 2: Set the Price and the Packages

1. **Payment on this booth**: on. Off means every session is free and the booth skips the Payment screen; your prices are kept for later.
2. **Print format**: **Standard, 1 per sheet**, **2 inch cut, 2 per sheet** or **Triple strip, 3 per sheet**. It only changes the print counts customers read; printing itself is the same.
3. **Single**: type its **Price**, what one session costs. It must be more than 0. **Prints** is how many sheets a Single session prints, 1 to 20; leave it on **Default** to keep the printer's default copies. Single is always on.
4. **Double**: switch it on and enter the price for 2 full sessions. Its **Prints** is the total for the whole package, at least one per session.
5. **Group**: switch it on for 4 full sessions. Its **Prints** works the same way.
6. **Extra session**: switch it on to show a **+** button, so customers can add more sessions at this price each.
   To rename a package, type over its name, for example "Duo". To change how many sessions it gives, change **Sessions**: Double 2 to 5, Group 3 to 10. Both need app 1.2.81 or newer on the booth; see [Rename a package](../dashboard/booth-pricing.md#rename-a-package-or-change-its-sessions).
7. Click **Save changes**.

![Products page with a booth picked: the kiosk preview, Payment on this booth, Packages and Extras](/img/docs/products-booth.webp)

The **Sessions** column shows how many photo rounds each package gives; hover the info icon next to it for a reminder. Under the table, **Card reader booth? Check it can charge different amounts.** reminds you that packages need a reader that can charge a variable amount. That only matters for coin boxes and pulse card readers; QR and Stripe charge any amount.

## Step 3: Price Each Mode (Optional)

When the booth's Pix Design screen design offers two or more modes (Photo and AI, for example), a **Price per mode** grid appears under **Packages**.

1. Type a **Single** (and, where the mode sells them, **Double** and **Group**) price for each mode. Some modes are **Single only**.
2. Leave a box empty to use the booth's own price for that package.
3. Click **Save changes**.

![Price per mode grid under Packages for a booth whose design has four modes, with Save changes marked](/img/docs/steps/tutorials-prices-and-packages--price-per-mode.webp)

## Step 3b: Price Each Print Type (Optional)

When the booth's templates make two or more kinds of print (Photo 4R and Photo strips, for example), a **Print types** card appears under **Price per mode**.

1. Switch a type **On** and type its **Price**. Double and Group are worked out for you.
2. Under **Extra copies**, type up to three prices. The last one repeats for every copy after it.
3. Click **Save changes**.

<!-- SHOT-NEEDED: Print types card with Photo strips On at Rp 40.000 and copy prices Rp 15.000, Rp 13.000, Rp 12.000 -->

Guests then go from Start to **Pay with**, **Choose your print**, **How many?** and payment, and Templates shows only that print. This order needs app 1.2.63 or later with the Light or Dark designs and the phone app's built-in booth screens; older apps and Classic designs ask **Pay with** last. Booths on app 1.2.55 or older keep charging the booth price. More in [Booth Prices and Payment](../dashboard/booth-pricing.md#print-types).

## Step 4: Sell Extra Prints

1. Under **Extras** on the same page, switch on **Extra prints**.
2. Enter the price per copy. Click **Save changes**.

After the photos, the Sharing screen shows an **Extra prints** button. The customer picks how many, pays by QR through your gateway, and the printer runs the copies. The button only appears while a gateway is active and payment is on for the booth. If the booth also sells [merchandise](../dashboard/products.md#on-the-booth) on this screen, extra prints are the first item inside **Add-ons**, in the same payment.

You can also sell the digital files, such as the live photo or the single photos, on the customer's share page. See [Digital Files](../dashboard/products.md#digital-files).

### Two prints of one session at a set price {#two-prints-of-one-session}

**Double** is two photo sessions, not two prints of one session. To sell, for example, one session for £8 and a second print of the same photos for £15 in total:

1. Leave **Single** at £8.
2. Switch on **Extra prints** and set it to £7, the difference.
3. Switch **Double** off if you do not sell two sessions.

The customer pays £8, takes the photos, then buys the second print for £7 on the Sharing screen. To let customers choose the number of copies before they pay, use **Extra copies** in [Print types](#step-3b-price-each-print-type-optional), which shows when the booth's templates make two or more kinds of print.

If every session should come with two prints, set **Prints** on **Single** to 2 and price it for both. Prints are sheets of paper.

## Step 5: Set How Long Customers Have to Pay

1. Open the booth's **Payment** tab: **Booths**, **Configure** on the booth, then **Payment**.
2. Under **Checkout**, set **Time to pay**, from 30 to 1800 seconds: how long the booth waits for an unpaid session before it cancels it. 300 seconds (5 minutes) suits most QR payments.

![Booth Payment tab with Payment on this booth, the Prices list, Checkout and Sell online](/img/docs/booth-payment-tab.webp)

## Step 6: Add Tax and Fees (Optional)

Still under **Checkout** on the Payment tab:

1. **Tax**: the rate in percent (0 to 100) and the label customers see on the tax line, up to 20 characters. Leave the rate empty for no tax.
2. Choose **On top** (the tax is added to the prices) or **Included** (the line shows as incl.).
3. **+ Add fee** for a service fee: a name, **Amount** or **% of subtotal**, and the value. Up to 5 fees; each shows as its own line, and fees are taxed together with the subtotal. Click **Save changes**.

## Check It Worked

- On Products, the preview on the left shows your package cards and the total.
- The save bar reads **All changes saved**.
- Start a session on the booth: the Payment screen shows the same cards and total. The booth reads the price at the start of every session, so the next customer already sees a change.

## Tips

- **Three choices are plenty.** Single, Double and Group, or Single plus Extra session. More cards slow customers down at the booth.
- **Anchor with the Group price.** Showing a Group card at a lower price per session makes the Double look like the sensible choice.
- **Discounts are Promos, not prices.** For a happy hour or a launch week, keep these prices and add a promo in **Marketing Studio > Promo** (see [Run a Promo](./run-a-promo.md)).
- **Free for a day?** Switch **Payment on this booth** off and back on later; your prices are kept.
- **Same prices on many booths?** Put them in a Multi-Booth group and set them once on the group's **Cashier** tab.

## Troubleshooting

| Problem | Why | Fix |
|---|---|---|
| "Enter a price, or switch payment off above." | The session price is 0 or empty | Enter a price above 0, or switch **Payment on this booth** off for free sessions |
| "A price must be more than 0. Leave it empty to use the booth's price." | A box in **Price per mode** has 0 | Empty the box, or type a real price |
| A yellow banner says "This booth is in MYR but has no MYR price yet" (or another currency) and sessions run free | The booth's currency is not the account's currency, and the account-wide price does not carry over | Set a price for this booth on **Products** in its own currency |
| The booth prints twice as many sheets as expected | **Prints** was set to prints, not sheets, with **2 inch cut** | Set the count in sheets (1 sheet = 2 strips) |
| No **Extra prints** button on the Sharing screen | **Extra prints** is off, payment is off on the booth, no gateway is active, or the booth sells products and has them inside **Add-ons** | Switch them on, and activate a gateway. With products on sale, look inside **Add-ons** |
| Packages appear on the booth but a coin box only charges the single price | Pulse and keystroke readers are usually fixed price | Keep packages off on that booth, or use a reader that charges a variable amount |
| "Couldn't save changes. Check your connection and try again." | The save did not reach Pixture | Check your connection and click **Retry** |

## Related

- [Accept Payments at the Booth](./accept-payments.md)
- [Run a Promo](./run-a-promo.md)
- [Sell Sessions Online](./sell-sessions-online.md)
- [Take Card, Coin and Cash Payments](./connect-a-coin-or-card-reader.md)
- [Products](../dashboard/products.md)
- [Booth Prices and Payment reference](../dashboard/booth-pricing.md)
