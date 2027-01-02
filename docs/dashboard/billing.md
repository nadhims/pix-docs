---
sidebar_position: 12
title: Devices
description: The Devices page, where you see which computers, phones and tablets hold a licence, add computers, buy Event Passes, and unlink or remove a computer.
tags: [dashboard, devices, computers, billing, subscription]
---

# Devices

One licence per device: every computer, phone or tablet that runs your booth uses its own.

Pix Pro is per computer. A computer running the Pixture Photobooth app is active while it holds Pix Pro from your subscription, an Event Pass, or the free trial. The **Devices** page shows the computers that are active right now, the phones and tablets on your account, how many your subscription allows, your unused Event Passes, and the buttons to buy more.

![Devices page of a Pix Pro account: Computers 21 of 21, Pix Pro Monthly, Event Passes, Pix AI credits, and the table with Computer, Booth, Last seen, Version, Plan and Manage](/img/docs/licenses-devices.webp)

## The Cards

| Card | What it shows |
|---|---|
| **Computers** | Active computers out of the number your subscription allows, for example "21 of 42" with "21 available" or "All in use" |
| **Your bill** | Your cycle, for example "Your bill · Monthly", the total, the renewal date ("Renews …"), and **Manage billing**. Rupiah accounts also see **Switch to yearly** or **Switch to monthly** here. See [One Bill](#one-bill) |
| **Event Passes** | Unused Event Passes, for example "3 unused", with **Buy Event Passes**. A running Event Pass adds a line such as "1 running on Mall Kiosk PC 2 until Oct 28, 18:00" |

Beta accounts also see a **Pix AI credits** box under the cards: credits left, with **Manage credits**.

## One Bill

Your account has one bill: one cycle, Monthly or Yearly, and one renewal date. Every computer you add joins that bill and renews on the same date as the others.

- After your first Pix Pro purchase, the **Get Pix Pro** checkout shows only your cycle and asks "Pick how many." In rupiah it adds the date, for example "Monthly · renews with your other devices on 3 Feb 2027".
- Buying the other cycle for a new computer is refused with "Your account pays yearly. New devices join that bill." Renewing a computer you already have is never refused.
- Your account keeps paying the way it first paid: by card through Lemon Squeezy, or in rupiah through DOKU, wherever you are.
- Event Passes are not on the bill. Buy them any time.

### Change Monthly or Yearly

- **Card:** open **Manage billing** on the **Your bill** card. It opens your Lemon Squeezy subscription page, where you change the plan or stop renewal.
- **Rupiah, monthly to yearly:** click **Switch to yearly** on the **Your bill** card. The popup reads "Switch to yearly for …?" and "Your devices renew on …", then **Pay**. It is one payment. Days you have already paid for and not used are taken off the price, and every computer, and Custom domain if you have it, renews one year from the day you pay.
- **Rupiah, yearly to monthly:** click **Switch to monthly**. Nothing changes until your yearly renewal: the card says "Switches to monthly on …", and from then on the bill is monthly. You can pay that bill from one month before its date. Changed your mind? Click **Keep yearly**.

While a bill payment is open, the switches, **Keep yearly** and new rupiah purchases wait until it is paid or expires.

## The Computers Table

Search by computer or booth name at the top of the page. The table lists every computer on your account: those on Pix Pro, an Event Pass or the trial, event computers, and computers that are paired to nothing.

| Column | What it shows |
|---|---|
| **Computer** | The computer's name. Click the pencil to rename it |
| **Booth** | The booth it is paired to, "On its event list" for an event computer, or "Not paired" |
| **Last seen** | When it last checked in |
| **Version** | The Pixture Photobooth app version it runs |
| **Plan** | **Pix Pro**, **Event Pass**, **Trial**, "Pix Pro, payment failed", **Needs a pass**, **Blocked**, **Watermarked** or **Not in use** |
| **Manage** (last column) | A button opening **Rename**, **Copy computer ID**, the renewal or end date ("Renews …" or "Ends …"), **Manage billing**, **Unlink**, and **Remove** for an event computer. Rename, Unlink and Remove need the **manage booths** permission |

A computer does not need activating by hand. When your subscription has a place to spare, the next computer that checks in takes it. An Event Pass is used at the booth, on the computer that needs it: on the event start screen or from the operator menu. When all of yours are running on other computers, the booth and the pairing popup say **Computer limit reached** and can [move one](../desktop-app/licence-on-the-booth.md#move-it-to-this-computer) without an unlink.

## Unlink

![Devices page Manage menu: Rename, Copy computer ID, Ends 7 Jan 2027 and Unlink](/img/docs/computers-manage-menu.webp)

**Unlink** (in the **Manage** menu) is the same Unlink as on the booth page. The popup says "It signs out at its next idle moment. Pix Pro goes back to your account for the next computer you pair." with **Cancel** and **Unlink**. The computer leaves its booth or event, and the next computer you pair takes the place. An Event Pass on the computer is not lost: it keeps running with the same end time, and the next event computer that starts its booth continues it. A computer in Kiosk mode cannot pick it up. Unlink never pauses an Event Pass or puts it back to unused: its 24 hours keep counting.

![Unlink confirm with Cancel and Unlink](/img/docs/computer-unlink-dialog.webp)

## Remove an Event Computer

**Remove** (in the **Manage** menu of an event computer) signs the computer out and takes it off your account, for one that is lost, sold or retired. Pix Pro on it goes back to your subscription, and a running Event Pass keeps running and goes to the next event computer that starts its booth. To run events on it again, pair it again with a code from an event page.

## Add a Computer

![Get Pix Pro checkout with Monthly $39.99 selected, Yearly $299.99 billed yearly with Best value, How many computers?, Volume pricing and the Order summary with Pay](/img/docs/licenses-add-devices.webp)

1. Click **Add computer** at the top of the page. If your subscription still has places free, a popup says "N computers available" and "Pair a computer to use one.", with the two ways to pair: **At a booth** and **At an event**. Click **Buy more** to go on, or **Got it** to pair instead.
2. In the **Add computer** popup, pick **Event Pass** (for an event) or **Pix Pro** (for regular use). Each has its own checkout.
3. **Pix Pro:** the checkout is titled **Get Pix Pro**. Pick **Monthly** or **Yearly** and set **How many computers?** with the stepper. Once your account pays for Pix Pro, only your cycle shows (see [One Bill](#one-bill)). Several at once earn a volume discount; open **Volume pricing** to see the price per computer at each quantity. If your plan already covers computers, the table ends with "After this purchase your plan covers N computers (X now + Y new)." **Event Pass:** the checkout is titled **Buy Event Pass**; set **How many computers?**. The price is flat; to run longer, extend from the event page. A checkout opened from an event brings you back to it.
4. Check the **Order summary** and **Total today** on the right, then click **Pay**.

| Plan card | Price | Note on the card |
|---|---|---|
| **Event Pass** | $5, Rp 85.000 in Indonesia | "One-time", "24 hours on one computer, starts when you use it" |
| **Monthly** | $39.99 per month, Rp 850.000 in Indonesia | "Per computer, cancel anytime" ("Per computer, prepaid month" in Indonesia) |
| **Yearly** | $299.99 per year (about $25 per month), Rp 6.500.000 in Indonesia | **Best value**, "Per computer, cancel anytime" ("Per computer, prepaid year" in Indonesia) |

![Get Pix Pro checkout with Volume pricing open: price per computer and discount for 1, 2 to 4, and 5 or more computers](/img/docs/licenses-volume-pricing.webp)

Outside Indonesia you pay with "Card, Apple Pay or PayPal via Lemon Squeezy", and Monthly and Yearly renew until you cancel. In Indonesia the checkout shows rupiah and "QRIS, virtual account or e-wallet via DOKU"; a rupiah purchase is prepaid and simply ends when its period ends. The Indonesian checkout also has a **Promo code** field with **Apply**. A code works once per account: an applied code shows "Applied. One use per account.", and a code you have used before shows "You've already used this promo code." A limited-time sale may also show, for example "Limited-time sale: 20% off Pix Pro", with the list price struck through.

![Get Pix Pro checkout as seen from Indonesia: Limited-time sale strip, rupiah prices with the list price struck through, prepaid notes and the Promo code field](/img/docs/licenses-add-devices-idr.webp)

Adding computers to a card subscription you already have shows **Confirm this charge** before anything is billed.

:::tip Events
Whether an event's computers are covered shows on the event itself: its **Computers** card says "All N computers have an Event Pass or Pix Pro." or how many still need one. See [Events](./events.md).
:::

## After You Pay

1. Back on the Devices page, **Verifying payment...** shows ("This usually takes a few seconds.") until your purchase lands. If it takes more than a minute it says **Taking longer than expected**: your money is safe, the purchase shows up by itself within a few minutes, and you can close the window.
2. **Payment successful** then opens with an order summary: **Plan** (for example **Pix Pro Monthly**), **Computers**, and **Renews on** for a card subscription or **Active until** for a rupiah purchase. An Event Pass shows **Passes** and **Starts**: "When you use it on the booth", or "After your free trial" while the trial runs (see [The Free Trial](#the-free-trial)).
3. Click **Continue**. Lucy opens once with the next step for your account:
   - **No computer paired yet:** install Pixture Photobooth on the booth computer and pair it with a code. Lucy's **Download the app** and **Show my pairing code** buttons take you there.
   - **A paired computer that has not taken the new Pix Pro yet:** it switches by itself the next time it checks in, within about 5 minutes, or straight away when you close Pixture Photobooth on that computer and open it again.
   - **The computer already runs it:** nothing to do. Photos print and share without the watermark.
   - **An Event Pass:** it waits in your account until you start it on the booth. See [Use an Event Pass on This Computer](../desktop-app/licence-on-the-booth.md#use-an-event-pass-on-this-computer).

A checkout opened from an event takes you back to the event instead.

## Before Pix Pro Ends

- An Event Pass or the free trial warns on the booth's idle screen 60 and 15 minutes before it ends. When it has ended, a popup on the booth names what ended (for example "Your Event Pass has ended") and offers **Manage devices**, a QR code to this page.
- About a day before the free trial ends, the account owner gets one email, "Your free trial ends soon". It is not sent once you have bought Pix Pro, or while an Event Pass you bought is waiting.
- A subscription that will not renew (cancelled, or a prepaid rupiah purchase) warns by email and a dashboard banner 7 days and 1 day before it ends.
- If a subscription renewal payment fails, you get an email and a dashboard banner at once, the computer's Plan column reads "Pix Pro, payment failed" and the booth shows a payment-failed banner. The computer keeps Pix Pro for a 3-day grace, then is blocked. Fix the card under **Settings > Pixture billing**.

## Cancelling and Invoices

Stop a card subscription from **Settings > Pixture billing > Manage subscription**. Pix Pro stays on the computer until the end of the paid period. Rupiah purchases are prepaid and end on their own. Invoices and receipts are under **Settings > Pixture billing**; see [Settings](./settings.md).

## The Free Trial

Every organization can start one free 3-day Pix Pro trial on one computer, with no card. Start it with **Start free trial** on the **You have a 3-day free trial** card in the **Pair a computer** popup, or from the Updates bell, and pick your booth: the trial goes on the computer paired to it. It starts when the booth computer connects. While it runs your account is Pix Pro on that computer. After 3 days that computer goes back to watermarked unless you buy Pix Pro. About a day before it ends you get one email, "Your free trial ends soon", unless you have already bought Pix Pro or an Event Pass. When it ends, a booth in Kiosk mode turns watermarked and an event computer (booth 1.2.60 or newer) stops starting sessions until it has an Event Pass or Pix Pro.

An Event Pass bought while the trial runs is saved for your next event: a computer on its trial cannot take a pass, because the trial already gives it clean output. The **Event Pass** option in **Add computer** says so while a trial runs, for example "Free trial runs until Nov 26. A pass bought now waits for your next event.". If the trial ends with a pass still unused, Lucy reminds you once on the dashboard and you get one email, "Your Event Pass is waiting".

## Pix Starter

![Devices page of a Pix Starter account: No computers yet, Pix Pro None, Event Passes 0 unused, and the Add computer button](/img/docs/licenses-starter.webp)

With no active computer the account is Pix Starter: the **Computers** card reads "No computers yet" and "Pix Starter runs one computer, watermarked." Every photo and print carries the Pixture watermark, and a second computer is refused at the pairing code. Booths, templates and screen designs are still yours to prepare. See [Plans](../pricing/plans.md).

## Pix AI Credits

Beta accounts have a **Pix AI credits** page: credits left, **Buy more**, the cost per image (1 credit), **How you pay** (a monthly plan or pay as you go) and credit packs of 100, 400 or 1000. Credits are separate from Pix Pro and do not change your computer count.

![Pix AI credits page: Credits left, Buy more, cost per image, How you pay, credit packs](/img/docs/licenses-ai-credits.webp)

## Related

- [Computers and Pairing](./device-management.md)
- [Plans](../pricing/plans.md)
- [Billing FAQ](../pricing/billing-faq.md)
- [Pix Pro on the Booth](../desktop-app/licence-on-the-booth.md)
