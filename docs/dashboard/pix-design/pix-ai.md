---
sidebar_position: 8
title: Pix AI (Beta)
description: Let customers turn a photo into an AI portrait in a look you chose, on the booth or from the share page, paid with credits shared by all your booths.
tags: [dashboard, pix-design, pix-ai, beta]
---

# Pix AI (Beta)

**Pix AI** turns a customer's photo into a portrait in a chosen look: a film still, a painted portrait, an anime frame. You pick the looks (presets) your booths offer, and the customer picks one. It is available to beta accounts. Once Pix AI is on for your account, a **Pix AI (Beta)** card appears in the Pix Design hub, a **Pix AI credits** card on the Computers page, and a credits line in the account menu.

Customers meet Pix AI on the share page. When you sell AI portraits on a booth, the customer's share page carries a banner to an AI portrait shop. The customer picks one photo and one look, pays through your payment gateway, and receives the portrait as a download, or as a print collected at the booth with a pickup code. See [Sell AI portraits](../../tutorials/sell-ai-portraits.md). A booth-side AI screen right after capture is still being rolled out; when it reaches your booths, customers will be able to pick a look at the booth as well.

Each generated image costs 1 credit.

## The Pix AI Page

![Pix AI page before any preset is saved: No presets yet with Browse catalogue, and the Test a preset panel with Generate and the credits row](/img/docs/pix-design-ai.webp)

Open **Pix Design > Pix AI**. The page has four parts.

### Saved presets

Your shelf: the looks you have picked from the Pixture catalogue, shown as image tiles with the preset name and the number of booths using it. The dashed **+ Add preset** tile opens the catalogue. Hover a tile to remove it from the shelf.

Each tile has a booth picker. Tick the booths that should offer the look; a look reaches customers only on the booths ticked here.

### Browse AI presets

1. Click **Browse catalogue** (or the **+ Add preset** tile). The Browse AI presets window opens.

   ![Browse AI presets modal with tick marks on presets and Add](/img/docs/pix-design-ai-browse-modal.webp)

2. Search or scroll the catalogue. Presets already on your shelf are marked.
3. Tick the looks you want.
4. Click **Add**.

Pixture authors and adds presets over time, so check back for new looks.

### Test a preset

Try a look before customers do:

1. Pick a preset on the shelf.
2. Click **Add photo** and choose one of your own, or click **Use the sample photo**.
3. Click **Generate**. The coin pill next to it reads **1**: a test costs one credit, like a real generation. Adding a photo never generates by itself.

![Pix AI page with the Test a preset panel: Add photo, Use the sample photo, Pick a preset and Generate with the 1-credit pill](/img/docs/steps/dashboard-pix-design-pix-ai--pix-design-ai.webp)

The result appears in the frame after a short wait, usually under a minute, so you can compare looks on the same face.

### Output shape

**Output shape** sets the shape of the generated images for your account.

### Recent generations

The latest images generated for your account, from the share page and your tests, with the preset used. Useful for checking what customers are getting.

## Credits

Credits are shared by every booth in your account. Open **Computers > Pix AI credits** (the **Manage credits** button on the credits card) to see and buy them.

![Pix AI credits page with Credits left, Buy more, cost per image, How you pay and credit packs](/img/docs/licenses-ai-credits.webp)

- **Credits left** and **Buy more**.
- **Cost per image**: 1 credit.
- **How you pay**: pay as you go with credit packs, or a monthly plan. **Switch to monthly**, **Manage plan** and **Renew** live here.
- **Credit packs** of 100, 400 and 1000 credits, priced in rupiah or dollars depending on where you are; the page shows the current prices.

The account menu (your avatar at the top right) shows how many credits are left and a **Top up credits** shortcut, so you notice a low balance without opening Computers.

:::caution
Generations need credits in the balance. Top up before an event rather than during it.
:::

## Selling AI Portraits on the Share Page

The booth's [Pricing](../booth-pricing.md) tab has a card, **AI portrait on the share page**, for beta accounts:

1. Turn on **Sell AI portraits on the share page** and set the **Price per portrait**.
2. Optionally turn on **Offer a print at this booth** and set the **Digital + print price**. The customer gets a 7-character pickup code and types it into the voucher box on the booth's Payment screen; the booth prints the portrait and returns to Start. Keep payment on at that booth so the voucher box is there, and run Pixture Photobooth 1.1.110 or newer.
3. Click **Save**.

![Booth Pricing tab, full page, ending with the AI portrait on the share page card and its switches](/img/docs/steps/dashboard-pix-design-pix-ai--booth-pricing-full.webp)

The booth also needs at least one preset ticked for it on the Pix AI page and an active payment gateway that covers the booth's currency. Sales show on the Transactions page as "AI portrait" or "AI portrait + print". The step-by-step version is in [Sell AI portraits](../../tutorials/sell-ai-portraits.md).

## Related

- [Sell AI portraits](../../tutorials/sell-ai-portraits.md)
- [Microsite (Share Page)](./microsite.md)
- [Computers and Pairing](../device-management.md)
- [Booth Pricing](../booth-pricing.md)
