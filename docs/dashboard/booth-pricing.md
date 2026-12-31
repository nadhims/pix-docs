---
sidebar_position: 5
title: Booth Prices and Payment
description: Where a booth's prices live (Products) and what its Payment tab holds, from the Payment on this booth switch and packages, prices per mode and print types to extras, time to pay, tax, fees and the online shop.
tags: [dashboard, pricing, payments]
---

# Booth Prices and Payment

Every booth has its own prices. They are set in two places:

- **Products > Prices**, with the booth picked: the kiosk preview, **Packages** and **Extras**. See [Products](./products.md).
- The booth's **Payment** tab (**Booths > [booth] > Payment**): the **Payment on this booth** switch, a short list of the booth's prices with **Edit on Products**, **Checkout** (time to pay, tax and fees), **Sell online** and **Ask for contact after Pay 1 get 1**.

Promos (including Pay 1 get 1) and the consent prompt live in [Marketing Studio](./marketing-studio.md). Frame Lab prices live in [Pix Design > Frame Lab](./pix-design/frame-lab.md). The **More for this booth** row at the bottom of the Payment tab links to Promos, Frame Lab and Consent.

![Booth Payment tab: Payment on this booth, the Prices list with Edit on Products, Checkout with time to pay, tax and fees, and Sell online](/img/docs/booth-payment-tab.webp)

## Payment on This Booth

The switch at the top of the Payment tab, and of a booth's prices on Products, decides whether customers pay at all.

| Setting | What the booth does |
|---|---|
| On | "Guests pay this booth's prices." |
| Off | Every photo session is free and the booth skips the Payment screen. Your prices are kept, so switching back on restores them |

With the switch off, the booth skips the Payment screen entirely, even when its UI project's Payment page has payment methods such as Voucher. Booths on app 1.2.20 or older still show a voucher screen when the Payment page has the Voucher method on: update the app from [pixture.io/download](https://pixture.io/download). A booth running an [event](./events.md) follows the event's own payment setting instead of this switch.

Free sessions are a switch, never a price of 0. The form refuses 0 and tells you to switch payment off instead. Booths on Pix Starter always run free, with the watermark.

## Packages

On **Products > Prices** with the booth picked. The kiosk preview on the left shows the booth's payment screen with these prices as you type.

![Products page with a booth picked: the kiosk preview, Packages with Single, Double, Group and Extra session, and Extras](/img/docs/products-booth.webp)

| Row | What it sets |
|---|---|
| **Single** | One photo session. Always on: tapping its switch offers to turn off payment instead, because a booth that charges sells at least Single |
| **Double** | Two sessions as one package, or 2 to 5 if you change **Sessions**. Switch on to sell it |
| **Group** | Four sessions as one package, or 3 to 10 if you change **Sessions**. It must have more sessions than Double. Switch on to sell it |
| **Extra session** | Lets a customer add sessions on top of a package with the + button, at this price each |

**Double and Group are more sessions, not more prints.** To sell a second print of the same session, use **Extra prints**; see [Two prints of one session](../tutorials/prices-and-packages.md#two-prints-of-one-session).

Each row has the package's name, **Sessions** (how many photo rounds the guest gets), **Prints** and **Price** in the booth's currency, above 0. A package's Prints is its total and can't be lower than its Sessions.

### Rename a Package or Change Its Sessions

- **Name**: type your own name over Single, Double or Group, up to 20 characters, for example "Duo" or "Squad". Leave it empty for the standard name. The booth, the online shop and the order email show your name. It wins over the package text set in [Pix Design](./pix-design/ui-editor.md).
- **Sessions**: type the number for Double or Group. Single and Extra session are always 1.

Both need Pixture Photobooth 1.2.81 or newer on the booth. An older booth keeps showing the standard names. It also hides a package whose Sessions you changed, so a guest never pays for 3 sessions and gets 2. Products then says which version the booth runs and to update it. A Central cashier product with changed Sessions appears once every booth in the group runs 1.2.81. Events with **Pay Per Session** always use the standard packages.

### Print Format

**Print format** above the table is **Standard, 1 per sheet**, **2 inch cut, 2 per sheet** or **Triple strip, 3 per sheet**. It is display only: the booth shows customers how many pieces they take home without changing what the printer produces.

Every print count here is a number of **sheets**. A 4x6 sheet with a 2 inch cut is one sheet to the printer and two prints to the customer, so keep Prints at 1 and set Print format to 2 inch cut; the payment screen then shows two prints. Setting the count to 2 would print two sheets.

Packages need a payment method that can charge a variable amount. A QR gateway or Stripe can; a fixed-price coin box cannot. The line **Card reader booth? Check it can charge different amounts.** under the table says the same; **Why** opens the details. See [Hardware Payments](../desktop-app/hardware-payments.md).

### Price per Mode

When the booth's UI project has two or more modes (see [UI Editor](./pix-design/ui-editor.md)), a **Price per mode** grid appears: one row per mode, with **Single**, **Double** and **Group** columns. "Each mode of this booth's Pix Design project can have its own price. Leave a box empty to use the booth's price." An empty box shows the booth's own price as a hint ("Booth price" when none is set); an empty Double or Group box on a booth that doesn't sell that package reads "Not sold". A mode without packages shows "Single only".

On a Multi-Booth, Price per mode shows when every booth in it runs the same Pix Design project with more than one mode; until then, set it on each booth's own prices on Products.

### Print Types

A print type is a kind of print the booth makes, set by the template: **Photo 4R** (one 4x6 print), **Photo strips** (two 2x6 strips), **Two halves** (two 4x3 prints), **Three strips** and so on. When the booth's templates cover two or more kinds, a **Print types** card appears under Price per mode, with one row per kind the booth really offers. A kind with no template on the booth is not listed. Note templates never count.

<!-- SHOT-NEEDED: Print types card on Products with two types, the Price box, read-only Double and Group, three copy price boxes and the old app line -->

| Field | What it sets |
|---|---|
| **On / Off** | Switch a type on to sell it. A type that is off, or has no price, is not offered to guests |
| **Price** | What a Single session costs for this type, for example Rp 40.000 for Photo strips. Must be above 0 |
| **Double** and **Group** | Read only. They follow the ratio of your booth prices: if the booth sells Double at 85% of two Singles, the type does too, rounded to the currency. A booth that does not sell Double or Group has only Single |
| **Extra copies** | Up to three prices for the 1st, 2nd and 3rd extra copy of each session, for example Rp 15.000, Rp 13.000, Rp 12.000. **The last row repeats** for every copy after it. With no rows, extra copies cost the booth's **Extra print price**; with neither, the guest cannot add copies |

A copy is one more print of the same session, so a Double of 2 sessions with 2 copies adds the extra copy price for each of its 2 sessions. A package includes `prints included / sessions` copies per session (1 when no count is set), and a guest can take up to 10 copies per session.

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

## Extras

What guests buy after the photos, also on **Products > Prices** with the booth picked.

| Row | What it sets |
|---|---|
| **Extra prints** | More copies on the sharing screen, at this price each. Switch it off to hide the option. On a booth that sells [merchandise](./products.md#on-the-booth) there, they are inside **Add-ons** (1.2.83) |
| **AI portrait** | Pix AI accounts only. One AI portrait per guest on the share page, at this price. See [Sell AI Portraits](../tutorials/sell-ai-portraits.md) |
| **AI portrait + print** | Shows while AI portrait is on. Switch it on to let the guest also pick up one 4x6 print at this booth, at this price |

The AI portrait rows save on their own: change them and click **Save AI portrait** under them.

## Checkout

On the booth's **Payment** tab.

| Field | What it sets |
|---|---|
| **Time to pay** | How long the booth waits for a payment before returning to the start screen, from 30 to 1800 seconds |
| **Tax** | A percentage and a label, for example 11% and "PPN" in Indonesia, or your local VAT or sales tax. **On top** adds it to the prices; **Included** shows it as incl. on the payment screen |
| **Fees** | **+ Add fee** adds a named fee, as an **Amount** or a **% of subtotal**, shown as its own line |

## Sell Online

The **Sell online** card on the Payment tab is this booth's online shop. Customers open the page on their phone, pick a package at the booth's prices, pay, and get a code the booth accepts even while offline. Print the QR at the booth or share the link ahead of an event. Online payment uses QRIS in Indonesia and card through Stripe elsewhere. **Copy link**, **Open page**, a QR code and **Download QR** are on the card; **Payment gateway**, **Sold codes** and **How it works** link to the setup. The booth needs Pixture Photobooth 1.1.101 or newer to accept the 7-character codes. See [Sell Sessions Online](../tutorials/sell-sessions-online.md).

## Saving

Any change shows the save bar: "Unsaved changes" with **Cancel** and **Save changes**. One save keeps both the prices and the Payment tab settings, and prices reach the booth on its next check-in. If a mistake is on the other page (for example a missing price while you are on the Payment tab), the save bar says what it is and where to fix it.

## Currency

Prices are in the booth's currency, set under **Settings > Booth > Currency** on the booth page: the organization default, or a different one for this booth. Reports keep each currency apart and never convert. Fixed-amount vouchers work only at booths in their own currency. The gateway must charge that currency: rupiah works with every Indonesian gateway, INR needs Razorpay, EGP needs Kashier, PHP and SGD work with HitPay or Xendit, THB with Xendit, MYR with HitPay, and any other currency needs Stripe.

:::tip Test with a voucher
Create a **Staff pass** voucher and run a real photo session to check the payment screen, the print count and the sharing screen before customers do.
:::

## Related

- [Products](./products.md)
- [Accept Payments](../tutorials/accept-payments.md)
- [Payment Gateway Setup](../guides/payment-gateway-setup.md)
- [Vouchers](./vouchers.md)
- [Payment screen on the booth](../desktop-app/session-flow/payment.md)
