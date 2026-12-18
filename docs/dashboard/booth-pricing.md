---
sidebar_position: 5
title: Booth Pricing
description: The Pricing tab of a booth, from the online shop link and the Payment on this booth switch to packages, prices per mode, print types, print format, timeout, extra prints, tax and fees.
tags: [dashboard, pricing, payments]
---

# Booth Pricing

Every booth has its own prices, set on **Booths > [booth] > Pricing**. The tab shows a live preview of the booth's payment screen on the left, so you see what customers will see before you save. Promos (including Pay 1 get 1) and the consent prompt are not here: they live in [Marketing Studio](./marketing-studio.md). Frame Lab prices live in [Pix Design > Frame Lab](./pix-design/frame-lab.md). The tab keeps one Pay 1 get 1 setting, **Ask for contact after Pay 1 get 1**.

![Booth Pricing tab, top: Sell sessions online card with the link, Copy, Open and a QR code](/img/docs/booth-pricing-tab.webp)

## Sell Sessions Online

The card at the top is this booth's online shop. Customers open the link on their phone, pick a package at the prices below, pay, and get a code the booth accepts even while offline. Print the QR at the booth or share the link ahead of an event. Online payment uses QRIS in Indonesia and card through Stripe elsewhere. **Copy** and **Open** are next to the link. The booth needs Pixture Photobooth 1.1.101 or newer to accept the 7-character codes. See [Sell Sessions Online](../tutorials/sell-sessions-online.md).

## Payment on This Booth

The switch under the Pricing heading decides whether customers pay at all.

| Setting | What the booth does |
|---|---|
| On | "Guests pay the prices below at the kiosk." |
| Off | Every photo session is free and the booth skips the Payment screen. Your prices are kept, so switching back on restores them |

With the switch off, the booth skips the Payment screen entirely, even when its UI project's Payment page has payment methods such as Voucher. Booths on app 1.2.20 or older still show a voucher screen when the Payment page has the Voucher method on: update the app from [pixture.io/download](https://pixture.io/download). A booth running an [event](./events.md) follows the event's own payment setting instead of this switch.

Free sessions are a switch, never a price of 0. The form refuses 0 and tells you to switch payment off instead. Booths on Pix Starter always run free, with the watermark.

## Price & Packages

![Pricing card with Payment on this booth on, the live booth preview with Single $8, Double $14 and Group $20, and the Price & packages sub-tab: Session price, Print format, prints included, Double, Group and Additional session price, with Save changes](/img/docs/booth-pricing-packages.webp)

| Field | What it sets |
|---|---|
| **Session price** | What one photo session costs, in the booth's currency. Must be above 0 |
| **Print format** | **Standard** (1 print per sheet), **2 inch cut** (2 per sheet) or **Triple strip** (3 per sheet). Display only: the booth shows customers how many pieces they take home without changing what the printer produces |
| **Prints included** | Sheets printed for a Single session |
| **Double session price** | Switch on to sell two sessions as one package, with its own Prints included |
| **Group session price** | Switch on to sell four sessions as one package, with its own Prints included |
| **Additional session price** | Switch on to let a customer add sessions on top of a package, at this price each |

Every print count on this tab is a number of **sheets**. A 4x6 sheet with a 2 inch cut is one sheet to the printer and two prints to the customer, so keep Prints included at 1 and set Print format to 2 inch cut; the payment screen then shows two prints. Setting the count to 2 would print two sheets.

Packages need a payment method that can charge a variable amount. A QR gateway or Stripe can; a fixed-price coin box cannot. See [Hardware Payments](../desktop-app/hardware-payments.md).

### Price per Mode

When the booth's UI project has two or more modes (see [UI Editor](./pix-design/ui-editor.md)), a **Price per mode** grid appears: one row per mode, with **Single**, **Double** and **Group** columns. "Each mode of this booth's Pix Design project can have its own price. Leave a box empty to use the booth's price." An empty box shows the booth's own price as a hint ("Booth price" when none is set); an empty Double or Group box on a booth that doesn't sell that package reads "Not sold". A mode without packages shows "Single only".

On a Multi-Booth, Price per mode shows when every booth in it runs the same Pix Design project with more than one mode; until then, set it on each booth's own Pricing tab.

### Print Types

A print type is a kind of print the booth makes, set by the template: **Photo 4R** (one 4x6 print), **Photo strips** (two 2x6 strips), **Two halves** (two 4x3 prints), **Three strips** and so on. When the booth's templates cover two or more kinds, a **Print types** card appears under Price per mode, with one row per kind the booth really offers. A kind with no template on the booth is not listed. Note templates never count.

<!-- SHOT-NEEDED: Print types card on the Pricing tab with two types, the Price box, read-only Double and Group, three copy price boxes and the old app line -->

| Field | What it sets |
|---|---|
| **On / Off** | Switch a type on to sell it. A type that is off, or has no price, is not offered to guests |
| **Price** | What a Single session costs for this type, for example Rp 40.000 for Photo strips. Must be above 0 |
| **Double** and **Group** | Read only. They follow the ratio of your booth prices: if the booth sells Double at 85% of two Singles, the type does too, rounded to the currency. A booth that does not sell Double or Group has only Single |
| **Extra copies** | Up to three prices for the 1st, 2nd and 3rd extra copy of each session, for example Rp 15.000, Rp 13.000, Rp 12.000. **The last row repeats** for every copy after it. With no rows, extra copies cost the booth's **Extra print price**; with neither, the guest cannot add copies |

A copy is one more print of the same session, so a Double with 2 copies adds the extra copy price for each of its 2 sessions. A package includes `prints included / sessions` copies per session (1 when no count is set), and a guest can take up to 10 copies per session.

With a type On, the booth's **Price per mode** only prices AI. Photo and Studio use the print type prices. Events keep their own price and never show print types.

:::note Older booths
Print types need Pixture Photobooth 1.2.56 or newer. Booths on app 1.2.55 or older charge the booth price above, as before. The card says so under the list. Update the app from [pixture.io/download](https://pixture.io/download).
:::

#### Promos, Vouchers and Tickets with Print Types

- **Percent off and amount off** promos apply to the whole total, the package and the extra copies.
- A **fixed price** promo (for example "Single Rp 30.000") lowers the package price of every type that costs more. Extra copies stay at their normal price.
- **Pay 1 get 1** works as before.
- On app 1.2.63 and later with the Light or Dark designs and the phone app's built-in booth screens, the guest enters a voucher on **Pay with**, before choosing a print. A **free voucher** is one Single of any print type the guest picks, and there is nothing to pay. A **percent voucher** comes off the whole total, package and copies too. An **amount voucher** takes that amount off the total. One discount per session, and the rest is paid with the method picked on **Pay with**. If a live promo gives a better price, the promo wins and the voucher is not used.
- On older booths, a **voucher** or **session ticket** covers one Single of the print type the guest chose. Everything above that (a Double, more copies) is paid as the remainder. A ticket worth less than that type's Single, for example one sold at the 4R price and used for strips, pays the difference.
- **Extra prints** on the Sharing screen are unchanged: one flat price.

## Time

![Pricing card on the Time sub-tab: Payment timeout of 300 seconds, with the live preview and Save changes](/img/docs/booth-pricing-time.webp)

**Payment timeout** is how long the booth waits for a payment before returning to the start screen, from 30 to 1800 seconds.

## Extra Prints

![Pricing card on the Extra prints sub-tab: Extra print price on the sharing screen switched on at $3.00, with Save changes](/img/docs/booth-pricing-extra-prints.webp)

Switch on **Extra print price (sharing screen)** to sell more copies after the session, on the sharing screen. Leave it off to hide the option.

## Tax & Fees

![Pricing card on the Tax & fees sub-tab: a 10% Sales tax, Charge to Guest, Fees with + Add fee, and Save changes](/img/docs/booth-pricing-tax-fees.webp)

| Field | What it sets |
|---|---|
| **Tax** | A percentage and a label, for example 11% and "PPN" in Indonesia, or your local VAT or sales tax |
| **Charge to** | **Guest**: added on top of the prices. **Included in the prices**: shown as incl. on the payment screen |
| **Fees** | **+ Add fee** adds a named fee, as an amount or a percentage of the subtotal, shown as its own line |

## Saving

Any change shows the save bar: "Unsaved changes" with **Cancel** and **Save changes**. Prices reach the booth on its next check-in.

## Currency

Prices are in the booth's currency, set under **Settings > Booth > Currency** on the booth page: the organization default, or a different one for this booth. Reports keep each currency apart and never convert. Fixed-amount vouchers work only at booths in their own currency. The gateway must charge that currency: rupiah works with every Indonesian gateway, INR needs Razorpay, EGP needs Kashier, PHP, THB and SGD work with Xendit, and any other currency needs Stripe.

## AI Portraits

Beta accounts see one more card, **AI portrait on the share page**: switch on **Sell AI portraits on the share page** with a **Price per portrait**, and optionally **Offer a print at this booth** with a **Digital + print price**, then **Save**. See [Sell AI Portraits](../tutorials/sell-ai-portraits.md).

:::tip Test with a voucher
Create a **Staff pass** voucher and run a real photo session to check the payment screen, the print count and the sharing screen before customers do.
:::

## Related

- [Accept Payments](../tutorials/accept-payments.md)
- [Payment Gateway Setup](../guides/payment-gateway-setup.md)
- [Vouchers](./vouchers.md)
- [Payment screen on the booth](../desktop-app/session-flow/payment.md)
