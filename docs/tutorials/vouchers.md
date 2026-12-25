---
sidebar_position: 9
title: Sell and Give Vouchers
description: Make voucher codes that pay for a photo session at the booth, as session tickets you sell for cash or ahead of time, or as staff passes for free tests and VIPs, one at a time or in batches.
tags: [tutorials, payments, vouchers, cash, staff]
---

# Sell and Give Vouchers

In this tutorial you will make voucher codes that pay for a session at the booth: a staff pass for your own tests, and a batch of session tickets to sell for cash. Then you redeem one at the booth, hand out the rest, and keep the list tidy. It takes about 15 minutes.

A voucher is a code the customer types on the booth's Payment screen instead of paying there. Pixture has two kinds:

- **Session ticket**: a session someone already paid you for, at the counter or ahead of time. Give it a price and it counts as revenue when it is used.
- **Staff pass**: a free session that is not a sale. For your tests, your crew, a VIP or a complaint you want to make right.

Discounts are not vouchers: a percentage or amount off is a promo, made in **Marketing Studio** (see [Run a Promo](./run-a-promo.md)).

## When to Use It

- **A booth with a person at the counter.** The cashier takes cash, hands over a ticket code, and the sale still shows in **Transactions** with its value.
- **A multi-booth studio.** Sell tickets at one counter; customers use them on whichever booth is free.
- **An event or brand activation.** Print 200 ticket codes on cards for the client to give out, each good for one session at your booth.
- **Testing and staff.** A staff pass lets you or your crew run a full session on a paid booth without paying yourself.

Want customers to pay online on their phone and get a code by themselves? Use [Sell Sessions Online](./sell-sessions-online.md) instead.

## Before You Start

- **Pix Pro on the booth computer, with payment on.** Codes are typed on the Payment screen, so a booth on Pix Starter, or with **Payment on this booth** off, never asks for one.
- **Voucher** switched on under **Payment Methods** on the booth design's **Payment** page in the UI Editor. It is on in the default design.
- **Internet on the booth.** The booth checks these codes with Pixture when they are typed.
- Owner or admin access (or a role that can manage vouchers).

## Prepare

- **Decide the value of a ticket.** Use the session price of the booth it is for, so your revenue in **Transactions** matches the cash in the till.
- **Name batches so you can find them later**: the place and the month ("City Mall cash, November"), or the client and the event.
- **Pick an end date.** Codes for a day or an event should expire at its end, so a code found weeks later cannot be used.
- **Plan how codes reach people.** Batch codes are 6 characters long; export them and print them on cards, receipts or stickers.

## Step 1: Open Vouchers

1. Click **Vouchers** in the sidebar.
2. The tabs sort your codes: **All**, **Made by you**, **Sold online**, **Staff passes** and **Batches**. **From promos** shows when a promo has codes.
3. Click **+ Create**.
4. **One code** makes one code you type yourself.
5. **A batch of codes** makes many random codes at once.

![Vouchers page with Vouchers in the sidebar, the tabs, + Create, One code and A batch of codes marked](/img/docs/steps/tutorials-vouchers--create-menu.webp)

## Step 2: Make a Staff Pass

1. Click **+ Create > One code** and type a **Code** you can remember (up to 50 characters, for example STAFFTEST).
2. Under **What is it?**, pick **Staff pass**. Set **Times it works** (1 means once; 30 means 30 sessions, for a whole crew). Choose a booth under **Works at** or leave **All booths**, and add a **Works until** date if you want one.
3. Click **Create code**.

![New code window with the code, Staff pass and Create code marked](/img/docs/steps/tutorials-vouchers--create-single.webp)

A staff pass never counts as revenue, so it does not make your sales look bigger than they are.

## Step 3: Sell Session Tickets in a Batch

1. Click **+ Create > A batch of codes** and type a **Name**.
2. Set **How many codes** (up to 1000; each is a random 6-character code), and pick **Session ticket** under **What is it?**.
3. Enter **Price paid per code**: the price the customer paid for one session. It counts as revenue when a code is used.
4. Leave **Times each code works** at 1, choose the booth under **Works at** if the tickets are for one booth, set **Works until** if they should end, and click **Make codes**.

![A batch of codes window with Name, How many codes, Price paid per code and Make codes marked](/img/docs/steps/tutorials-vouchers--create-batch.webp)

The batch appears under the **Batches** tab.

## Step 4: Hand Out the Codes

1. Open the **Batches** tab and click the batch's name. The page lists every code with its **Status**, **Redemptions** and **Last Redeemed**.
2. Click **Export CSV** to download the codes, then print them on cards or give the file to whoever prints them.

![Voucher batch page with the code list and Export CSV marked](/img/docs/steps/tutorials-vouchers--batch-codes.webp)

## Step 5: Use a Code at the Booth

1. The customer starts a session. On the Payment screen they tap the voucher button (**Use Voucher** in the default design) and type the code.
2. The booth checks the code with Pixture. A good code pays for one Single session and the session continues to the templates, with no charge.
   - On app 1.2.63 and later with the Light or Dark designs and the phone app's built-in booth screens, the guest types the code on **Pay with**, first.
   - The code is only used when they pay.
   - A free voucher is one Single of any print type they pick.
   - A percent voucher comes off the whole total. An amount voucher takes that amount off the total.
   - Prices show "CODE applied, -10%" and the list price crossed out.
   - If a live promo gives a better price, the promo wins and the code is not used. Pay with says "CODE: a better price applies".
   - The code window then shows **Pay the rest with:** and the payment buttons. One tap goes straight to **Choose your print**.
3. A code that cannot be used shows why: "This voucher has expired.", "This voucher has been fully redeemed.", "This voucher is not valid for this booth." or "This voucher is no longer active."

![The voucher window with a code typed in and Apply Voucher marked](/img/docs/steps/tutorials-vouchers--voucher-entry.webp)

## Step 6: Keep the List Tidy

Open the **...** menu at the end of a code's row.

- **Turn off** stops a code from working (a lost card, a staff member who left). **Turn on** lets it work again.
- **Add uses** gives a used-up code more uses, and a new end date if you want. On an expired code it is called **Extend**.
- **Delete** removes a code. To remove a whole batch, use the bin on the **Batches** tab.

## Step 7: Sell Tickets Online (Optional)

1. Click **Share links** at the top of the Vouchers page.
2. Next to **Online shop**, click **Copy**.

Customers open it on their phone, pick the booth and a package, pay through your gateway, and get a code the booth accepts even while it is offline. The whole setup is in [Sell Sessions Online](./sell-sessions-online.md).

![Vouchers page with Share links and Copy next to Online shop marked](/img/docs/steps/tutorials-vouchers--online-shop-link.webp)

## Check It Worked

- The code shows on the **Made by you** or **Staff passes** tab (batch codes under **Batches**).
- Typed at the booth, it starts a session without a payment.
- Its redemption count goes up, and a session ticket with a price shows in **Transactions** with that amount.

## Tips

- **Keep one staff pass for yourself** with plenty of uses and no expiry, restricted to your test booth. It is the fastest way to check a booth after a change.
- **One batch per place and month.** Exported lists then match your cash book, and an expired batch is easy to delete.
- **Restrict tickets to a booth** when booths have different prices, so a cheap ticket cannot be used on the expensive booth.
- **Give the price in the booth's currency.** A code with a price only works at booths priced in that currency.
- **Avoid look-alike letters in codes you type yourself** (I and 1, O and 0), so customers type them right the first time.

## Troubleshooting

| Problem | Why | Fix |
|---|---|---|
| The booth never asks for a code | The booth runs free (payment off or Pix Starter), or **Voucher** is off on the design's Payment Screen | Switch payment on and turn **Voucher** on under **Payment Methods** in the UI Editor |
| "This voucher is not valid for this booth." | The code is restricted to another booth (or another Multi-Booth group) | Make a code for this booth, or one for **All booths** |
| "This voucher has been fully redeemed." | All its uses are gone | **Add uses**, or make a new one |
| "This voucher has expired." | Its **Works until** date passed (in your business's time zone) | **Extend** it with a **New end date** |
| "This voucher is in IDR and cannot be used at this booth." (or another currency) | The code has a price in a different currency from the booth | Make the code at a price in the booth's currency |
| "Failed to validate voucher. Please try again." | The booth is offline; codes made on the Vouchers page are checked online | Get the booth back online; for offline sales use online shop codes |
| There is no discount option in **New code** | Discounts are promos | Make them in **Marketing Studio > Promo** |

## Related

- [Sell Sessions Online](./sell-sessions-online.md)
- [Run a Promo](./run-a-promo.md)
- [Take Card, Coin and Cash Payments](./connect-a-coin-or-card-reader.md) (Setup D, cash at the counter)
- [Accept Payments at the Booth](./accept-payments.md)
- [Vouchers reference](../dashboard/vouchers.md)
