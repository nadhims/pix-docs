---
sidebar_position: 67
title: Get the Right Alerts on Your Phone
description: "Pixture Manager notifications: which alerts exist and who gets them, how the owner sets alerts and regions per role, each person's own switches, booths, Pause and test button, the buttons on an alert, the morning brief, summaries, tips and milestones, a live event on the lock screen, and what to do when alerts do not arrive."
tags: [tutorials, notifications, alerts, push, phone, iphone, android, roles, regions, summaries]
---

# Get the Right Alerts on Your Phone

In this tutorial you will decide which alerts each role on your team gets, set your own alerts on your phone, pick the booths you look after, and send yourself a test. At the end your operators hear about offline booths and paper, your finance person hears about money, and nobody gets alerts about booths or sales their role cannot see. Allow about 15 minutes.

## When to Use It

- **A multi-booth studio.** Your operator in the East region gets "5 booths in East are offline" when a mall loses power, not five separate alerts, and never hears about the West booths.
- **A self-service booth in a mall.** A "Still out of paper" alert an hour later tells you nobody has loaded a new roll yet. Press **New roll loaded** right on the notification once someone has.
- **An event rental business.** Pause alerts for the night after the event, and get a morning brief at opening time with yesterday's sales and the booths that need paper.
- **A business with partners or investors.** They get a daily or weekly sales summary for their own booths instead of an alert for every sale.

## Before You Start

- Pixture Manager on your phone, signed in with your Pixture account: [Pixture: Photobooth Manager](https://apps.apple.com/app/pixture-photobooth-manager/id6819138305) on iPhone, or [Pixture Manager on Google Play](https://play.google.com/store/apps/details?id=io.pixture.dashboard) on Android. Update it to the latest version: older versions get alerts in English only and have fewer switches.
- Any plan: notifications work on Pix Starter and Pix Pro.
- To set alerts per role (Step 1) you are the account owner, or your role has **Manage members**.
- For the morning brief and the opening-time rules, your booths need opening hours. See [Watch Booth Health and Get Alerts](./booth-health-alerts.md).

Alerts come only as phone notifications and in the app's inbox. There are no alert emails or WhatsApp messages.

## Prepare

Read who gets what. An alert reaches a person only when their role holds the permission in the second column and covers the booth the alert is about. Each person then switches off what they do not want.

| Group | Alerts | Who can get them | On by default |
|---|---|---|---|
| **Booth health** | Offline, back online, not open yet, still offline. Problems: camera, printer, screen, clock, storage, memory, heat. Paper low, paper empty, still out of paper. Morning brief | **View health** or **Operate booths**, for the booths the role covers | Yes |
| **Sales** | Every sale, daily summary, weekly summary, payments are failing | **View transactions** | Every sale: the owner and roles with **Manage finance**. Daily summary: everybody else. Weekly summary: everyone |
| **Finance** | Statements sent, a statement could not be sent, month result | **View finance**. Statement alerts only for roles that see every booth | Yes |
| **Marketing** | A promotion starts today, ends in 3 days, ended. Top template of the week | **Campaigns tab** for promotions, **View Pix Design** for templates | Yes |
| **Booths and team** | Your pairing code, a computer was paired, a computer was unlinked, a new teammate joined | **Operate booths** for pairing, **Manage members** for new teammates | Yes |
| **Account** | Pix Pro ends soon, Pix Pro payment failed, Event Pass started, Event Pass ended | **View billing** | Yes |
| **Tips and news** | One tip a week at most, new features, milestones | Everyone. Each tip only goes to people it applies to. Milestones: the owner and roles with **Manage finance** on every booth | Yes |

Three alerts have no switch of their own:

- **Your role changed** goes to the person whose role changed, always.
- **Your statement is ready** goes only to the partner it is about, when their Pixture sign-in email is the partner's email.
- **Payments are failing** (3 declined payments in a row at one booth within 15 minutes, at most once an hour) goes to people who get every sale and to Booth health people. It stops when they switch off both.

The account owner always gets everything their switches allow: role settings never limit the owner.

## Step 1: Choose what each role gets

On the website, as the owner or with **Manage members**:

1. Click **Settings** in the sidebar, then **Members**, then **Manage Roles**.
2. Click **Edit** on a role, for example Operations.
3. On the **Booths** tab, switch off **All booths** to limit the role. Tick whole **Regions** (each shows its booth count), and use **Choose** under **Single booths** for booths outside a region. A region stays up to date: a booth you add to the region later is covered without editing the role.
4. On the **Notifications** tab, switch off the groups this role should not get. A dimmed switch reads "Needs a permission above": give the role that access on the **Permissions** tab and it comes alive.
5. Click **Save Changes**.

![Edit Role on the Booths tab, set to the East and West regions](/img/docs/steps/tutorials-phone-notifications--role.webp)

![Edit Role on the Notifications tab, with a switch for each alert group](/img/docs/steps/tutorials-phone-notifications--role-alerts.webp)

The regions you give a role are its access everywhere, not only for alerts: Dashboard, Booths, Transactions, Gallery and Health show the same booths. The role editor in the Android app has the same **Notifications** section and region picker.

<!-- UNCONFIRMED-IPHONE: the iPhone role editor gets the same Notifications section and region picker in the stage 5 iPhone build (not built yet). -->

A manager whose own role does not see every booth cannot give a role regions: "Only someone who sees every booth can give a role regions." Ask the owner.

## Step 2: Allow notifications on your phone

1. Open Pixture Manager and allow notifications when it asks.
2. If you said no earlier: open **Settings** in the app. Under **Notifications**, **Push Notifications** shows **Enable** while they are off. Tap it, then allow Pixture Manager in your phone's settings.
3. Tap **Notification Settings**.

One phone can get alerts from several accounts you belong to. Each alert then starts with the account's name, for example "Acme: Wynwood Mall is offline".

## Step 3: Choose your own alerts

**Notification Settings** shows **Pause** and **Booths** at the top, then one card per group.

1. Switch single alerts on or off. The group's own switch turns all of its alerts on or off at once.
2. Under **Sales**, pick how you hear about money: **Every sale**, **Daily summary**, **Weekly summary**, any mix, or all off. Sales has no group switch.
3. A group with a lock is decided by your role. "Not in your role" means your role lacks the permission the alerts need. "Off for your role" means the owner switched the group off for your role (Step 1). Ask the owner if you need it.

![Notification Settings on Android with Pause, Booths and the Booth health switches](/img/docs/steps/tutorials-phone-notifications--settings.webp)

![The Sales card with Every sale, Daily summary and Weekly summary, and the locked Finance and Marketing groups](/img/docs/steps/tutorials-phone-notifications--locked.webp)

Your choices belong to you, not to the phone: they follow you to a new phone and stay after you sign out and back in.

The booth page in the app still has its own **Notifications** card. Switching an alert off there silences it for that one booth only.

## Step 4: Pick the booths you look after

1. Tap **Booths**.
2. **All my booths** gives you alerts for every booth your role covers. **Chosen** lets you tick **Regions** and single booths. Search finds a booth or region by name, and the bottom line counts them ("36 of 130 booths").
3. Tap **Save**.

![The Booths sheet with Chosen, the Bali and Jakarta regions ticked and 36 of 130 booths](/img/docs/steps/tutorials-phone-notifications--booths.webp)

You can only choose within your role's booths. Your choice also narrows your daily and weekly summaries, the month result and the morning brief: they count only the booths you chose. Alerts that are not about one booth (Pix Pro and Event Pass, statements, milestones) are not narrowed.

## Step 5: Pause when you are off

1. Tap **Pause**.
2. Pick **For 1 hour**, **Until tomorrow 08:00** (your phone's morning) or **Until I turn it back on**, then tap **Pause**.
3. To end it early, tap **Pause** again and **Turn back on**.

While paused, nothing pops up on any of your phones, but every alert still lands in the inbox, so you can read what happened later.

## Step 6: Send yourself a test

At the bottom of **Notification Settings**, tap **Send a test notification**. Within a few seconds one sample alert arrives for each alert group you have on, for example "🔴 Test booth is offline" for Booth health. Each one starts with "Test:". A group that is off for you or your role sends nothing, so the test also shows which alerts you get. If every group is off, one plain test alert arrives instead. The line under the button says what happened:

| Message | What it means |
|---|---|
| "Sent to 1 phone." | It went out. If nothing showed, check the phone's own notification settings and Do Not Disturb |
| "Notifications are paused until ..." | Your Pause is on (Step 5) |
| "No phone is registered yet." | This phone never finished signing up for alerts. Allow notifications for Pixture Manager, then open the app again |
| "Notifications are off for Pixture Manager on this phone." | Tap **Open settings** and allow them |
| "Could not reach your phone. Try again." | The phone's push service did not answer. Try again in a minute |
| "Wait a moment before sending another test." | One test every 30 seconds |

Test alerts do not go into the inbox.

## Step 7: Act from the notification

**What an alert looks like.** A problem starts with 🔴 ("🔴 Mall Booth 1 is offline") and a warning with ⚠️ ("⚠️ Mall Booth 1 paper is low"). Good news and info have no mark. On iPhone the alert shows the Pixture Manager icon. On Android it shows the Pixture photo-strip mark, white on a dark circle, and a small round icon in the alert's colour.

Press and hold the alert on iPhone, or open it up on Android, to see its big picture and its buttons. The picture has the same colour: green for good news, red for a problem, amber for a warning, orange for info. A payment, for example, shows a card on a payment reader.

The buttons do the job without opening the app.

<!-- UNCONFIRMED-IPHONE: the iPhone build is not ready. Its button label is planned as "Mute this booth for 1 hour" (Android shows "Mute 1 hour" because Android cuts long labels), and the picture on iPhone needs the new app version too. -->

| Button | On which alerts | What it does |
|---|---|---|
| **Mute 1 hour** | A booth is offline, still offline | Stops Booth health alerts about that one booth popping up on your phones for an hour. Only for you, and sales still arrive. Press it again to restart the hour. When the hour is over, you get one "still offline" reminder if the booth is still down |
| **New roll loaded** | Paper empty, still out of paper | Starts the paper count again with the last roll size, as on the Health page. Needs **Operate booths** on that booth |
| **Copy code** | Your pairing code | Copies the code, ready to type on the booth computer |
| **Mark as read** | Every alert | Marks it read in your inbox and clears it |

![An offline alert on Android with its picture, Mute 1 hour and Mark as read](/img/docs/steps/tutorials-phone-notifications--push.webp)

If a button cannot reach Pixture (no internet, or your role does not allow it), the alert stays and adds "Did not work. Open the app to try again." Tapping the alert itself opens the right page, for example the booth.

**Your pairing code on your phone.** When you make a pairing code on the website, the code is also sent to your phones, and only yours: "Pairing code for Wynwood Mall, 482 913. Type it on the booth computer. Valid 10 minutes." So you can walk to the booth with it. Codes made in the app, or by Lucy, are not sent again because you already see them. After 10 minutes the inbox shows "This code has expired".

## Step 8: Know what arrives on its own

**The inbox.** Tap the bell in the side menu. Every alert is there for 90 days, even the ones you did not see pop up. Each row has a small icon in a coloured circle: green good news, red a problem, amber a warning, orange info. Inbox titles have no 🔴 or ⚠️. Read and unread are yours: reading an alert does not mark it read for your teammates. **Mark All Read** clears your dots.

![The Notifications inbox on Android with an offline, payment, paper low, good morning and Pix Pro alert, each with its coloured icon](/img/docs/steps/tutorials-phone-notifications--inbox.webp)

**Summaries and their times**, in your account's time zone:

| Alert | When | Example |
|---|---|---|
| Daily summary | Every day at 21:00 | "Today: Rp 4.250.000 and $120. 85 sessions across 12 booths. Best: Wynwood Mall." |
| Weekly summary | Monday 08:00, for Monday to Sunday | "Last week: Rp 28.400.000. 560 sessions, up 12% on the week before. Best day: Saturday." |
| Month result | The 1st at 08:00 | "November: Rp 112.000.000. Profit after costs and tax: Rp 41.500.000." |
| Promotions | 09:00 on the day a promotion starts, 3 days before it ends, and after it ended | "Weekday deal ends in 3 days. Used 46 times so far." |
| Top template | Monday 09:00 | "Top template last week: Wedding gold. 212 sessions. 3 templates had none." |
| Tip | Tuesday 10:00, at most one a week | "Tip: load paper earlier at Kemang Mall. It ran out of paper 4 times in the last 30 days." |
| New feature | Between 09:00 and 20:00, after we publish it | "New in Pixture" and the feature |

Summaries use the same numbers as your Dashboard and count only your booths. Amounts in different currencies are never added together. A day or week with no sales sends nothing. A sale alert arrives as soon as Pixture learns of the sale. Sales that reach Pixture more than 15 minutes late, for example from a booth that was offline, are not sent one by one: they are counted in the summaries. Test payments never send an alert.

**The morning brief.** At opening time, one "Good morning" per person: how many of your booths are online, yesterday's sales (when your role can see sales), and which booths need paper or a check. "2 of 3 booths are online. Yesterday: Rp 250.000. Kemang Mall needs paper." It needs opening hours: on a day your booths have none, there is no brief.

**Tips** are based on your own account, for example a booth that keeps running out of paper or a template nobody picked in 60 days. Never more than one a week, and never the same tip twice within 60 days.

**Milestones** come rarely: your first sale, your best day ever, your 1.000th and 10.000th session, your best month. In your account's currency.

**One alert for many booths.** When several booths go offline, come back, or do not open within 2 minutes (a power cut at a mall), the first alert arrives at once and the rest come as one: "5 booths in East are offline". The region is named when all of them are in the same region. The inbox still has one row per booth.

**Still offline and still out of paper.** When a booth is still offline or still out of paper after one hour of its opening hours, and nobody on the team has read the first alert, it is sent once more: "Wynwood Mall is still offline. No signal for over an hour." Outside opening hours it waits.

**Opening hours keep closed hours quiet.** Offline alerts are skipped outside a booth's opening hours, but only when the booth follows opening hours (**Health > Opening hours**, on the phone or the website). A booth without opening hours counts as open all day. See [Give your booths opening hours](./booth-health-alerts.md#step-3-give-your-booths-opening-hours).

## Step 9: Follow an event on your lock screen

While an event runs, your locked phone shows it live: the event's times, today's sessions and prints, the lowest paper level among its booths, and a health line. Money is never shown.

It needs Pixture Manager 1.0.6 or newer on iPhone, or 1.0.3 or newer on Android. There is nothing to switch on: everyone whose role has **View events** gets every running event of the account, on every phone they are signed in on.

![A sample iPhone lock screen drawn by the app: Rina & Dimas Wedding, 18:00 - 23:00, 148 Sessions, 212 Prints, 8% Paper, 1 problem · Kemang Mall paper 8%, with Photos, Event and Health](/img/docs/steps/tutorials-phone-notifications--live-iphone.webp)

- **Times** at the top: "18:00 - 23:00". Before the start: "Starts 18:00". On a multi-day event: "Day 2 of 3 · 10:00 - 22:00", with that day's numbers. When it is over: "Ended 23:08".
- **The health line** has its own icon and colour: "All good · 3 of 3 online" in green, "1 warning · Hall B paper 18%" in amber, "1 problem · Kemang Mall paper 8%" in red. The Paper number turns amber or red too.
- **Buttons:** **Photos** opens the event's album, **Event** the event page, and **Health** the Health page, or that booth's health page when only one booth needs you. **Health** shows only when your role can see Health. After the event ends, only **Photos** and **Event** stay. Each button opens the app once you unlock the phone.

**Late.** Only for an event with a date and a start time:

- After the start time plus your late allowance (**Count as late after** in [Health > Opening hours](./booth-health-alerts.md#step-3-give-your-booths-opening-hours), 15 minutes unless you changed it), a booth that is not on yet shows in red: "Kemang Mall 17 min late". When no booth is on, the whole event shows **Late**.
- A booth that came on late shows "Kemang Mall started 19 min late" in amber for 30 minutes.
- Each late booth also sends one alert with sound, once per event day, in the Booth health group: "Kemang Mall is not open yet. Rina & Dimas Wedding started at 18:00. It has not come online yet."

![A sample iPhone lock screen drawn by the app for a late event: Late, 18:00 - 23:00, 0 Sessions, 0 Prints, Late 17 min · 0 of 3 online](/img/docs/steps/tutorials-phone-notifications--live-late-iphone.webp)

**When it runs:**

- **Starts** when the first booth of the event comes online, or at the event's start time, whichever comes first.
- **Ends** when the event ends, or after every booth has been offline for 30 minutes (not while the event is late). The final numbers stay for about 1 hour.
- It never makes a sound, and **Pause** does not stop it. A real problem still arrives as its own alert.

**On iPhone** it sits on the lock screen and in the Dynamic Island. Press and hold the Dynamic Island for the numbers, the health line and the buttons. Up to 5 events show at once, the earliest start first. A long day carries on past Apple's 8-hour limit.

**On Android** it is a notification at the top of the lock screen with **Photos**, **Event** and **Health**. On Android 16 a chip in the status bar shows the session count, or the problem ("17 min late"). Older Android phones show the same notification without the chip. Swipe it away and it stays away on that phone for the rest of the day.

![The live event on an Android lock screen: Live · 18:00 - 23:00, 148 sessions, 212 prints, Paper 63%, All good · 3 of 3 online, with Photos, Event and Health](/img/docs/steps/tutorials-phone-notifications--live-android.webp)

**To turn it off**, use the phone's settings. The app has no switch for it.

- iPhone: **Settings > Pixture Manager > Live Activities**.
- Android: the **Live events** notifications of Pixture Manager.

When the phone blocks it, the event page shows "Lock screen: off in phone settings · Open settings". Tap **Open settings** to allow it again.

## Check It Worked

- **Send a test notification** says "Sent to 1 phone." and a sample pops up for each group you have on.
- Ask a teammate with a region role to look at their **Booths** row: it lists only their regions.
- Quit the Pixture Photobooth app on a test booth during its opening hours. Within about 12 minutes your phone gets "🔴 ... is offline" with **Mute 1 hour** and **Mark as read**.
- On an event day, lock your phone. Once a booth of the event is online, the event shows with its times, numbers and health line.

## Tips

- **Give money and booths to different roles.** Operations gets Booth health and Booths and team; Finance gets Sales and Finance. Switch the rest off per role in Step 1, so nobody mutes the app because of noise.
- **Partners and investors on the daily summary.** One alert at 21:00 is easier to read than 160 sale alerts on a busy Saturday.
- **Use regions, not single booths,** for teams. A new booth added to the region is covered the same day.
- **Set opening hours.** They keep closed nights quiet, time the morning brief and decide when "still offline" is sent.
- **Pause, do not switch off,** after a long event. Pause keeps the inbox filling, so you can check what happened in the morning.

## Troubleshooting

| Problem | Why | Fix |
|---|---|---|
| No alerts at all | Notifications are off for Pixture Manager, Pause is on, or the phone is signed in to another account | Tap **Send a test notification** (Step 6) and do what its message says |
| The test arrives, but a booth alert does not | Your role does not cover that booth, you chose other booths (Step 4), or that alert or group is off | Check **Booths** and the switches. A locked group needs the owner (Step 1) |
| A teammate gets alerts about booths that are not theirs | Their role covers **All booths** | Limit the role to regions or booths (Step 1) |
| No alert for every sale | Every sale is off by default for roles without **Manage finance** | Switch **Every sale** on under **Sales** |
| Too many sale alerts | **Every sale** is on | Switch it off and keep **Daily summary** |
| No offline alert at night | The booth follows opening hours and is closed now (Step 8) | That is intended. Change the hours in **Health > Opening hours** if the booth should be open |
| No morning brief | Your booths have no opening hours today, or **Morning brief** is off | Give the booths opening hours |
| Alerts in the wrong language | Alerts follow the language your phone had when Pixture Manager last opened. Older versions of the app always get English | Update Pixture Manager, set the phone's language, then open the app again (or tap **Send a test notification**) |
| No picture or buttons on an alert | They show only when the alert is opened up. Older versions of the app have none | Press and hold it (iPhone) or open it up (Android). Update Pixture Manager |
| A button says "Did not work" | No internet, or your role cannot do it at that booth | Open the app and do it there |
| No live event on the lock screen | Pixture Manager is older than 1.0.6 (iPhone) or 1.0.3 (Android), or your role lacks **View events** | Update Pixture Manager. Ask the owner for **View events** |
| The event page says "Lock screen: off in phone settings" | The phone blocks it | Tap **Open settings**. On iPhone, allow **Live Activities**. On Android, allow the app's notifications, including **Live events** |
| An iPhone shows only some of the running events | An iPhone shows up to 5 at once, the earliest start first | Open the others in the app |
| A booth never shows as late | The event has no date or no start time | Give the event a date and a start time |

## Related

- [Watch Booth Health and Get Alerts](./booth-health-alerts.md)
- [Add Your Team and Set Roles](./team-and-roles.md)
- [Run Your Account from Your iPhone](./iphone-app.md)
- [Notifications, Lucy and Settings](../iphone-app/notifications-lucy-and-settings.md)
