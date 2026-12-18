---
sidebar_position: 4
title: Public Links
description: Every public web address a customer, event guest or client can see from Pixture, what it shows, and where you turn each one on.
tags: [reference, links, share-page, album, online-shop]
---

# Public Links

Pixture puts a few pages on the open web for your customers, event guests and clients. This page lists each one, what it shows and where it is switched on. Pages you use yourself (the dashboard, the docs, the download page) are at the end.

## Website

**`handle.pixture.io`**, one per Pix Pro account. Your own page with your booths, a shop where customers buy a session, Frame Lab and **Get my photos**. Set up and publish it in **Pix Design > Website**. See [Website](../dashboard/pix-design/website.md).

## Share page

**`pixture.io/s/{code}`**, one per photo session.

What the customer sees: their photos, GIF and live photo from that session, with your branding from **Pix Design > Microsite**. On Pix Starter the photos carry the Pixture watermark.

Where it comes from: the QR code on the booth's **Sharing** screen, and the QR printed on the sheet if the template has a QR code slot. The page fills as the booth uploads; during a network drop the QR still shows and the photos appear at the link once the booth reconnects.

Photos stay available for **60 days** after the session, then they are deleted automatically. The page shows the customer the last day, so they can download in time. Deleting a photo in the dashboard's **Gallery** takes it off the page at once.

## AI portrait shop

**`pixture.io/s/{code}/ai`**, available to beta accounts.

What the customer sees: a shop on their share page where they buy an AI portrait made from their session photos, as a digital file or as a print picked up at the booth. A print purchase gives a 7-character pickup code that the customer types into the voucher box on the booth's Payment screen (Pixture Photobooth 1.1.110 or newer).

Where it is turned on: open the booth, go to the **Pricing** tab and, under **AI portrait on the share page**, switch on **Sell AI portraits on the share page** and set the price. **Offer a print at this booth** adds the print option.

## Event album

**`pixture.io/album/{slug}`**, one per event.

What the guest sees: every photo from the event, from all its booths, as a public album with a slideshow. It shows 48 files a page with **Previous** and **Next**. When the album holds more than one kind, a menu switches between **Prints** (the default), **Live photos**, **Decor** and **Singles**; **Newest first** or **Oldest first** sets the order, and a time menu narrows a long event to one hour.

Where it is turned on: open the event in **Events** and switch **Link Sharing** on. **Copy** gives you the link, **Slideshow** opens the full-screen view for a venue screen, and **Embed** gives code for the client's website. Switch Link Sharing off to take the album down.

Each photo leaves the album 60 days after it was taken, when its files are deleted.

## Online session shop

**`pixture.io/voucher/{slug}?booth=...`**, one per booth.

What the customer sees: the booth's packages (Single, Double, Group, additional sessions) at the prices from its Pricing tab, paid on their phone. They receive a 7-character code that the booth redeems even when it is offline.

Where it comes from: the **Sell online** button on any row of the **Booths** list (link and a QR PNG), the **Sell sessions online** card on the booth's **Pricing** tab, or **Online shop link** on the **Vouchers** page. Needs Pixture Photobooth 1.1.101 or newer on the booth.

## Frame Lab guest upload page

A page where customers design and pay for their own frame before their session, then use the code at the booth.

Address: `pixture.io/m/your-handle`, one link for the whole account; with more than one booth selling, the page asks which booth the customer is at.

Where it comes from: **Copy link** and **QR code** at the top of **Pix Design > Frame Lab**, and each booth's Frame Lab settings have **Share with your customers** with the link and **Download QR**. Frame Lab needs Pix Pro or an Event Pass on the booth computer.

## Pages for you

| Page | Address | What it is |
|---|---|---|
| Pixture dashboard | `pixture.io` | Sign in to set up booths, design, watch health and manage billing |
| Devices shortcut | `pixture.io/licenses` | Opens your Devices page. The booth shows it as a QR code under **Manage devices** when Pix Pro or an Event Pass ends on that computer |
| Documentation | `docs.pixture.io` | These pages |
| Download | The **Download** link on pixture.io | The Pixture Photobooth app for macOS and Windows |

## Related

- [Events](../dashboard/events.md)
- [Sell Sessions Online](../tutorials/sell-sessions-online.md)
- [Marketing Studio](../dashboard/marketing-studio.md)
- [Website](../dashboard/pix-design/website.md)
- [Microsite](../dashboard/pix-design/microsite.md)
