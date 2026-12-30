---
sidebar_position: 13
title: Settings
description: Every section of Settings, from the organization name and languages to members and roles, payment gateways, billing, security, data tools and account deletion.
tags: [dashboard, settings, team, security]
---

# Settings

**Settings** is one page with a left-hand list of sections: General, Preferences, Members and Payment Gateway under General; Profile, Pixture billing and Security under Account; Data and Download App under Advanced; and Danger Zone, which only the owner sees.

![Settings > General: Organization name, logo, Organization ID, Connected AI apps](/img/docs/settings-general.webp)

## General

The **Organization** card: the name with **Save**, the logo (**Upload Logo** or **Remove Logo**; a square PNG, 200 x 200, up to 2 MB), your Organization ID with a copy button, and the creation date. **Connected AI apps** lists any AI assistant you have connected to your account, with when it last connected and **Disconnect**.

## Preferences

![Settings > Preferences: dashboard language, Booth language, Timezone, Default currency, Tour & Onboarding](/img/docs/settings-preferences.webp)

| Setting | What it does |
|---|---|
| **Language** | One of [15 languages](../tutorials/country-currency-language.md#step-4-pick-your-dashboard-language) for the dashboard, for you only, saved to your account |
| **Booth language** | The language guests and staff see on every booth, one of 15. One setting for the whole organization. A design can [have its own](../tutorials/country-currency-language.md#project-language) |
| **Let guests choose** | Puts a language button on the booths' start screen. Off until you switch it on. See [Let guests choose their language](../tutorials/country-currency-language.md#let-guests-choose) |
| **Timezone** | Any timezone. Reports, daily limits and event dates follow it |
| **Default currency** | Any currency. Booths inherit it unless they set their own |
| **Tour & Onboarding** | **Replay Tour** walks you through the dashboard again |

How to set language, timezone and currency, and give a booth its own currency: [Set Your Country, Currency and Language](../tutorials/country-currency-language.md).

### Phones and Tablets

Phones and tablets running Default Layout always use the **Light** look (bright studio paper, Outfit type, sharp corners on photos).

- **Portrait tablets** get their own dedicated layout tailored to portrait screens, alongside the phone and landscape tablet layouts.
- On phones and tablets (and Light events), guests confirm **"Keep this photo?"** before AI generation starts, so retaking a photo never uses an extra AI credit.

## Members

![Settings > Members: Active Members, Pending, Activity, Manage Roles, + Invite](/img/docs/settings-members.webp)

Three sub-tabs: **Active Members**, **Pending** invitations and **Activity**. The table shows Member, Role, Booth Access, Status and Last Active; a row's menu has **Change Role**, **Suspend**, **Reactivate** and **Remove**. Pending rows have **Resend** and **Revoke**.

To invite someone, click **+ Invite**, enter the **Email Address**, pick a **Role** and click **Send Invitation**. Step by step, with roles for some booths only: [Add Your Team and Set Roles](../tutorials/team-and-roles.md).

![Invite Team Member modal: Email Address, Role, Send Invitation](/img/docs/settings-invite-modal.webp)

**Activity** is a feed of what members changed across the dashboard: booths, templates, vouchers, pricing, events, roles, the payment gateway and organization settings, with who did it and when.

### Roles

**Manage Roles** opens the Roles page. **Create from Preset** starts from a ready-made role; **Create Role** starts blank with a **Role Name**, a **Description** and three tabs: **Permissions** (**No access**, **View** or **Manage** for each part of the dashboard), **Booths** (all, whole regions or single booths) and **Notifications**. **Permission Reference** lists every permission. A role decides which sidebar entries a member sees and what they may change.

On an account with events, the **View events** permission also decides whether a member gets the Pixture Event and Pixture Kiosk workspaces. Without it they see Pixture Kiosk money only. See [Pixture Event, Pixture Kiosk and Overview](./views.md).

![Roles page: Create from Preset, Create Role, Permission Reference](/img/docs/settings-roles.webp)

![Create Role: Role Name, Description and the Permissions, Booths and Notifications tabs](/img/docs/settings-create-role-modal.webp)

## Payment Gateway

Connect the gateway that takes QR payments at your booths. Click **Add Payment Gateway** and pick a provider: **Midtrans**, **Xendit** or **DOKU** for QRIS in Indonesia, **Razorpay** in India, **Kashier** in Egypt, **Stripe** everywhere else. The next step asks for that provider's keys (for DOKU: Secret Key, Brand ID, QRIS Client ID and a Merchant Private Key you can create with **Generate for me**), an optional webhook and the currency, with a **Sandbox Mode** switch for test credentials (not shown for Stripe). Click **Continue**, then **Connect Gateway**. A connected gateway shows **Edit**, a **Test** charge and its webhook URL. A booth or an event can pick a different gateway from the organization's. The step by step is in [Payment Gateway Setup](../guides/payment-gateway-setup.md).

![Add Payment Gateway modal, step 1 Choose your payment provider: Midtrans, Xendit, DOKU, Stripe, Razorpay (India), Kashier (Egypt), HitPay (Malaysia, Singapore)](/img/docs/settings-gateway-providers.webp)

## Profile

Your photo (**Upload Photo**, **Remove Photo**), **Display name** with **Save**, your email, and your role.

![Settings > Profile: photo, display name, email, role](/img/docs/settings-profile.webp)

## Pixture Billing

![Settings > Pixture billing: subscription state, payment method, invoice history](/img/docs/settings-pixture-billing.webp)

Titled **Billing & Payment**, in three blocks: the subscription state ("Subscription active", "Subscription ends", "Event Pass running" or "No subscription") with **Manage subscription** or **Add computers**; the payment method, **Update card** for card subscriptions or "Paid at checkout with QRIS, bank transfer or a card. Nothing is stored." for rupiah purchases; and **Invoice history** with **View** and **Download**. Cancelling a card subscription happens behind **Manage subscription**. See [Devices](./billing.md).

## Security

![Settings > Security: Change Password, Two-Factor Authentication, Menu Access PIN, Session](/img/docs/settings-security.webp)

| Section | What it does |
|---|---|
| **Change Password** | Current, new and confirm |
| **Two-Factor Authentication** | **Enable Two-Factor Authentication** shows a QR code and a manual entry key for your authenticator app; enter the 6-digit code and click **Verify & Enable**. Copy the recovery codes with **Copy Codes** and keep them somewhere safe before **Done** |
| **Menu Access PIN** | 4 to 8 digits that lock the operator menu on every booth: **Set PIN** or **Disable PIN**. A single booth can override it on its Settings tab |
| **Session** | **Sign Out** |

## Custom Domain {#own-domain}

**Settings > Custom domain** shows the **Pixture Address** your share links use. It is free on every plan.

To put your share links on your own domain, such as photos.yourbusiness.com, use the **Custom domain** add-on: $29.99 per month or $249.99 per year for the account (Rp 650.000 per month or Rp 5.400.000 per year), on your Pix Pro bill. You connect a domain you already own.

1. On the **Use your own domain** card, click **Use your domain** and pay on the Devices page.
2. Type the word in front (photos is filled in) and your domain in the two boxes, then click **Continue**.
3. Add the one DNS record the card shows where your domain is managed, then click **Check my domain**. New records can take up to 30 minutes to show.

If your account pays Pix Pro by card or by invoice, the card shows **Contact us** instead, and our team adds the add-on for you.

For the full walk-through, see [Put Your Own Domain on Guest Links](../tutorials/custom-domain.md).

To also hide the **Powered by Pixture** footer, see [Pixture Footer](./pix-design/brand.md#pixture-footer).

## Data

![Settings > Data: Import Templates, Reset Booth Data](/img/docs/settings-data.webp)

- **Import Templates.** Pick a **Template Size** (2x6, 3x6, 4x6, A2 to A5), drop a ZIP of up to 200 MB holding up to 50 PNGs, and click **Import Selected**. Each PNG becomes a template.
- **Reset Booth Data.** Per booth, **Reset Data** removes that booth's photo sessions (soft-deleted, gone for good after 30 days), daily statistics, activity logs and payment transactions. The booth's settings, templates and screen design stay. Type the booth name to confirm, then **Reset Booth Data**.

## Download App

Links to the Pixture Photobooth app installers. See [Install the Pixture Photobooth app](../getting-started/download-desktop-app.md).

## Danger Zone

![Settings > Danger Zone: Delete Account](/img/docs/settings-danger-zone.webp)

**Delete Account** removes the organization and everything in it. It takes two steps: enter the organization name and your password and click **Send verification code**, then enter the emailed code and click **Schedule Deletion**. Deletion runs **24 hours** later, and a countdown banner shows on every page with **Cancel Deletion** until then.

:::tip Two admins minimum
Add a second owner or admin so the business is not locked out if one phone or password is lost.
:::

## Related

- [Dashboard Overview](./overview.md)
- [Devices](./billing.md)
- [Payment Gateway Setup](../guides/payment-gateway-setup.md)
- [Admin Panel on the booth](../desktop-app/admin-panel.md)
