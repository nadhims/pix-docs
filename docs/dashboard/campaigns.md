---
sidebar_position: 10
title: Campaigns
description: Put an offer, extra frame templates, a design and popups on your booths for set dates. A campaign starts and ends by itself, and each booth gets back what it had.
tags: [dashboard, marketing, campaigns, promo, pix-pro]
---

# Campaigns

A **campaign** puts an offer, extra frame templates, a UI Project and popups on your booths for the dates you choose, then takes them off again. Use one of them or all of them: 10% off for Valentine's Day, Christmas frames until New Year, or Pay 1 get 1 on quiet mornings.

Open **Marketing Studio > Campaigns**. For a discount and nothing else, a [Promo](./marketing-studio.md#promo) is enough.

![Marketing Studio Campaigns with the New campaign button, the reminders and the list of campaigns](/img/docs/campaigns-list.webp)

:::info Pix Pro only
Campaigns run on Pix Pro booths, never on event booths. If a booth's Pix Pro lapses, the campaign leaves that booth until the booth is on Pix Pro again.
:::

## The Campaigns List

Filter by status, or search by name. Click a campaign's name to open it.

| Status | What it means |
|---|---|
| **Draft** | Saved, but nothing changes on the booths yet |
| **Scheduled** | Starts by itself on its start date |
| **Active** | On the booths now |
| **Paused** | Off the booths until you resume it |
| **Completed** | It has ended, and the booths are back to what they had |

Above the list, Pixture points out things worth a look:

- **Seasonal frame templates still on a booth** a week after the occasion. **Remove** takes them off.
- **An ended campaign that is still on a booth.** **Remove** takes it off.
- **Quiet weekday hours** at your booths. **Create campaign** starts one for those hours.

Click **X** to hide a reminder for 30 days.

## Start a Campaign

Click **New campaign** and choose what to start from:

| Start from | Good for |
|---|---|
| **Deal** | Pay 1 get 1, a percentage off or a special price |
| **Occasion** | Christmas, Lunar New Year, Ramadan, Valentine's Day and more. It fills in the name and dates |
| **Off-peak hours** | Filling the quiet hours of the week |
| **A/B test** | Trying two offers, each on its own booths |
| **Custom campaign** | Setting everything yourself |

Enter a **Campaign name** and dates, then click **Continue** and fill in the form. The **Summary** on the right shows what will happen, also at the end.

![New campaign form for Valentine's Day with 10% off, two frame templates and the Summary](/img/docs/campaigns-form.webp)

- **Start campaign** puts it on the booths right away.
- **Schedule campaign** shows instead when the start is later.
- **Save as draft** keeps it for later. Nothing changes on the booths.

## What a Campaign Can Change

| Part | What it does |
|---|---|
| **Offer** | **Pay 1 get 1**, **Percentage off**, **Fixed amount off** or **Special price**, or **No offer**. It applies by itself (**Automatic**) or with a **Promo code**. Pay 1 get 1 is always automatic. **Limits** caps the uses per day and in total |
| **Frame templates** | Extra frame templates from Pix Design, shown before or after the booth's own |
| **UI Project** | A design from Pix Design for the booth's screens |
| **Start screen popup** | A poster over the booth's start screen. See [below](#a-poster-on-the-start-screen) |
| **Lead capture** | The booth asks for a phone number, an email or both. With Pay 1 get 1 it asks before it gives the free photo session. With any other offer, or none, it asks on the Sharing screen, and guests can skip it. The contacts appear on the [Audience](./audience.md) tab |
| **Share page popup** | A picture on the share page, with a link if you want, shown when customers open their photos |

:::info Lead capture needs a restart of the booth app
With Pay 1 get 1, booths start asking after the booth app is closed and opened again, and stop asking the same way after the campaign.
:::

A fixed amount off and a special price need booths that use the same currency. A UI Project in Simple mode can't be used in a campaign, and a booth that shows a Simple screen gets no extra frame templates.

### A Poster on the Start Screen

Turn on **Start screen popup** and add a JPG or PNG. The small preview shows how it sits on the booth.

![The Start screen popup in the campaign form, with a poster, its shape, size, when it shows and how it closes](/img/docs/campaigns-start-screen-popup.webp)

| Setting | Choices |
|---|---|
| **Shape** | Portrait 4:5, Square 1:1 or Landscape 16:9 |
| **Size on screen** | Small, Medium, Large or Full screen |
| **Shows** | When the start screen opens, after 30 seconds with no one at the booth, or every 2 minutes |
| **Closes** | When a guest taps it, after 10 seconds, or when the session starts |

:::info Needs booth app 1.2.86 or later
The Start screen popup, and Lead capture on the Sharing screen, need version 1.2.86 of the booth app. The form names the booths that are too old. [Software Updates](../desktop-app/software-updates.md) shows how to update them.
:::

## Dates and Hours

- Each booth follows **its own time zone**. The campaign starts and ends within a few minutes of the times you set.
- Tick **No end date** to run it until you end it yourself.
- With an offer, set **Runs on** to **Weekly schedule** to choose the days and one time range per day. Frame templates, the UI Project and the popup stay on the whole time.
- **All booths** includes booths you add later. An A/B test keeps the booths it started with.

## What Happens at the End

The box in the summary says it for your campaign. In general:

- The offer is off.
- The frame templates the campaign added are removed. The ones the booth already had stay.
- The Start screen popup stops showing.
- The UI Project, the Share page popup and Lead capture go back to what the booth had before.
- Anything you changed by hand during the campaign stays, with two exceptions: a new link alone doesn't keep the campaign's popup, and one of the campaign's frame templates that you assigned yourself is removed too.

## Pause, Edit, End or Run Again

![A scheduled campaign with its offer, frame templates, what happens at the end and the buttons](/img/docs/campaigns-page.webp)

| Button | What it does |
|---|---|
| **Pause** | Takes the campaign off the booths. **Resume** puts it back |
| **Edit** | Changes a draft, scheduled or paused campaign. Pause an active one first, then click **Save and resume** in the form |
| **End now** | Ends it for good |
| **Duplicate** | Makes a draft copy. Click **Edit** on it, set new dates and start it. Promo codes are not copied |
| **Delete** | Removes a draft or a completed campaign |

On the **Promo** tab, the offer of a campaign says **Part of a campaign**. Change it in the campaign. More promo codes are added on the Promo tab.

## Seasonal Frames Only During the Campaign

A booth without frame templates of its own shows **all** the frame templates in your account, the seasonal ones too. To show a Christmas frame only during its campaign:

1. Open **Booths**, pick the booth and open its **Templates** tab.
2. Click **Manage Templates** and choose the booth's everyday frame templates. Leave the Christmas one out.
3. Start the campaign. If it already runs, click **Pause** first and **Resume** after.

In **Pix Design > Templates** you can also set an **Occasion** on a frame template, so Pixture reminds you when it is still on a booth after the season.

## Two Campaigns on One Booth

Both run, and customers see the frame templates of both. If both set the UI Project or the same popup, the one that went on the booth last wins. When it ends, the other one's is back if that campaign still runs.

A photo session gets one discount, the best one. Pay 1 get 1 comes on top.

## Good to Know

- **Results:** click a campaign's name to see if it made money. See [Campaign Results and Performance](./campaign-results.md).
- **Brands:** let a brand ask for a campaign on your booths. See [Brand Requests](./brand-requests.md).
- **Phone apps:** make campaigns on the website. The phone apps can't make this kind of campaign yet.
- **Team:** a team member who only has some booths can run campaigns on those booths only.

## Related

- [Collect Consent Photos and Run a Campaign](../tutorials/marketing-studio.md#step-5-roll-an-offer-out-with-a-campaign)
- [Run a Promo](../tutorials/run-a-promo.md)
- [Marketing Studio](./marketing-studio.md)
- [Assigning Templates](./pix-design/assigning-templates.md)
