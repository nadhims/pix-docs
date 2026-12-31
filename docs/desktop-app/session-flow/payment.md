---
sidebar_position: 3
title: Payment
description: When the Payment screen appears, the QR, voucher, coin and card steps, packages, tax and fees, voucher and pickup codes, and the idle timers.
tags: [desktop-app, photo-session, payment, qris]
---

# Payment

The Payment screen is where the customer pays for the photo session before choosing a template. This page covers when the screen shows, each of its steps, what the price card contains, which codes the voucher box accepts, and how long the booth waits before giving up. Prices and packages come from [Booth Prices and Payment](../../dashboard/booth-pricing.md); the screen's look comes from the Payment Screen tab of the UI Editor.

## When the Screen Shows

- The screen shows when **Payment on this booth** is on under **Booths > booth > Payment**. With the switch off, every session is free and the booth skips Payment, whatever payment methods the Payment page has. Booths on app 1.2.20 or older still show a voucher screen when the Payment page has the Voucher method on: update the app from [pixture.io/download](https://pixture.io/download). Do not price a session at 0 to make it free: 0 is not a price, and the booth refuses it.
- A Pix Starter (watermarked) computer always skips Payment.
- Before skipping, the booth confirms the session really is free with a fresh price check of up to 1.5 seconds, so an old cached price never lets a paid booth run free.
- While an event with **Pay Per Session** runs, the event's price and gateway replace the booth's.
- A booth set to **Central cashier** in a Multi-Booth group opens Payment directly on the code step, because the customer pays at the cashier and brings a code.

## The Price Card

Customers pick **Single**, **Double** (2 sessions) or **Group** (4 sessions) when you offer them, under your own names and session counts if you [changed them on Products](../../dashboard/booth-pricing.md#rename-a-package-or-change-its-sessions), and can add **additional sessions** with a stepper. The card shows the prints included, using the **Print format** from the booth's prices on Products: a 2 inch cut shows two strips per sheet, a triple strip three. That number is what the customer takes home; the printer still prints one sheet per print. After each session of a package, the booth shows **Session 2 of 2** (or 3 of 4, and so on) and waits for a tap on **Start**; with no tap in 3 minutes it goes back to the start screen and the rest of the package ends. **Tax** and **fees** appear as their own lines under the subtotal, either added on top or shown as included, and the tax label follows the currency (IVA for Mexico and Chile, for example). Every currency displays the way the dashboard shows it.

## Choose Your Print and How Many

When the booth has **Print types** priced (see [Print Types](../../dashboard/booth-pricing.md#print-types)), the guest picks the print before paying. On app 1.2.63 and later with the Light or Dark designs and the phone app's built-in booth screens, the order is Start, **Pay with**, **Choose your print**, **How many?**, payment, then Templates. Booths on older apps, and Classic designs, keep the older order described below.

<!-- SHOT-NEEDED: Choose your print with two print type cards and Next -->

- **Choose your print** shows one card per print type with its price. It is skipped when the booth sells only one type.
- **How many?** shows the packages (Single, Double, Group), a copies stepper with the extra copy price and a Save badge, and the **Total**. It is skipped when there is nothing to choose: one type, no packages and no copy price.
- **Pay with** comes first and has the payment tiles plus **Have a code?** (see [Codes on Pay with](#codes-on-pay-with)). The guest pays with the method picked there (QR, Card or Cash). With a code, that is the rest after the discount. On older booths, **Pay with** comes last and shows the chosen total on the QR tile, so the guest pays the number they saw.
- Prices show in your account's currency, in that currency's usual format, for example Rp 35.000 or $35.00.
- **Templates** then shows only frames of the chosen print type.
- A promo is applied to the total as in [Booth Prices and Payment](../../dashboard/booth-pricing.md#promos-vouchers-and-tickets-with-print-types).
- If you change a price while a guest is on How many?, the booth shows the new total with "Prices have changed. Please check your total." The guest is never charged an amount the screen did not show.

<!-- SHOT-NEEDED: How many? with packages, copies stepper, Save badge and Total -->

**Classic designs** have no Choose your print and How many? pages. The same two steps open in a popup over the Payment screen when the guest starts to pay, in the project's Popups look or the stock look.

<!-- SHOT-NEEDED: Classic popup, Choose your print step, Light popup style -->

**AI** keeps its own mode price and never asks. **Events** keep their own price and never show print types. **Extra prints** on the Sharing screen stay one flat price. The extra sessions stepper is hidden while print types are on, because How many? already has the packages.

### Add something extra?

On a booth that sells [merchandise](../../dashboard/products.md#before-the-payment), a popup offers the products after the customer presses **Pay**. **Skip** pays for the package only, **Pay** pays for everything at once, and the Paid screen shows a pickup code for the products. A booth with no products, an event, or a payment with coins or a free voucher doesn't show it. Needs 1.2.85.

### Codes on Pay with

On app 1.2.63 and later with the Light or Dark designs and the phone app's built-in booth screens, the guest types a code on **Pay with**, before choosing a print.

- The code is checked there but only used when the guest pays. If the guest walks away, the code is not used up.
- A **free voucher** is one Single of any print type the guest picks. **How many?** is skipped and there is nothing to pay.
- A **discount code** shows "CODE applied, -10%" and every price after it shows the list price crossed out. A percent voucher comes off the guest's whole total, package and copies too. An amount voucher takes that amount off the total. One discount per session.
- If a live automatic promo gives a better price, that price wins, the code is not used, and **Pay with** says "CODE: a better price applies".
- After a discount code, the code window shows **Pay the rest with:** and the booth's payment buttons (QR, Card, Cash). One tap goes straight to **Choose your print**. Closing the window keeps the code, and the guest picks a tile on **Pay with** instead.
- When the booth is offline, a code typed on **Pay with** is checked on the booth itself, as before. The offline static QR works as before.

## Steps

The screen starts on the methods you have designed, then moves to a sub-step:

- **QR / QRIS.** The booth shows a QR code from your payment gateway. In Indonesia that is QRIS through DOKU, Midtrans or Xendit, scanned with any banking or e-wallet app. In India it is a UPI QR through Razorpay, in Egypt a Kashier QR that opens its payment page, in Malaysia a DuitNow QR through HitPay, in the Philippines and Singapore the local QR through HitPay or Xendit, and in Thailand the local QR through Xendit. Elsewhere it is a Stripe QR code that opens the checkout on the customer's phone. The booth creates the charge only when the customer asks for it, so no bank QR is minted for a customer who just looks. The QR image is served through Pixture rather than fetched from the gateway directly, so it loads on venue networks that block other hosts. The code stays valid for the **Time to pay** set under **Checkout** on the booth's Payment tab.
- **Voucher.** On older booths and Classic designs, the customer types a code into the voucher box and taps the button or presses Enter. The box accepts 6, 7 or 8 character codes: single and batch vouchers from the dashboard's **Vouchers** page (6), package codes bought in the online voucher shop (7, they carry Single, Double or Group), and group codes bought at a Multi-Booth central cashier (8, they work at any booth in the group). Offline voucher codes are checked on the booth itself, so they work without internet. A voucher that covers the whole price goes straight to Payment Success.
- **Coin.** A running total while a coin or note acceptor sends keystrokes. See [Hardware Payments](../hardware-payments.md).
- **Card.** Waits for a card reader or cash system to report the payment. Outside Indonesia, Stripe Terminal card readers are the usual choice. Packages need a reader that can charge a variable amount.
- **Payment Success.** Every paid route ends here, including a voucher that covered everything. It dwells 3 seconds by default, and the customer can tap any empty area to continue sooner. A free session skips it.

## AI Portrait Pickup

On accounts with the AI portrait shop (available to beta accounts), a customer who bought a print on the share page gets a 7-character pickup code. They type it into the voucher box on this screen. The booth shows "Printing your portrait. Take it from the tray.", prints the portrait, and returns to Start after about 6 seconds.

## Timers

All three are page settings in the UI Editor under **Payment > Timeout**:

| Timer | Default | What happens |
|---|---|---|
| Idle on the Payment screen | 120 s (0 = never) | Back to Start |
| Idle on the Voucher, Coin or Card step | 60 s | Back to the payment methods |
| Success dwell | 3 s (0 = wait for a tap) | Continues to Template Selection |

On a Light project, running out of time on **Pay with** goes back to the Start screen and nothing is charged. No timer runs while a payment is in progress.

## Pay 1 Get 1

If a Pay 1 get 1 promo from **Marketing Studio > Promo** is live on the booth, a customer who has just paid is offered a free second session, optionally after leaving an email or phone number.

:::tip Test with a free voucher
A single-use free voucher lets you walk through the whole paid flow, prints and sharing included, without moving any money.
:::

## Related

- [Booth Prices and Payment](../../dashboard/booth-pricing.md)
- [Accept Payments](../../tutorials/accept-payments.md)
- [Hardware Payments](../hardware-payments.md)
- [UI Editor](../../dashboard/pix-design/ui-editor.md)
