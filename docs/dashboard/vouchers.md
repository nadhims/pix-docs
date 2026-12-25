---
sidebar_position: 8
title: Vouchers
description: Session tickets, staff passes and promo codes, one code or a batch of up to 1000, the online shop link and how customers redeem codes at the booth.
tags: [dashboard, vouchers, promotions]
---

# Vouchers

A voucher is a code a customer types into the voucher box on the booth's Payment screen. It is either a session someone already paid for, or a free staff session. Make them one at a time for a partner or an influencer, or in a batch of up to 1000 for a corporate order or a flyer campaign. Discounts are not vouchers: they are promos, made in [Marketing Studio > Promo](./marketing-studio.md#promo).

## The Vouchers Page

**+ Create** opens a menu with **One code** and **A batch of codes**. **Share links** copies the links to your online shop, your template shop and the page where guests find their photos. The tabs, each with its count:

| Tab | What it holds |
|---|---|
| **All** | Every code: tickets, staff passes and promo codes |
| **Made by you** | Session tickets you made |
| **Sold online** | Codes guests bought in your online shop, your template shop or Frame Lab |
| **Staff passes** | Free codes for your team. They are not a sale |
| **From promos** | Codes that belong to a promo. This tab shows when you have some. **Open promo** takes you to the promo |
| **Batches** | Codes made together, with **View** for the codes |

![+ Create menu on Vouchers: One code, A batch of codes](/img/docs/vouchers-create-menu.webp)

A code is **Active** (it works now), **Off** (switched off), **Used** (no uses left) or **Expired** (past its end date). Promo codes can also be **Paused** or **Ended**.

## Make One Code {#creating-a-single-voucher}

1. Click **+ Create**, then **One code**.
2. Fill in the form.
3. Click **Create code**.

![New code window with Code, What is it? (Session ticket or Staff pass), Price paid, Times it works, Works at and Works until](/img/docs/steps/dashboard-vouchers--vouchers-create-single.webp)

| Field | What it is |
|---|---|
| **Code** | What the customer types |
| **What is it?** | **Session ticket**: "Paid ahead, like for a client or a prize." **Staff pass**: "Free, for your team's test shots or a reshoot." |
| **Price paid** | Session tickets only, optional. Added to your sales when the code is used |
| **Times it works** | 1 means it works once |
| **Works at** | **All booths**, or one booth |
| **Works until** | Optional. The code stops working after this date, in your business's time zone |

## Make a Batch {#generating-a-batch}

1. Click **+ Create**, then **A batch of codes**.
2. Type a **Name** and **How many codes** you need (up to 1000), then fill in the same fields as for one code.
3. Click **Make codes**.

Each code is 6 letters and numbers, and no two are the same. Click a batch on the **Batches** tab to see its codes, how many were used and how many are left. **Export CSV** downloads them.

![Vouchers page, Batches tab](/img/docs/vouchers-batches.webp)

## Change a Code {#refill-and-delete}

Open the **...** menu at the end of its row:

| Action | What it does |
|---|---|
| **Turn off** or **Turn on** | Stops the code, or lets it work again |
| **Add uses** | More uses for the same code, and a new end date if you want. On an expired code it is called **Extend** |
| **Delete** | Removes the code. Photo sessions it was used on stay in Transactions |

## The Online Shop Link

Click **Share links**, then **Copy** next to **Online shop**. In your online shop, customers pick a package, pay, and get a code the booth accepts. Each booth also has its own link, with a QR to print, on the **Sell online** card of its [Payment](./booth-pricing.md) tab.

![The Share links menu right after copying the online shop link: the button reads Copied!](/img/docs/vouchers-online-shop-link.webp)

## How Customers Redeem {#how-guests-redeem}

On the booth's Payment screen the customer opens the voucher box and types the code on the on-screen keyboard. Codes are not case sensitive. The length tells the booth what it is looking at:

| Length | Comes from |
|---|---|
| 6 characters | A voucher or batch code made on this page |
| 7 characters | The online shop (Pixture Photobooth 1.1.101 or newer) |
| 8 characters | A group session code from a Multi-Booth cashier |

A code bought online or from a Multi-Booth cashier carries its package inside the code, so the booth accepts it even when the venue's internet is down. The redemption is reported once the booth reconnects.

## Tracking

Every redemption appears in [Transactions](./transactions.md) with the voucher code, and the **Vouchers** card on the [Dashboard](./dashboard-home.md) counts redemptions for the selected period. **Marketing Studio > Performance** counts **Tickets used** and **Staff passes used**.

:::tip A voucher is the cheapest test session
Before a launch, make a **Staff pass** with one redemption and run the whole flow at the booth. You see the Payment screen, the print and the sharing page exactly as a customer would.
:::

## Related

- [Booth Prices and Payment](./booth-pricing.md)
- [Sell Sessions Online](../tutorials/sell-sessions-online.md)
- [Payment screen on the booth](../desktop-app/session-flow/payment.md)
