---
sidebar_position: 67
title: Set Your Country, Currency and Language
description: Set the time zone and currency your account reports in, give a booth in another country its own currency and clock, and choose the language of your dashboard and the pixture.io website (15 languages) and of the booth screens guests see (the same 15), or let guests choose their own language on the booth.
tags: [tutorials, settings, currency, timezone, language]
---

# Set Your Country, Currency and Language

In this tutorial you will set your account's time zone and default currency, pick the language guests see on your booths, switch your own dashboard to one of 15 languages, and give one booth its own currency and time zone. Pixture has no single "country" setting: these four settings are what make the account fit your country. Allow about 5 minutes.

## When to Use It

- **Right after you sign up.** Pixture fills in a time zone and a currency for you. Check both before you set any price: prices are typed in the currency, and reports count days in the time zone.
- **Guests from many countries.** At a mall, hotel or wedding with visitors from abroad, let guests pick their own language on the start screen.
- **A booth in another country.** Your account is in Indonesia (IDR) and you put a self-service booth in a Kuala Lumpur mall. Give that booth MYR and the Malaysian time zone; the rest stay in IDR.
- **An Indonesian crew or guests.** Set the booth language to Bahasa Indonesia so the booth speaks Indonesian to your guests, and let each team member pick their own dashboard language.

Do not change the default currency to "convert" your prices: Pixture never converts amounts. To move a whole business to another currency, plan to retype your prices (see the caution in Step 2).

## Before You Start

- Any plan: these settings work on Pix Starter and Pix Pro.
- To save the account settings, your role needs **Manage settings** (owners and admins have it). For a booth's currency and time zone, **Manage booths**. Anyone can change their own dashboard language.
- To charge in another currency, a payment gateway that can charge it. Midtrans and DOKU charge IDR only; Stripe charges most currencies. See [Create a Payment Gateway](./create-a-payment-gateway.md).

## Step 1: Check the time zone

1. In the dashboard, click **Settings** in the sidebar.
2. Click **Preferences**. The **Localization** card holds every setting in this tutorial.
3. Under **Timezone**, pick your zone, for example **Asia/Jakarta**.
4. Click **Save**. The page says "Timezone updated successfully."

![Settings > Preferences with Settings, Preferences, the Timezone list and its Save marked](/img/docs/steps/tutorials-country-currency-language--timezone.webp)

All dashboard dates show in this time zone, and the Day, Week and Month on your reports start and end by its clock. Booths get it at their next sync and show times in it.

## Step 2: Set the default currency

1. Under **Default currency**, pick the currency by its code, such as **IDR · Indonesian Rupiah** or **USD · US Dollar**.
2. Click **Save**. If you are changing an existing currency, read the popup ("Prices are never converted automatically.") and click **OK** to go on.

![Default currency with the currency list and Save marked](/img/docs/steps/tutorials-country-currency-language--currency.webp)

Every booth uses this currency unless it has its own (Step 5).

:::caution Prices keep their numbers
Switching currency never converts anything. A price of 35,000 in IDR becomes 35,000 in USD. Right after a switch, open **Products** and retype each booth's prices, packages and voucher amounts. Past sessions keep the currency they were earned in and stay visible under it.
:::

Pixture refuses the switch when it would break something, and says why: your payment gateway cannot charge the new currency, or you have a running or upcoming event that charges money ("Finish or edit your events before changing the currency."), or a booth runs an app too old for the new currency.

## Step 3: Pick the booth language

1. Under **Booth language**, pick one of the 15 languages. They are the same ones as for the dashboard (see Step 4).
2. Click **Save**. The page says "Booth language updated. Kiosks pick it up on their next sync."

![Booth language with its list and Save marked](/img/docs/steps/tutorials-country-currency-language--booth-language.webp)

One setting covers every booth on the account. It changes the words the booth app writes for you, from the start screen to payment, photos and sharing, and your staff's screens on the booth. Arabic reads from right to left. Text you typed yourself in Pix Design (buttons, titles, your own consent text) stays exactly as you wrote it, so write it in the language you want guests to read.

A running booth changes by itself within about 5 minutes, while it is on the start screen. This needs Pixture Photobooth 1.2.89 or newer on the booth's computer. Older versions only know English and Bahasa Indonesia.

The emails with guests' photos come in the language the guest used on the booth. This needs Pixture Photobooth 1.2.93 or newer. Older versions send them in Bahasa Indonesia or English.

### Let guests choose their language {#let-guests-choose}

1. Under **Booth language**, switch on **Let guests choose**. Every language is on.
2. Click a language to take it away. Your booth language always stays.
3. Click **Save**.

The start screen now has a language button. A guest taps it and picks a language for their own session. The next guest starts in your booth language again.

It is off until you switch it on. To change how the button looks, open the start screen in the [UI Editor](../dashboard/pix-design/ui-editor.md).

### One design in another language {#project-language}

A UI project can have its own language. Its guest screens then use that language, and your other designs keep the **Booth language**. Use it for a booth in a tourist area or an event with guests from another country.

- **New design:** in **Pix Design > UI Editor**, click **New Project** and pick the **Language**. It starts as your booth language.
- **A design you already have:** open it in the [UI Editor](../dashboard/pix-design/ui-editor.md), go to the **Start** page settings, pick the **Language** and click **Save**. **Same as account** follows the **Booth language** again.

Words you typed yourself never change. With **Let guests choose** on, a guest can still pick another language for their own session.

This needs Pixture Photobooth 1.2.90 or newer. Older versions show the design in your booth language.

### Staff screens in another language {#staff-language}

On the booth's computer, open the [operator menu](../desktop-app/admin-panel.md), then **Admin Panel > Language**, and pick a language. It changes the staff screens on that computer only. Guests keep the language of the design. **Same as your account** goes back to the **Booth language**.

This needs Pixture Photobooth 1.2.90 or newer, on a Mac or Windows computer.

## Step 4: Pick your dashboard language

1. Under **Language**, pick your language. The page reloads in that language.

The same switch is in the account menu: click your initials at the top right, then **Language**. The choice is yours only and is saved to your account, so it follows you to another computer.

The choices are English, Bahasa Indonesia, Bahasa Melayu, Spanish, Portuguese (Brazil), French, German, Italian, Russian, Simplified Chinese, Japanese, Korean, Thai, Hindi and Arabic. In Arabic the whole dashboard reads from right to left.

:::info What stays in English
Feature names such as Pix AI and Pix Design, role names such as Owner and Admin, and a few error messages are in English in every language. Profit and Loss PDFs and statement emails come in English or Bahasa Indonesia. Names you typed yourself never change.
:::

### The website in the same 15 languages {#website-languages}

The website [pixture.io](https://pixture.io) opens in the language of your browser. To change it, click the globe at the top of the page. The homepage, Pricing, Download, sign-up and sign-in pages come in the same 15 languages as the dashboard.

The blog, the Terms and the Privacy page are in English or Bahasa Indonesia. The guest screens on a booth follow the design's own language or the **Booth language**, see Step 3.

## Step 5: Give one booth its own currency and time zone

1. Click **Booths** in the sidebar, open the booth and open its **Settings** tab. Currency and time zone are in the **Booth** section.
2. Under **Currency**, pick the booth's currency instead of **Same as organization**. Existing prices are not converted.
3. Under **Time zone**, pick the booth's zone instead of **Same as organization**.
4. Click **Save changes** in the bar at the bottom of the page.

![Booth section of the booth Settings tab with Currency and Time zone](/img/docs/steps/tutorials-country-currency-language--booth-currency.webp)

Now open **Products**, edit the booth and set its prices in the new currency. Until you do, the booth shows "This booth is in" the currency "but has no" price in it yet, and sessions run free.

The booth's time zone runs its own clock for promo schedules and the queue line. To undo, choose **Same as organization** and save.

## Check It Worked

- **Settings > Preferences** shows your time zone, currency and booth language after a reload.
- The Dashboard's dates and today's numbers match your local day.
- After the booth's next sync, run a test session: the booth's own words appear in the booth language.
- A booth with its own currency shows prices in that currency on **Products**, and its sessions appear under that currency in reports.

## Tips

- **Several currencies, no mixing.** Once your booths trade in more than one currency, a **Showing** row of currency buttons appears at the top of the Dashboard, Transactions, Vouchers and Finance. Each currency has its own figures; nothing is added together or converted.
- **Event prices are in the account currency.** A booth on a running or upcoming event cannot switch to another currency until that event is over.
- **The dashboard labels move with the language.** In Bahasa Indonesia, **Settings** reads "Pengaturan", **Transactions** "Transaksi" and **Finance** "Keuangan". These docs use the English names.
- **Booth language is account-wide.** If guests at one booth need another language, [give its design its own language](#project-language) or switch on **Let guests choose**.

## Troubleshooting

| Problem | Why | Fix |
|---|---|---|
| Today's sessions show under yesterday | The time zone is wrong | Set the right **Timezone** in **Settings > Preferences** (Step 1) |
| After a currency switch, a Rp 35.000 price reads $35,000 | Amounts are never converted | Retype each booth's prices on **Products** |
| "Finish or edit your events before changing the currency." | An event that charges money is running or coming up | Wait until it ends, or edit its payment settings, then switch |
| "Your active payment gateway (...) charges ... only." or "Stripe can't charge ..." | Your gateway cannot take that currency | Pick another currency, or give the booths a gateway that charges it |
| A booth refuses its own currency and names an event | That booth is on a running or upcoming event, whose prices are in the account currency | Switch after the event |
| "This booth is in ... but has no ... price yet" | The booth changed currency and has no price in it | Set the booth's prices on **Products** |
| The booth still shows English prompts | The booth has not synced since you saved | Wait for its next sync, or restart the Pixture Photobooth app |
| The dashboard changed language | You picked another language on the website, and the choice is shared | Pick your language again in the account menu |
| No **Save** buttons on Preferences | Your role has no **Manage settings** | Ask the owner |

## Related

- [Settings](../dashboard/settings.md)
- [Create a Payment Gateway](./create-a-payment-gateway.md)
- [Add Your Team and Set Roles](./team-and-roles.md)
- [Read Your Dashboard](./read-your-dashboard.md)
