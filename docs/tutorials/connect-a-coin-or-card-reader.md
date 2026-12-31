---
sidebar_position: 12
title: Take Card, Coin and Cash Payments
description: Take money at the booth without a QR code, with a Stripe Terminal card reader, a coin or note acceptor, a Nayax reader or a Transpire QR DuitNow terminal on a CASH-Interface2 board, your own bridge on the local Hardware API, or cash at the counter turned into voucher codes.
tags: [tutorials, payments, hardware, coin, cash, nayax, cash-interface2, stripe-terminal, duitnow, transpire-qr, malaysia]
---

# Take Card, Coin and Cash Payments

A QR code through your payment gateway is the default way a booth gets paid. This tutorial covers the other ways money comes in: a Stripe Terminal card reader, a coin or note acceptor, a Nayax, Ingenico or ePort card reader or a Transpire QR DuitNow terminal on a CASH-Interface2 board, your own bridge on the booth's local Hardware API, and cash taken by a person at the counter. Every setup ends the same way: the photo session is recorded as paid in **Transactions**, with the amount, not as a free session.

Allow about 30 minutes for a keystroke setup once the hardware is wired, longer if you build a bridge.

## When to Use It

- **A self-service booth where many customers carry cash or cards, not a banking app.** A coin or note acceptor, or a card reader, lets them pay at the booth with no staff.
- **A mall booth outside Indonesia.** A Stripe Terminal reader lets customers tap or insert a card, with no app needed.
- **A booth in Malaysia.** A DuitNow QR terminal next to the booth lets customers pay with any Malaysian bank app.
- **A studio or café with a cashier.** The cashier takes cash and hands over a voucher code; the sale still lands in **Transactions**.

Customers who pay with a phone app already work with the QR code from your gateway, with no extra hardware: see [Accept Payments at the Booth](./accept-payments.md). A pop-up box you assemble on site rarely suits a coin box; voucher codes and QR do the job there.

## Before You Start

- **Pix Pro on the booth computer.** On Pix Starter the booth skips the Payment screen, so nothing can be charged.
- **Pixture Photobooth 1.1.87 or newer**, so that hardware payments are recorded as revenue.
- **The booth's prices set:** **Payment on this booth** on and a **Single** price on **Products** (see [Booth Prices and Payment](../dashboard/booth-pricing.md)). A cash system that starts the session records it at this price.
- **The hardware wired to the booth computer and configured on its own side:** coin values, the price, pulse or keystroke output. The CASH-Interface2 board needs its own 12 V supply; always unplug it before you connect an acceptor.
- **A Stripe gateway** if you use a Stripe Terminal reader; see [Create a Payment Gateway](./create-a-payment-gateway.md).

## What to Ask Your Supplier For

Pixture has no list of approved cash machines. What matters is how the machine reports the money. A coin acceptor or note validator (some suppliers say "money counter" or "bill acceptor") works when it connects in one of these ways:

- **Through a CASH-Interface2 board.** The acceptor sends pulses to the board, and the board passes the money on to the booth. This is the usual choice for coins and notes together, and it can pay change.
- **As a USB keyboard.** The acceptor, or an adapter on it, types one key per coin, note or pulse.
- **Through a bridge that calls a URL.** For suppliers with their own controller; see [Setup C](#setup-c-your-own-bridge-on-the-local-hardware-api).

You can send your supplier this: "Does it accept my currency's coins and notes, and does it give a pulse output, or type a key as a USB keyboard, for each coin or note?" A bank-style counter that only counts a stack of notes, with no such output, cannot be used for payment.

## Prepare

- **Read the hardware maker's manual first.** Coin values, note channels, pulse length and the price are set on the hardware or its own software, never in Pixture.
- **Pick a pulse value that divides every price.** The booth counts pulses or keystrokes, not money. With a Rp5.000 pulse, Rp25.000 and Rp30.000 both work; with a Rp10.000 pulse, Rp25.000 cannot be paid exactly.
- **Power off before wiring.** Unplug the CASH-Interface2 board's 12 V supply before you connect or move any acceptor or reader.
- **Have a test coin, note or card ready**, and a small price for the first run.

## Step 1: Pick Your Setup

| You have | Setup | What the customer does |
|---|---|---|
| A Stripe account and a Stripe Terminal reader | **A: Stripe Terminal** | Taps or inserts a card on the reader at the booth |
| A coin or note acceptor, or a Nayax, Ingenico or ePort reader, on a CASH-Interface2 board, at one fixed price | **B1: Start-gate** (recommended) | Pays on the reader first; the booth starts by itself and never shows a price |
| The same hardware, but you sell packages and want the amount on screen | **B2: Pay on the Payment screen** | Picks a package on the booth, then pays on the reader; the reader confirms |
| A coin box with a USB keyboard adapter, or a CASH-Interface2 typing one key per coin | **B3: Coins by keystroke** | Feeds coins while the booth counts them on screen |
| A booth in Malaysia that should take DuitNow QR at the booth | **B4: DuitNow QR terminal** (Transpire QR), then B1 or B3 | Scans a QR on the terminal with any Malaysian bank or e-wallet app |
| A PLC, bridge box or terminal that can call a URL | **C: Local Hardware API** | Whatever your bridge does |
| A person at the counter taking cash | **D: Voucher codes** | Pays the cashier, gets a code, types it into the Voucher box |

Which one fits your business is covered in [Payment Setups by Use Case](./payment-setups-by-use-case.md).

## Step 2: Turn On the Payment Methods

Every setup except the start-gate goes through the booth's Payment screen, and what that screen offers is set in the UI Editor.

1. Open **Pix Design > UI Editor**, open the booth's project and click **Payment** in the page list.
2. Under **Payment Methods**, turn on the methods the booth takes: **QR Pay** (the gateway, and a Stripe Terminal reader), **Debit/Credit Card** (a Nayax or another card reader from Setup B or C: it shows a tap-to-pay popup until the reader confirms), **Coin Acceptor** (it shows an insert-coins popup until enough is in) and **Voucher**. The last method on cannot be turned off.
3. **Advanced mode** turns those popups into full screens you design yourself, with a **Payment Success** page. Leave it off to keep the built-in popups.
4. **Enabled in session flow** is the switch the start-gate setup turns off. Click **Save**.

![UI Editor on the Payment Screen with Advanced mode, the QR Pay, Debit/Credit Card, Coin Acceptor and Voucher switches, and Enabled in session flow](/img/docs/steps/tutorials-connect-a-coin-or-card-reader--pix-design-ui-editor-payment.webp)

:::info The Card and Cash buttons appear once the booth has the hardware switched on
The built-in payment buttons only show what the booth can take. After **Coin Acceptor** and **Debit/Credit Card** are on here, the booth's **Hardware API** page decides the rest: **Enable keyboard coin input** brings up **Cash**, and **Enable local API** brings up **Cash** and **Card**. That is why the editor's preview can show only the QR and voucher buttons.
:::

## Step 3: Connect the Hardware

Follow the one setup from Step 1 that fits your hardware.

### Setup A: A Stripe Terminal Card Reader

Customers tap or insert a card on a reader at the booth. The payment goes through your Stripe account, the same gateway that otherwise shows a Stripe QR code. Stripe works worldwide, so this is the card option outside Indonesia.

1. Connect Stripe as in [Create a Payment Gateway](./create-a-payment-gateway.md) and run the test charge.
2. Register the reader in the Stripe Dashboard under **Terminal** and connect it to the booth's Wi-Fi.

   <!-- SHOT-NEEDED: hardware: a Stripe Terminal reader mounted beside a booth screen, cable-free, on the booth's Wi-Fi -->
3. On the Stripe gateway card under **Settings > Payment Gateway**, open **Card readers (Stripe Terminal)** and pick the reader in the booth's dropdown. It reads **No reader (QR payment)** until you do.
4. In the UI Editor, keep **QR Pay** on under Payment Methods and **Save**. The Stripe reader is paid through this switch: once a reader is picked, the button on the booth says **Card** instead of QR Pay. You do not need **Debit/Credit Card** for a Stripe reader.
5. Start a session on the booth, tap **Card**, and tap a card on the reader. The booth continues to the templates once Stripe confirms.

Packages work with this setup: the reader charges whatever amount the customer picked on screen.

**Before you buy a reader.** Stripe sells its readers in the Stripe Dashboard under **Terminal > Shop**, and which models you can order depends on the country of your Stripe account. A reader charges only in that account's own currency: a Malaysian Stripe account charges MYR, a US account USD. A booth priced in another currency gets "Card reader payment could not be started" instead of the tap screen, so set the booth's currency to match the account.

**What the customer sees.**

- **Approved card:** a moment after the tap the booth moves on and the session starts.
- **Declined card:** the reader shows the decline and the booth keeps waiting. To retry, the customer cancels and chooses the card method again, which sends a fresh charge to the reader.
- **Customer cancels:** cancelling the payment on the booth clears the reader's tap screen and cancels the charge, so nothing can go through later.

:::caution Keep the booth running until the payment is confirmed
The booth confirms a card payment by asking Stripe while its payment screen is open. If the booth is closed, restarted or loses power right after the tap, Stripe keeps the charge but no session is recorded. Find the payment in the Stripe Dashboard under **Payments** and refund it, or give the customer a voucher code.
:::

### Setup B: A CASH-Interface2 Cash System

A CASH-Interface2 (CI2) kit is a board plus its keystroke software. The board takes coin validators (NRI G13, RM5, EMP800 and pin-compatible), note validators (NV9, NV10) and, through its PULSE input or a PULSE adapter, cashless readers such as the Nayax ONYX, VPOS Touch and AMIT 3, Ingenico and ePort. Coins, notes and a card reader can all be on at once.

The software cannot call URLs. It presses a hotkey into the window whose title matches its "receiver name". The Pixture Photobooth app changes its window title per screen: `Pix - START` on the Start screen and `Pix - PAYMENT` on the Payment screen, so the cash system always knows where the booth is.

<!-- SHOT-NEEDED: hardware: a CASH-Interface2 board wired to a coin acceptor and a Nayax reader on its PULSE input, with the 12 V supply unplugged -->

All three CI2 setups use the booth's **Hardware API** page: open the operator menu (tap the top-right corner twice within 3 seconds and enter the PIN if one is set), then **Hardware API**. Its **CASH-Interface2 keystroke edition** section shows the same setup tables as below, so you can copy values while you stand at the booth.

#### Setup B1: Start-gate (recommended)

The customer pays the cash system first. When the credit reaches the price, the system presses **F13** and the session starts. The booth never shows a price, and the session is recorded as paid at the booth's session price.

| Where | Setting | Value |
|---|---|---|
| CI2 software | Receiver name | `Pix - START` |
| | Hotkey | `F13` |
| | Costs | Your session price |
| Nayax portal | Interface | PULSE |
| | Credit per pulse | Same as the session price |
| | Pulses per vend | 1 |
| CI2 board | Channel value | Same as credit per pulse |
| Pix Design | Payment screen | **Off** |
| | Session trigger | **F13 only** |
| Hardware API page | Treat F13 as the cash system's paid signal | **On** |

1. In the CI2 software, set the receiver name to `Pix - START`, the hotkey to **F13**, and the costs to your session price. For coins and notes, that is all; the board's channel values already carry each coin's worth.
2. For a Nayax reader, log in to the Nayax portal, open **Operations > Machines**, pick the reader and set the **Pulse/ccTalk** attributes: **Credit per Pulse** to your session price, **Number of Pulses per Vend** to 1, **Pulse Inhibit** to "03 - Inhibit Enabled and Active on logic 1", and the **Pulse Line Welcome Message** and **Pulse Title** to what the reader should display (the price and "1 Photo", for example). Save, send **Update Queue** from Actions, then reboot the reader so the settings take effect. Set the CI2 board's channel value to the same credit per pulse.
3. In the UI Editor, open the booth's project. For this setup it must be a **Classic** design (**New Project > Look > Classic**): on Light and Dark designs the **Touch to start** button stays on the Start screen, and a tap on it starts a session with no payment. On the **Payment** page, turn **Enabled in session flow** off. On the **Start** page, under **Session Trigger**, tick **F13** only and untick **Touch Screen**, the keys and **Start Button**, so nobody starts a session without paying. **Save**.

![UI Editor on the Start page of a Classic design, with only F13 ticked under Session Trigger](/img/docs/steps/tutorials-connect-a-coin-or-card-reader--pix-design-ui-editor-start.webp)

4. On the booth, open **Hardware API** and turn on **Treat F13 as the cash system's paid signal**. The page then lists **Checks for this booth**: a green dot when F13 is a session trigger, and a yellow warning while Touch Screen or the navigation keys are still on.

![The booth's Hardware API page with the Treat F13 as the cash system's paid signal switch marked](/img/docs/steps/tutorials-connect-a-coin-or-card-reader--hardware-f13.webp)

5. Tap **Start Booth** and feed the acceptor. The session starts by itself once the price is reached, and **Transactions** shows it with the session price.

:::caution Never add a second trigger to a paid start
F13 must stay the only session trigger. A Start Button or Touch Screen trigger next to it lets customers start for free, and the Hardware API page warns you while one is on.
:::

#### Setup B2: Pay on the Payment screen

The customer picks a package on the booth's Payment screen and pays on the reader or coin box from the Card or Coin popup. The booth puts the amount due in its window title, the cash system counts the money and presses **F13** once the amount is covered, and the booth records the session as paid at the amount on screen. This is the setup for packages and for a running total on screen.

| Where | Setting | Value |
|---|---|---|
| CI2 software | Receiver name | `Pix - PAYMENT` |
| | Detect partial | On (the title also carries the amount) |
| | Variable price | On, so it reads the `#amount#` from the title |
| | Hotkey | `F13` |
| Nayax portal | Interface | PULSE, single price or a menu the customer picks |
| Pix Design | Payment screen | **On** |
| | Payment methods | **Debit/Credit Card** and/or **Coin Acceptor** on |
| Hardware API page | Treat F13 as the cash system's paid signal | **On** |
| | Enable local API | **On**, so the Card and Cash buttons appear |

1. In the CI2 software, set the receiver name to `Pix - PAYMENT`, turn **Detect partial** and **Use variable price** on, and set the hotkey to **F13**. While the booth waits for a hardware payment its title reads `Pix - PAYMENT #<amount>#` in the currency's smallest unit, so the variable price follows whatever the customer picked.
2. In the UI Editor, keep the Payment Screen enabled and turn on **Debit/Credit Card** and/or **Coin Acceptor**. **Save**.
3. On the booth, turn on **Treat F13 as the cash system's paid signal** on the Hardware API page. With the Payment screen on, the page shows the receiver as `Pix - PAYMENT` and reminds you to enable the Card or Coin method. Turn on **Enable local API** on the same page too, or the built-in **Card** and **Cash** buttons stay hidden, then tap **Save & Apply**.
4. Test: start a session, pick a package, tap the card or coin method and pay. The popup closes on the F13 and the booth continues to the templates.

:::caution Packages need a reader that charges a variable amount
Pulse and keystroke setups are often one fixed price. The booth trusts the amount it showed, so a fixed-price reader plus a package reports more revenue than it collected. Confirm variable pricing on your own reader first; with a fixed price, keep packages off and sell the Single price only. The **Packages** card on Products says the same.
:::

![Products page with a booth picked: Packages with Single, Double, Group and Extra session, and the card reader note under them](/img/docs/products-booth.webp)

#### Setup B3: Coins by keystroke (no F13)

For a coin or note box with a USB keyboard adapter, or a CI2 set to type one key per coin or pulse. The booth counts the keystrokes itself while its **Insert Coins** or **Tap to Pay** popup is open, and the customer watches the total climb.

1. Set the acceptor to send one key (F1, for example) per unit of value; on a CI2 board, one keystroke per pulse.
2. In the UI Editor, turn on **Coin Acceptor** (and **Debit/Credit Card** for a pulse-per-credit reader) under Payment Methods. **Save**.
3. On the booth's Hardware API page, under **Keyboard coin input**:
   1. Turn on **Enable keyboard coin input**.
   2. Click the **Coin key** box and drop a coin (or press the key the hardware sends).
   3. Set **Value per keystroke** to what one keystroke is worth in the booth's currency. Fractional currencies settle correctly.
   4. Tap **Save & Apply**.

   ![The booth's Hardware API page, Keyboard coin input, with Enable keyboard coin input, Coin key, Value per keystroke and Save & Apply marked](/img/docs/steps/tutorials-connect-a-coin-or-card-reader--hardware-coin.webp)

4. Start a session, open the Coin popup, and feed the acceptor until the total is reached.

Keyboard coin input and the F13 paid signal do not mix: turning one on greys the other out, because in the start-gate the cash system does the counting.

:::caution Every price must be a whole number of pulses
The booth counts keystrokes, not money, and settles on the first one that covers the price. With **Value per keystroke** at Rp10.000 and a Rp25.000 package, the customer pays Rp30.000 (three pulses) and the booth records Rp25.000. The same goes for a Nayax reader's **Credit per Pulse** and a coin box's smallest coin. Pick a value that divides every price you sell, for example Rp5.000 for Rp25.000 and Rp30.000.
:::

:::info Notes, change and extra prints
Note validators work like coin validators; the CI2 board has a separate BILL plug and channel values for each note. Change is the cash system's job: the CI2 can pay change from up to two hoppers, and the booth never knows about it. Extra prints bought on the Sharing screen are always paid by QR code through the gateway; a reader or coin box does not cover them.
:::

#### Setup B4: A DuitNow QR Terminal in Malaysia (Transpire QR)

DuitNow QR is Malaysia's national QR standard, so almost every Malaysian bank and e-wallet app can pay it. Your payment gateway in Pixture cannot show a DuitNow QR yet (Stripe in Malaysia takes cards, not DuitNow). A **Transpire QR** terminal fills that gap: a small screen next to the booth shows a dynamic DuitNow QR, the customer scans and pays with their own app, and the terminal then sends coin-style pulses, the same signal a Nayax reader sends. On a CASH-Interface2 board those pulses drive setup B1 or B3 above, so nothing new is needed in Pixture.

Transpire QR (transpire.com.my) is a Malaysian company that builds these terminals for laundromats and vending machines. It is not part of Pixture: you buy the terminal and open the merchant account with Transpire, and the money settles to you through them. Pixture records the amount the booth counted, so **Transactions** shows the session as paid at that amount.

**Ask Transpire before you buy.** Their public pages do not list these, and they decide which setup you can run:

| Question | Why it matters |
|---|---|
| Can the terminal charge more than one amount (a menu, or any amount), or one fixed price? | Fixed price: use B1 with one session price and packages off. More than one amount: B3 can follow packages |
| What is one pulse worth, and can it be changed? | It becomes the **Credit per pulse** below. Every price you sell must be a whole number of pulses |
| Which model fits a machine that only needs a pulse output? | Transpire sells a TQR-DNQR panel and an MDB series for vending machines; a photo booth needs the pulse output |
| Terminal price, fees and payout time | Transpire does not publish them |
| Merchant registration | Expect to need your Malaysian business registration (SSM), as with any Malaysian payment provider |

**Wiring.** Transpire's terminal has an optically isolated pulse output with a configurable format, made to replace a coin acceptor's signal. Connect it to the CASH-Interface2 board's PULSE input (through a PULSE adapter if the board needs one), the way a Nayax reader is connected. Unplug the board's 12 V supply before you connect anything.

| Where | Setting | B1 start-gate (one price) | B3 counting (any amount) |
|---|---|---|---|
| Transpire terminal | Price | Your session price, in RM | The amounts customers may pay |
| | Credit per pulse | The whole session price (one pulse per session) | A small unit that divides every price, for example RM1 |
| CI2 board | Channel value | Same as credit per pulse | Same as credit per pulse |
| CI2 software | Receiver name | `Pix - START` | One keystroke per pulse, no receiver needed |
| | Hotkey | `F13` | The key it types per pulse (F1, for example) |
| Pix Design | Payment screen | **Off** | **On**, with **Debit/Credit Card** on |
| | Session trigger | **F13 only** | Your usual trigger |
| Hardware API page | Treat F13 as the cash system's paid signal | **On** | Off |
| | Keyboard coin input | Off | **On**, **Value per keystroke** = credit per pulse |

1. Set the booth's currency to **MYR** and its **Single** price on **Products** (see [Booth Prices and Payment](../dashboard/booth-pricing.md)).
2. Have Transpire set the terminal's price and pulse value to match the table. The terminal's pulse settings are on Transpire's side, not in Pixture.
3. Follow **B1** above for a single price: receiver `Pix - START`, **F13** as the only session trigger, and **Treat F13 as the cash system's paid signal** on.
4. Or follow **B3** to let the booth count: set the CI2 board to type one key per pulse, turn on **Debit/Credit Card** in the UI Editor, and on the Hardware API page turn on **Enable keyboard coin input** with **Value per keystroke** equal to one pulse. The Tap to Pay popup shows the amount received so far against the price, and continues once the price is covered.
5. Pay a real, small amount with a Malaysian bank app. Check that the session starts, that **Transactions** in the Pixture dashboard shows it at the price, and that the same payment appears in Transpire's own sales report.

:::caution Keep every price a whole number of pulses
The booth counts pulses, not ringgit. With RM10 per pulse and a RM15 package, the customer has to pay RM20 and the booth records RM15. Pick a pulse value that divides every price you sell, or sell one price with B1.
:::

### Setup C: Your Own Bridge on the Local Hardware API

If your hardware can make an HTTP request (a PLC, a bridge box, a card terminal with a webhook), the booth runs a small API on the computer.

1. On the booth, open the operator menu > **Hardware API**.
2. Turn on **Enable local API**. It listens on **Port** 14500 by default; change it if that port is taken.
3. Leave **Allow LAN access** off if the bridge runs on the booth computer itself; turn it on if the bridge sits elsewhere on the same network. The page shows this computer's address.
4. Tap **Save & Apply**; the **Access token** fills in. Read it off the screen and put it in your bridge. **Regenerate** issues a new token and invalidates the old one.

![The booth's Hardware API page with Enable local API, Port, Allow LAN access and Regenerate marked](/img/docs/steps/tutorials-connect-a-coin-or-card-reader--hardware-local-api.webp)

Every request must carry the token. The page lists the endpoints:

| Endpoint | Use it to |
|---|---|
| `GET /api/v1/status` | Read the current screen, the payment state, and the amount due with its currency, so the bridge takes the price from the booth instead of holding its own copy. `canStart` is `true` when a session can start now |
| `GET /api/v1/start` | Start a session, with the same guards as a customer tap. Refused (409) when the booth is not on the Start screen, or with `not_ready` when the camera is not ready, the computer is blocked or only checked-in guests can start |
| `GET /api/v1/payment-complete` | Mark the amount on the Payment screen as paid. Accepted only while the booth is waiting for a hardware payment; otherwise 409 |

A typical bridge polls `/api/v1/status`, waits until the booth is on the Payment screen, charges the amount it reads there, and calls `/api/v1/payment-complete` once the reader confirms. A start-gate bridge charges a fixed price first and calls `/api/v1/start`. Take money only while `canStart` is `true`, and give it back if `/api/v1/start` answers anything other than 202.

CASH-Interface2 gets the same protection without any setup: the window title is **Pix - START** only while a session can start, so the reader and the coin box stay closed when the camera is away.

If a customer puts in part of the price and leaves, the booth writes the amount to its log as money to give back.

### Setup D: Cash at the Counter, as Voucher Codes

For an attended booth where a person takes the cash, a batch of single-use voucher codes turns each payment into a ticket the booth understands, and keeps the revenue in your reports.

1. Open **Vouchers**, click **+ Create**, then **A batch of codes**.
2. Give the batch a **Name** (the venue and month, for example), set **How many codes** you need (6 characters each, up to 1000 per batch), and set **What is it?** to **Session ticket**: each code is a session someone has already paid for.
3. Enter the **Price paid per code**: your session price. That amount is attributed to each redeemed session in **Transactions**, so cash sales count as revenue.
4. Leave **Times each code works** at 1, restrict the batch to the booth under **Works at** if you like, set an **Works until** date for the end of the day or the event, and click **Make codes**. The batch and its codes appear under the **Batches** tab.

![A batch of codes window with Name, How many codes, What is it?, Price paid per code, Times each code works, Works at and Works until](/img/docs/steps/tutorials-connect-a-coin-or-card-reader--vouchers-create-batch.webp)

5. The cashier takes the money and hands over one code. On the booth's Payment screen the customer taps **Voucher** and types it; the booth accepts it and continues.

Keep **QR Pay** on as well, so customers who would rather pay on their phone still can. For customers who want to pay before they arrive, [Sell Sessions Online](./sell-sessions-online.md) does the same with a link instead of a cashier.

## Step 4: Run a Paid Test

1. Set a small price for the test, or use your real price with your own coins or card.
2. Start a session on the booth and pay with the hardware (or type a code for Setup D).
3. Watch the booth continue to the templates by itself, then finish the session.

## Check It Worked

- In the dashboard, **Transactions** lists the session with the amount the hardware reported or the code's value, not as a free session, and it counts toward **Total Revenue**.
- The dashboard home **Revenue** card picks it up as well.
- For a Stripe reader or a DuitNow terminal, the same payment shows in that provider's own report.

![Transactions page with the Total Transactions, Total Revenue, Payment Success and Session Completion cards and the session rows](/img/docs/steps/tutorials-connect-a-coin-or-card-reader--transactions.webp)

## Tips

- **Test after every change on the hardware side** (a new price, a new pulse value, a firmware update). The booth only counts what the hardware sends.
- **Keep QR Pay on next to the hardware.** A jammed coin slot or an offline reader should not stop a customer who can pay by phone.
- **Label the booth with what it takes:** "Coins Rp1.000 and Rp500, notes up to Rp50.000" saves customers feeding a note the acceptor rejects.
- **Empty the cash box on a schedule** and compare it with **Transactions** for the same days; a gap shows a hardware fault early.
- **An F13 start-gate booth shows no price.** Put the price on a sticker or on the Start screen design.

## Troubleshooting

| Problem | Why | Fix |
|---|---|---|
| Coins go in but nothing happens on the Start screen (B1) | The receiver name does not match the window title, or F13 is not ticked as a trigger | Use `Pix - START` exactly; tick **F13** on the Start Screen |
| Sessions start without payment (B1) | **Touch Screen** or **Start Button** is still ticked, or the design is Light or Dark and still shows **Touch to start** | Leave **F13** as the only session trigger, on a **Classic** design |
| The Card or Cash button is missing on the Payment screen | The method is off in the UI Editor, or the booth's hardware switch is off | Turn on **Coin Acceptor** or **Debit/Credit Card** in the UI Editor. On the Hardware API page, turn on **Enable keyboard coin input** (B3, Cash only) or **Enable local API** (B2 and C) |
| The Payment screen popup never closes (B2) | The receiver name is not `Pix - PAYMENT`, or Detect partial is off so the amount in the title is not read | Set the receiver name and turn Detect partial and Use variable price on |
| Paid sessions show as free in Transactions | **Treat F13 as the cash system's paid signal** is off, or the app is older than 1.1.87 | Turn the toggle on; update the app from the operator menu |
| The total on the Coin popup climbs by the wrong amount (B3) | **Value per keystroke** does not match the acceptor's unit | Correct one of them |
| The F13 toggle is greyed out on the Hardware API page | **Enable keyboard coin input** is on | Turn keyboard coin input off; the two setups do not mix |
| A Nayax reader shows "Cash only" | Its inhibit is active: the portal inhibit is on without the wire, or the CI2 software is not active (the board's yellow LED is off) | Fix it on the Nayax side first; for a test, disable the inhibit in the Nayax portal and restart the reader |
| A customer paid on the DuitNow terminal but the booth did not react (B4) | The terminal's pulse output is not reaching the CI2 board, or its pulse value does not match the channel value | Check the wiring to the PULSE input, then compare Transpire's credit per pulse with the CI2 channel value and **Value per keystroke** |
| The booth says "Card reader payment could not be started" (A) | The booth's currency is not your Stripe account's currency, or the reader is offline | Set the booth's currency to the account's currency; check the reader is online under **Terminal** in Stripe |
| A customer was charged on the reader but no session was recorded (A) | The booth closed or lost power after the tap, before it saw the payment | Find the payment under **Payments** in Stripe, then refund it or give the customer a voucher code |
| The Stripe reader is not in the dropdown | It is not registered on this Stripe account, or is offline | Register it under Terminal in Stripe and connect it to Wi-Fi |
| The bridge gets 409 | Wrong screen for that call | Poll `/api/v1/status`; call `/start` only on the Start screen and `/payment-complete` only while a payment is awaited |
| The bridge's requests are rejected | Missing or old token | Copy the current **Access token**; **Regenerate** invalidates the old one |
| The Payment screen never appears | **Payment on this booth** is off, or the computer is on Pix Starter | Turn the switch on; the computer needs Pix Pro |

## Related

- [Payment Setups by Use Case](./payment-setups-by-use-case.md)
- [Create a Payment Gateway](./create-a-payment-gateway.md)
- [Hardware Payments](../desktop-app/hardware-payments.md)
- [Payment](../desktop-app/session-flow/payment.md)
- [Booth Prices and Payment](../dashboard/booth-pricing.md)
- [Vouchers](../dashboard/vouchers.md)
