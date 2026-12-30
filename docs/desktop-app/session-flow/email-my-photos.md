---
sidebar_position: 9
title: Email My Photos
description: Let guests email their photos to themselves from the booth. Which plans and booth versions have it, how a guest uses the Email button, what the email looks like, the newsletter tick box, the daily limit and what to check when the Email button is missing.
tags: [desktop-app, photo-session, sharing, email, pix-pro]
---

# Email My Photos

Guests can send their photos to their own inbox before they leave the booth. An **Email** button sits next to **Scan QR** on the Sharing screen. It needs no setup.

## What You Need

- **Pix Pro.** An Event Pass counts as Pix Pro. Starter booths do not show the button.
- **Booth app 1.2.31 or newer**, on a computer. The phone app does not have it.
- **Scan QR turned on.** The Email button only shows when Scan QR does.

It turns on by itself for Pix Pro booths on 1.2.31. Each business can send up to 500 emails a day.

## Where the Button Shows

- The Sharing screen, when the page uses the **Share buttons** row.
- The Event share screen.
- The video done screen.

An older Sharing design that only has a **QR Code** block, with no Share buttons row, does not show the button. Open **Pix Design**, go to the Sharing page and switch to the **Share buttons** block. See [UI Editor](../../dashboard/pix-design/ui-editor.md).

## How a Guest Uses It

1. After the session, the guest taps **Email**.
2. They type their address on the booth keyboard and tap **Send**.
3. The booth shows "Sent to a•••@gmail.com". From booth 1.2.51, a send that Pixture refuses (a daily or per-session limit) shows "We couldn't send that email. Try again or scan the QR." instead.

A guest can email up to 3 different addresses per session, for example themselves and a friend.

## What the Email Looks Like

- It comes from "*your business name* (via Pixture)", with the subject "Your photos from *your business name*".
- It shows your logo and a **See my photos** button. The button opens the same page as the QR code.
- It tells the guest the date their photos stay available, which is 60 days after the session.
- It is in the language the guest used on the booth, in any of the [15 languages](../../tutorials/country-currency-language.md#step-3-pick-the-booth-language) (app 1.2.93 or newer). Older versions send it in English or Bahasa Indonesia.

## No Internet at the Booth

The booth keeps the request and sends it when it is back online. See [Offline Mode](../offline-mode.md).

## The Newsletter Tick Box

Under the email field is a box, "Send me news and offers from Pixture". It belongs to Pixture's own newsletter list, not yours. You cannot see or export it, and you cannot turn the box off.

The box starts ticked, except in the EU, the EEA (Iceland, Liechtenstein, Norway), the UK and Switzerland, where it starts unticked. Every Pixture email has an unsubscribe link.

## The Email Button Is Missing

Check these in order:

1. The booth is on **Pix Pro** or an active Event Pass, not Starter.
2. The booth app is **1.2.31 or newer**. See [Software Updates](../software-updates.md).
3. It is the computer app, not the phone app.
4. **Scan QR** is turned on.
5. The Sharing page has a **Share buttons** row, not only a QR Code block.
6. You just updated or changed the plan. Give the booth a few minutes: it learns the setting on its regular check-in with Pixture.

## Related

- [Sharing](./sharing.md)
- [Upload and Sharing Problems](../../troubleshooting/uploads-and-sharing.md)
- [Pix Pro on the Booth](../licence-on-the-booth.md)
