---
sidebar_position: 7
title: Microsite (Share Page)
description: Brand the page customers open from the QR code on the Sharing screen, where they download their photos, GIF and live photo.
tags: [dashboard, pix-design, microsite, sharing]
---

# Microsite (Share Page)

Every photo session gets its own page on pixture.io. The customer scans the QR code on the Sharing screen, the page opens on their phone, and there they find the finished composite, the single photos, the animated GIF and the live photo (and, for a Decor session with a note template, the customer's **Note**), each with a download button and a **Download All** that counts every file, under your organization's logo. The **Microsite** page in Pix Design is where you brand that page. By the end of this page you will have the share page in your colours and saved to your booths.

![Microsite page with the Page, Header, Buttons, Paid files, Promo banner and Menu links tabs, the colour, font and background settings, and the customer's page as the live preview](/img/docs/microsite-editor.webp)

## What Customers See {#what-guests-see}

The link looks like `pixture.io/s/…` and is unique per session. It shows:

- The composite (the print layout with the customer's photos), the single photos, the GIF and the live photo, as far as the booth's [Photos & sharing settings](../booth-management.md#settings) allow. A Decor session with a note template adds a **Note** button for the customer's note, and **Download All** includes it.
- Your logo from **Pix Design > Brand** (see [Brand](./brand.md)), and the header, colours, buttons and links you set here.
- **AR Print**, when the session has a live photo: the customer points their phone at the printed strip and the live photo plays on the print. They can record a clip and share it. See [AR Print](../../tutorials/share-page.md#ar-print).
- A small lock on every file you [sell](../products.md#digital-files). Files without a price are free.
- The promo popup, if you turned it on.
- On beta accounts with an AI portrait price set, a banner that leads to the AI portrait shop. See [Pix AI (Beta)](./pix-ai.md).

If the booth loses its connection mid-session, the QR code still shows and the booth tells the customer their photos will appear at the link once the booth reconnects. The page fills in as the uploads land. See [Public links](../../reference/public-links.md) for the full list of customer-facing links.

## Designing the Page

Open **Pix Design > Microsite**. The settings are grouped in six sections. The preview beside them is the customer's real page, with the newest photos from the booth you are editing, or a sample couple when it has none yet. It changes as you edit.

| Section | What it controls |
|---|---|
| **Page** | The page's background and text colours, with a **Background image** to replace the flat colour, and **Show first**: which file the page opens on (**Live Photo** by default, **Prints**, **GIF** or **Singles**). A session without that file opens on **Prints**; a video session always opens on its video. **AR Print** has a **Show the button** switch for the AR Print button (on by default) |
| **Header** | The banner at the top of the page, with an optional link |
| **Buttons** | The look of the download buttons customers tap |
| **Paid files** | The colours of the lock and the payment sheet. See [Paid files](#paid-files) |
| **Promo banner** | An image popup shown when the page opens, with an optional link |
| **Menu links** | Links behind the page's menu, for example Instagram or a booking form. If you have published a [Website](./website.md), the menu starts with **Website** and your logo links to it |

Below the sections sit the **font picker**, **Custom font (optional)** for a brand typeface, and the **Background image** upload.

1. Set the **Page** colours first, then the **Header**. Watch the preview after each change.
2. Give the **Buttons** a colour that stands out from the background; this is what customers tap most.
3. Add the **Menu links** every customer should have.
4. Turn on the **Promo banner** if you have an offer to push. Customers read it once, on a phone, so keep the image simple.
5. Click **Save changes**.

![Microsite page with the Page, Header, Buttons, Paid files, Promo banner and Menu links tabs, the phone preview and Save changes](/img/docs/steps/microsite-editor-steps.webp)

### Paid files

When a booth sells [digital files](../products.md#digital-files), the **Paid files** tab sets how the lock and the payment sheet look, and the preview opens the sheet.

![The Paid files tab: Background and Text of the payment sheet, Circle and Icon of the lock, and the sheet in the preview](/img/docs/microsite-paid-files.webp)

- **Payment sheet**: its **Background** and **Text**. The Pay button follows your **Buttons** colours.
- **Lock**: the **Circle** and the **Icon**.
- Leave **Auto** ticked and the colour follows the rest of your page.

**Prices** opens the Products page, where you set what each file costs.

### Save to booths

The share page design is held per booth. **Save to booths** opens a booth picker. Choose the booths and confirm.

When some booths don't have the design yet, a line above the preview names them, for example "Not on Demo Booth, Pix Astoria". Customers there see the plain Pixture page. **Add it** copies the saved design to those booths, with its promo banner and menu links.

A venue with its own branding can have its own share page while the rest of your booths keep another design.

### Show promo popup again

In the preview, tap × to dismiss the promo popup the way a customer would. **Show promo popup again** brings it back in the preview so you can check it after a change.

## Pix Starter and Pix Pro

The Microsite works on Pix Starter: design it and save it to your booth. On a Pix Starter computer the shared files carry the Pixture watermark; Pix Pro removes it. See [Pix Design Overview](./overview.md).

The **Powered by Pixture** footer at the bottom of the page stays on unless your account has Pix Pro Yearly and you switch it off. See [Pixture Footer](./brand.md#pixture-footer).

:::info
Microsite visits are counted in **Marketing Studio > Performance**, and a campaign can show its own popup on the share page for its dates, then bring yours back. See [Campaigns](../campaigns.md).
:::

## Related

- [Sharing on the booth](../../desktop-app/session-flow/sharing.md)
- [Branding your booth](../../guides/branding-your-booth.md)
- [Marketing Studio](../marketing-studio.md)
- [Pix AI (Beta)](./pix-ai.md)
