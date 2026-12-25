---
sidebar_position: 8
title: Sharing
description: The last screen of a photo session, with the QR code to the share page, the print, the GIF and live photo, extra prints, the consent prompt and what each plan delivers.
tags: [desktop-app, photo-session, sharing, qr, print]
---

# Sharing

After the filter step the booth composes the final image, sends it to the printer, uploads the outputs and shows the Sharing screen. This page explains what the customer sees and gets, how extra prints and the consent prompt work, what the screen shows when the internet is down, how the watermark applies, and how the session ends.

## What the Customer Gets {#what-the-guest-gets}

- **A print.** The composite goes to the printer as soon as the screen opens. Copies follow **COPIES PER SESSION** in the booth's Printer Settings and the prints included in the package. If the printer fails after 3 attempts the customer sees "Print issue — photo saved. Staff: reprint from Admin Panel → Print History". See [Printer Setup](../printer-setup.md).
- **A QR code.** Scanning it opens the customer's own share page with everything the booth is set to make: the composite, the **singles**, the animated **GIF** and the **live photo** clip, plus the customer's **Note** after a Decor session with a note template. **Download All** saves every file, the note included. Which outputs are made is set under **Booths > booth > Settings > Photos & sharing**.
- **An email.** On Pix Pro the guest can tap **Email** next to **Scan QR** to send the photos to their inbox. See [Email My Photos](./email-my-photos.md).
- **Extra prints.** If **Extra prints** is on in the booth's prices on Products, a button lets the customer buy more copies on the spot, paid the same way as the session. When the booth also sells products on this screen, extra prints are inside **Add-ons** instead (1.2.83).
- **Add-ons.** When the booth sells [merchandise](../../dashboard/products.md#merchandise) on its Sharing screen, an **Add-ons** button lets the customer buy products such as keychains, pay, and get a pickup code to show your staff. Needs 1.2.82. From 1.2.83 the button is next to **Finish** and extra prints are the first item, all in one payment. Products bought [before the payment](../../dashboard/products.md#before-the-payment) show their pickup code here again (1.2.85).
- **Extra prints at an event.** On the event Share screen, once a guest has used the prints included by **Max prints per session**, the Print button says **More prints** (Indonesian "Cetak lagi") instead of "No prints left". It opens **Extra prints**: 1 to 8 copies, the total, then QR (payment gateway) or Card / Cash (a payment device on that computer), and the copies print. The event Gallery sells them too. The price is **Price per extra print** on the event page. See [Extra prints](../../dashboard/event-start-screen.md#extra-prints).

## What the Screen Shows

The preview block on Sharing can run a **Showcase loop** that cycles the composite, the GIF and the live photo. With the loop off the preview shows the composite, then the live photo once it is ready. The GIF preview plays the real GIF that is uploaded; GIF templates are not drawn on the booth, guests pick one on their photo page (below). Letterbox bands around a preview match the true edge colour of the design. The live photo is composed and encoded on the booth in a few seconds, so the tile fills in while the customer is still looking; if encoding fails the tile stops waiting instead of spinning.

## The Share Page

The QR leads to a branded page that you design under **Pix Design > Microsite**: colours, header, buttons, a promo banner and menu links. Customers download their files or share them on from there. When the booth or event has GIF templates, **Pick a frame** under the GIF lets the customer choose **Original** or a frame before they download; see [GIF templates on the photo page](../../dashboard/pix-design/filters-and-overlays.md#gif-templates-on-the-photo-page). The page goes live as soon as the booth has uploaded the session. On accounts with the AI portrait shop (available to beta accounts) the page also offers an AI portrait, with a pickup code the customer types into the booth for a print. When the booth sells [merchandise](../../dashboard/products.md#merchandise), the page also shows **Add-ons**. Files the booth [sells](../../dashboard/products.md#digital-files) have a small lock, and customers pay for them on the page.

## When the Internet Is Down

Uploads run in the background and retry on their own. The QR still shows, and if nothing has uploaded after 15 seconds the screen tells the customer "No connection — your photos will appear at this link once the booth reconnects." The link is valid straight away; the photos fill in once the queue drains. See [Offline Mode](../offline-mode.md).

## The Consent Prompt

With **Ask guests after each session** on in **Marketing Studio > Consent photos**, the Sharing screen asks the customer "May we feature your photos?" with **Yes, I agree** and **No thanks**. Only photos with a yes appear on the Consent photos tab; the customer gets their photos either way. The message and the picture are yours to change. See [Consent Photos](../../dashboard/consent-photos.md).

## Watermark

A computer on Pix Pro, an Event Pass or the free trial delivers clean prints and files. A computer on Pix Starter, or one whose Pix Pro has run out, delivers the same prints, photos, GIFs and videos with the Pixture watermark. An unpaired booth running "Try it without an account" prints but has no QR code and no upload. See [Pix Pro on the Booth](../licence-on-the-booth.md).

## Ending the Session

The customer taps **Done**, or the page timer set in the Sharing page settings runs out. Either way the booth returns to the Home screen and any upload still in progress carries on in the background.

## Design

The preview or showcase loop, the **QR Code** block, the print and extra prints buttons, the consent prompt and any text are arranged on the **Sharing** page of the UI Editor. Keep the QR large and near eye level; customers scan it from arm's length while holding their print.

## Related

- [Email My Photos](./email-my-photos.md)
- [Printer Setup](../printer-setup.md)
- [Offline Mode](../offline-mode.md)
- [Booth Prices and Payment](../../dashboard/booth-pricing.md)
- [UI Editor](../../dashboard/pix-design/ui-editor.md)
