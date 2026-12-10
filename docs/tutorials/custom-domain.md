---
sidebar_position: 8.5
title: Put Your Own Domain on Guest Links
description: Use your own address, such as photos.yourbrand.com, on your QR codes, Microsite and Website with the Custom domain add-on. What it costs, how to buy it, the one DNS record to add, and what to do when the check fails.
tags: [tutorials, custom domain, share page, microsite, website, pix-pro, dns]
---

# Put Your Own Domain on Guest Links

In this tutorial you will make your guest links start with your own address, such as **photos.yourbrand.com**, instead of pixture.io. You buy the **Custom domain** add-on, add one record at the company that manages your domain, and press **Check my domain**. Allow about 15 minutes, plus up to 30 minutes for the record to spread.

Only the address you pick changes. Your main site (yourbrand.com) and your email are not touched.

## When to Use It

- **An event business that sells a brand.** Guests see photos.yourbrand.com on the QR code and the photo page, not pixture.io.
- **A studio with its own website.** The link in your guests' phones matches the name on your sign.
- **A booth with a printed QR.** The QR code on new prints carries your address.

Not needed if you only want your logo and colours on the page: that is free. See [Set Up the Share Page](./share-page.md).

## Before You Start

- **Pix Pro.** Custom domain is an add-on to a Pix Pro account.
- **A domain you already own.** We do not sell domains. Buy one at GoDaddy, Namecheap, Cloudflare, Squarespace or any other company first.
- **Access to where the domain is managed** (its DNS settings), or someone who has it. The card can send them the steps.
- **The price:** $29.99 a month or $249.99 a year. In Rupiah: Rp 650.000 a month or Rp 5.400.000 a year. It goes on your Pix Pro bill.

## Prepare

- **Pick the address.** A word in front of your domain, such as photos, snap or booth. It must have a word in front: a bare yourbrand.com does not work.
- **Check the word is free.** If your domain already has a record with that word, pick another word or remove the old record.

## Step 1: Buy the add-on

1. Click **Settings** in the sidebar, then **Custom domain** (under **Advanced**).
2. Read the offer card. It shows the price and the button.
   - **Rupiah accounts (DOKU):** click **Use your domain**. A checkout opens for the rest of your current period, and from then on the add-on renews with your Pix Pro bill.
   - **Card accounts:** the button reads **Contact us**. Message us (Lucy). We send you a payment link and switch the add-on on after you pay.
   - **Accounts that pay by invoice** also see **Contact us**: our team adds it to your invoice.

![The Custom domain page with the offer card, the price and the Use your domain button](/img/docs/steps/tutorials-custom-domain--offer.webp)

You can stop the add-on any time with **Stop** on the **Computers** page. It keeps working until the end of what you paid.

## Step 2: Enter your address

1. Back on **Settings > Custom domain**, the card now reads **Choose your address**.
2. In the first box type the word in front. It is filled in with photos.
3. In the second box type your domain, for example yourbrand.com.
4. Check the line under the boxes (**Your guest links**), then click **Continue**.

![The address form with snap in the first box and a domain in the second](/img/docs/steps/tutorials-custom-domain--enter-address.webp)

## Step 3: Add one CNAME record

The card is now **Waiting for DNS**. It shows the record to add, with the tabs **GoDaddy**, **Namecheap**, **Cloudflare**, **Squarespace** and **Other**. The tab of the company we found for your domain is open.

1. Open the DNS settings where your domain is managed and add a new record.
2. Fill it in like the card says:
   - **Type:** CNAME
   - **Name:** the word you chose, for example photos
   - **Value:** the target on the card, which looks like a code followed by .domains.pixture.io. Every account has its own. Use the **Copy** button.
   - **TTL:** leave it as it is.
3. If your domain is on Cloudflare, set **Proxy status** to **DNS only** (the grey cloud), not Proxied.
4. Save the record. Do not change or delete any other record.

![The DNS steps with the Cloudflare tab open, the CNAME record and the Check my domain button](/img/docs/steps/tutorials-custom-domain--dns-steps.webp)

Two buttons help if someone else manages your domain:

- **Send these steps to someone** copies the record as a short message for your web person.
- **Copy for an AI assistant** copies a full request. Paste it into ChatGPT, Claude or Gemini and it walks you through your company's screens, one step at a time.

<!-- SHOT-NEEDED: dashboard: the Copy for an AI assistant button after clicking, showing "Copied. Paste it into ChatGPT, Claude or Gemini" -->

## Step 4: Check your domain

1. Click **Check my domain**.
2. If the record is found, Pixture issues the security certificate for your address. This can take a few minutes. If the card says "Almost there", wait a little and click **Check my domain** again.
3. When it works, the badge changes from **Waiting for DNS** to **Live**.

If you made a mistake, click **Change** on the card to pick another address.

## Check It Worked

- The card shows your address with the **Live** badge and a list: **QR codes on new prints**, **Your Microsite**, **Your Website**, and **Booths switch over the next time they restart**.
- Click the open icon on the card. Your address opens a guest page.
- Run a test session at a booth. The QR code and the page use your address.

![The Custom domain card with the Live badge and the renewal date](/img/docs/steps/tutorials-custom-domain--live.webp)

## Tips

- **Booths switch when they restart.** Close and reopen the Pixture Photobooth app on each booth to switch it at once. Old pixture.io links keep working.
- **Finish within 7 days.** An address that is not verified after 7 days is removed. Enter it again and carry on.
- **One account per address.** An address that another account has already verified cannot be used.
- **Changing domain:** click **Use another domain** on a Live card. The current domain is removed, so reprint any QR codes that carry it.
- **Renewals:** the card shows the renewal date, and **Manage in Billing** opens your bill.

## Troubleshooting

| Problem | Why | Fix |
|---|---|---|
| "We can't see the record yet." | The record has not spread yet, was saved at the wrong company, or the Name has a typo | Wait up to 30 minutes. Check the record is where your domain's name servers are, and that the Name is only the word in front |
| "The record points somewhere else." | The Value is not the target on the card | Copy the Value again with **Copy** |
| It never works on Cloudflare | The record is Proxied (orange cloud) | Set **Proxy status** to **DNS only** (grey cloud) |
| "Use a word in front of your domain" | You entered the bare domain, such as yourbrand.com | Put a word in the first box, such as photos |
| An old record for the same word exists | A conflicting record (an A record or another CNAME) | Delete or edit that one record for the same word so only the new CNAME is left |
| "Almost there: the security certificate is still being issued" | The certificate takes a few minutes | Wait, then click **Check my domain** again |
| "We couldn't issue the security certificate" | The certificate request failed | Click **Change**, remove the address and add it again |
| The button says **Contact us** | Card and invoice accounts cannot buy it online | Message us (Lucy). We send a payment link and switch it on |
| The card says **Paused** | The add-on ended or was not renewed | Click **Renew**. See below |

If the add-on ends, the card shows **Paused**. Links on your domain send guests to the same page on pixture.io, so QR codes already printed keep working. This lasts 60 days; after that the domain is removed and you add it again. Click **Renew** to switch it back on.

## Related

- [Set Up the Share Page](./share-page.md)
- [Publish Your Website](./publish-your-website.md)
- [Custom domain in Settings](../dashboard/settings.md#own-domain)
- [Plans and prices](../pricing/plans.md)
