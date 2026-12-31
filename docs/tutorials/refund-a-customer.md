---
sidebar_position: 13
title: Refund a Customer
description: What to do when a customer paid but got no photo or was charged twice. Try a reprint first, then refund the payment in your own Stripe, Midtrans, HitPay, Razorpay, DOKU, Xendit or Kashier account.
tags: [tutorials, refund, payments, transactions, gateway, reprint]
---

# Refund a Customer

Customers pay straight into your own payment gateway account. Pixture never holds that money and has no refund button, so you refund in your gateway's dashboard. In this tutorial you will find the session, try to save it with a reprint, and refund the payment if you still need to. Allow about 10 minutes.

This page is about your customers' money. For your own Pix Pro or Event Pass, see [Can I get a refund?](../pricing/billing-faq.md#can-i-get-a-refund).

## Before You Start

- Ask the customer for the booth, the time and the amount. A screenshot of their payment helps.
- You need a login to your payment gateway that is allowed to refund.

## Step 1: Find the Session

1. Open **Transactions** in the dashboard, pick the booth and the day, and find the row by its time and amount.
2. Click **Validate** (the magnifier in **Actions**) if you are not sure the money arrived. It asks your gateway about this one payment.
3. Open **Gallery**, pick the same booth and day, and look for a photo from that time.

The payment time and the photo time can be a few minutes apart, because the customer pays before the photos are taken.

## Step 2: Try to Save the Sale

| What went wrong | Try this first |
|---|---|
| The photo did not print | On the booth: operator menu > **Admin Panel** > **Print history** > **Print again** |
| The customer has already left | **Gallery**: click the photo and send them the share page, or **Download** it and print it for them |
| They paid but the booth never started | Give them a free [voucher](./vouchers.md) for a new session |
| They were charged twice | Go to Step 3 and refund one of the two payments |

If the customer still wants their money back, continue.

## Step 3: Refund in Your Payment Gateway

Log in to your gateway's own dashboard, not Pixture. Check the date, time and amount before you confirm.

### Stripe

1. Open **Payments** and find the payment.
2. Open its **⋯** menu and click **Refund payment**.
3. Keep the full amount, or type a smaller one.
4. Choose a reason and click **Refund**.

Stripe does not give back its processing fee, and the refund comes out of your Stripe balance. A card refund can take 5 to 10 business days to reach the customer. See [Stripe's refund guide](https://docs.stripe.com/refunds).

### Midtrans

1. In the Midtrans dashboard, open **Transactions** and find the payment.
2. On its detail page, click the refund button. If it is not active, ask Midtrans to turn refunds on for your account.
3. Fill in **Refund Amount** and **Reason for Refund**, then click **Refund**.

The payment must be in **Settlement** status. QRIS has a deadline that depends on the customer's app: some QRIS payments can be refunded for only 7 days, so do it soon. See [Midtrans's refund guide](https://docs.midtrans.com/docs/how-can-i-refund-transaction).

### HitPay

1. Open **Transactions** and click the payment.
2. Click **Refund**. Leave the amount empty for a full refund, or type a smaller one.
3. Click **Confirm**.

Your HitPay balance must cover the refund, and HitPay does not give back its fee. See [HitPay's refund guide](https://docs.hitpayapp.com/payments/refund).

### Razorpay

1. Open **Transactions > Payments** and select the payment. It must be **Captured**.
2. Click **Issue Full Refund** or **Issue Partial Refund**, then confirm.

See [Razorpay's refund guide](https://razorpay.com/docs/payments/refunds/issue).

### DOKU, Xendit and Kashier

Refunds for QR payments depend on the customer's bank or e-wallet and on your account, and not every payment can be refunded from the dashboard. Contact your gateway's support with the payment's reference number, date, time and amount, and ask how to refund it. Do it soon, because gateways set a deadline.

If your gateway cannot send the money back, you can pay the customer yourself by bank transfer. Keep the receipt.

### Coins, notes and cash

There is no gateway, so give the money back by hand and write it down.

## Check It Worked

- The payment shows as refunded in your gateway's dashboard.
- Tell the customer the refund is on its way and how long their bank or e-wallet may take.

:::caution Pixture may still count the sale
A Stripe refund does not change the row in **Transactions**: it still says **Success** and stays in **Total Revenue**. Other gateways may not update by themselves either. Write refunds down and take them off when you compare the month with your gateway's report.
:::

## Troubleshooting

| Problem | Why | Fix |
|---|---|---|
| I cannot find the payment in my gateway | Wrong account, or the page is in test mode | Check which gateway the booth uses, then search by date and amount |
| I cannot find it in Transactions | The booth lost internet during the payment | **Sync with payment gateway** for that day |
| There is no refund button | Your login may not have permission, or this payment method cannot be refunded there | Ask the account owner, then your gateway's support |
| The refund is pending or fails | Your gateway balance is too low | Top up, or wait for new sales |
| Several sessions did not print | The printer needs attention | See [Printer Problems](../troubleshooting/printer.md) before you take more payments |

## Related

- [Find a Photo or a Payment](./gallery-and-transactions.md)
- [Payment Problems](../troubleshooting/payments.md)
- [Payment Gateway Reference](../guides/payment-gateway-setup.md)
