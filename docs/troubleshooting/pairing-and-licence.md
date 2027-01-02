---
sidebar_position: 2
title: Pairing and Pix Pro Problems
description: "Fixes for pairing and licence problems: Pair a computer refused, \"Invalid pairing code\", an expired or used code, the old computer still on the booth after signing out, an Event Pass bought but the booth still watermarked, \"Device limit reached\", a popup saying Pix Pro or the pass ended, \"Pix Pro ended, reconnect to check\", and a Google or Apple account that has no password on the booth."
tags: [troubleshooting, pairing, pix-pro, event-pass]
---

# Pairing and Pix Pro Problems

Start here when a computer will not pair to a booth, or pairs but runs watermarked or blocked. Problems are ordered by how often operators report them. In the dashboard, pairing lives on the booth's **Computer** tab (the booth app's help text still calls it the Device tab), and Pix Pro and Event Passes live on the **Devices** page in the sidebar.

### I cannot get a pairing code

**On screen:** The **Pair a computer** popup says "Pix Starter runs on one computer" ("Add Pix Pro to pair a second computer."), "All N computers are in use" ("Unlink one, or add another computer to your subscription.") or, on an event, "Get Pix Pro or an Event Pass first".

**Also described as:** "code isn't generating", "generate code tidak mau diklik", "generate code greyed out", "kode pairing belum muncul", "where is the pairing code".

**Check first:** **Booths > booth > Configure > Computer**. Is a computer already listed there? Then check the plan: Pix Starter, Pix Pro, or Event Passes.

**Fix:**
1. **Where the code is:** **Booths**, pick the booth, **Configure**, the **Computer** tab, **Pair a computer**. The 6-digit code goes into the pairing screen on the booth computer.
2. **The booth already has a computer:** one booth holds one computer. On the same tab, click **⋯** > **Pair a different computer**; the old computer is unlinked when the new one enters the code. Replacing a booth's computer this way always works, even on Pix Starter.
3. **"Pix Starter runs on one computer":** another booth already has your one Pix Starter computer. Unlink it from that booth, or add Pix Pro or an Event Pass on the **Devices** page. A second booth on Pix Starter does not offer the free trial.
4. **"Computer limit reached":** what you have runs on another computer. Click **Move it to another computer** and enter the code on the new one, or buy another. See [Move It to This Computer](../desktop-app/licence-on-the-booth.md#move-it-to-this-computer).
5. **"All N computers are in use":** every Pix Pro place on your subscription is on a computer. On **Devices**, open **Manage** on one you no longer use and click **Unlink**, or add a computer to your subscription.
6. **On an event, "Get Pix Pro or an Event Pass first":** each event computer needs an Event Pass or Pix Pro. Buy one, then pair from the event's **+ Pair a computer**. Is your free trial running on a booth computer? For an event that runs today, the popup gives a code and names that computer ("Enter it on Studio PC. Its free trial runs this event."): enter it there. See [Events](../dashboard/events.md).

**Still stuck:** Send support the booth name and a screenshot of the Computer tab or the popup.

### The booth says the code is invalid, used or expired

**On screen:** On the booth's pairing screen: "Invalid pairing code. Please check the code and try again.", "This pairing code has already been used. Please generate a new code from the dashboard." or "This pairing code has expired. Please generate a new code from the dashboard."

**Also described as:** "kode pairing tidak bisa", "code expired", "invalid code".

**Check first:** The countdown in the **Pair a computer** popup. A code lasts 10 minutes and works once.

**Fix:**
1. Make sure you typed the newest code. **New code** cancels the previous one. Reopening **Pair a computer** shows the same code until it expires.
2. Expired or used: click **New code** in the popup and type it within 10 minutes.
3. Type the code on the booth computer, on Pixture Photobooth's **Pair this booth** screen, not on the computer you use for the dashboard.

**Still stuck:** If a fresh code still fails, send support the booth name, the exact message and the time you tried.

### Signing in with a Google or Apple account fails

**On screen:** On the booth's sign-in screen: "This account signs in with Google or Apple, so it has no password. On a booth computer, use the Pairing Code tab instead, or set a password with Forgot password on pixture.io."

**Check first:** How you signed up. An account made with Google or Apple has no password, so the email and password sign-in on the booth cannot work.

**Fix:**
1. Pair with a code instead: click **Pair a computer** on the booth's **Computer** tab and type the code on Pixture Photobooth's **Pair this booth** screen.
2. Or set a password: use **Forgot password** on pixture.io, then sign in on the booth with your email and the new password.

### The old computer is still on the booth after signing out {#the-old-computer-is-still-on-the-booth-after-logout}

**On screen:** The booth's **Computer** tab still lists the old computer instead of **Pair a computer**.

**Also described as:** "sudah logout di komputer lama tapi kodenya belum muncul", "logout didn't unlink".

**Check first:** **Booths > booth > Configure > Computer**.

**Fix:**
1. **Sign out** on the booth unlinks the computer only when the booth reaches Pixture at that moment. A computer that was offline, switched off or reset never told the dashboard.
2. Click **Unlink** on the Computer tab, then **Pair a computer** for the new computer. Or use **⋯** > **Pair a different computer** straight away.
3. Before you reset, reinstall or hand over a computer, check the operator menu reads **Uploads: up to date**. See [Photos are missing after the computer was reset](./uploads-and-sharing.md).

**Still stuck:** Send support the booth name and the old computer's name.

### I bought an Event Pass but the booth is still watermarked

**On screen:** The operator menu says "Photos have a watermark" and the badge reads **Pix Starter**, and photos carry the Pixture watermark. Starting a pass on a computer that never paired shows "This device is not registered with Pixture yet. Pair it to a booth first, then try again."

**Also described as:** "sudah bayar, cara klaimnya gimana", "event pass sudah dibeli tapi masih watermark", "how do I use my pass", "pass belum terpakai", "I paid but nothing changed".

**Check first:** You are standing at the booth computer, not the computer you use for the dashboard. The booth is paired and online.

**Fix:**
1. An Event Pass never starts by itself. On the booth computer, open the operator menu, tap **Get Pix Pro**, then the small link **Use an Event Pass (N left)**, then **Use 1 Event Pass**. Its 24 hours start now.
2. On an event, the menu has **Use an Event Pass**, or the booth shows "Use an Event Pass for today?": tap **Use Event Pass**.
3. Check the badge now reads **Event Pass until HH:mm**.
4. **Bought it during the free trial?** A computer on its trial cannot take a pass, so the pass is still waiting in your account. That is expected: start it at your next event, the same way.

**Still stuck:** Send support the booth name and a photo of the operator menu with its badge. See [Pix Pro on the Booth](../desktop-app/licence-on-the-booth.md).

### "Device limit reached"

**On screen:** On the booth, "Device limit reached". Customers see "Please call the operator." The operator menu says "This booth can't start", and its badge reads "Blocked, all N devices active".

**Also described as:** "what does device limit mean", "booth blocked", "tidak bisa mulai sesi".

**Check first:** The **Devices** page: how many places your Pix Pro subscription has and which computers hold them.

**Fix:**
1. Standing at the booth? Tap **Fix this** in the operator menu. **Computer limit reached** can [move Pix Pro or a running Event Pass here](../desktop-app/licence-on-the-booth.md#move-it-to-this-computer) from another computer.
2. From the dashboard: **Unlink** a computer you no longer use on **Devices** (its **Manage** menu), or add a computer to your subscription. The blocked computer picks up Pix Pro on its next check-in, within a few minutes.
3. For one day, an Event Pass also unblocks it: tap **Fix this**, then **Use an Event Pass (N left)**.

**Still stuck:** Send support the booth name and a screenshot of the Devices page.

### A popup says the Event Pass, trial or Pix Pro has ended

**On screen:** "Your Event Pass has ended", "Your free trial has ended" or Pix Pro ended on this computer, with **Manage devices** and **Keep the watermark for now**.

**Also described as:** "event pass habis", "trial ended", "watermark muncul lagi".

**Check first:** The menu badge, and the **Devices** page.

**Fix:**
1. Tap **Manage devices** and scan the QR code to open the Devices page on your phone.
2. Start another Event Pass, or renew Pix Pro, from the operator menu. See [Start a Trial, an Event Pass or Pix Pro at the Booth](../desktop-app/licence-on-the-booth.md#use-an-event-pass-on-this-computer). A session already running finishes clean.
3. From booth 1.2.60, a computer in Kiosk mode whose free trial ended with nothing else to use shows "Your free trial has ended" once, with "Get an Event Pass or Pix Pro on the Devices page of your dashboard." An event computer whose Event Pass or trial ended stops starting sessions and asks for an Event Pass.

**Still stuck:** Send support the booth name and the time the popup appeared.

### "Pix Pro ended, reconnect to check"

**On screen:** The menu badge reads "Pix Pro ended, reconnect to check".

**Also described as:** "pix pro ended", "watermark padahal sudah langganan".

**Check first:** **Internet** at the bottom of the operator menu.

**Fix:**
1. Pix Pro expired while the booth was offline, so it turned watermarked. Get the booth online.
2. On its next check-in it clears the watermark if your account still has a place for it.

**Still stuck:** Send support the booth name and the app version.

### Cannot re-pair after signing out {#cannot-re-pair-after-logout}

**On screen:** Pairing is refused although the computer was signed out.

**Also described as:** "tidak bisa pairing lagi setelah logout".

**Check first:** The app version at the bottom of the operator menu.

**Fix:**
1. Update the app. Older versions left Pix Pro on the computer when it signed out; current versions return Pix Pro and the trial to your account.
2. A running Event Pass leaves the computer when it signs out but keeps running with the same end time. The next event computer that starts its booth continues it; a computer in Kiosk mode cannot.

**Still stuck:** Send support the app version and the booth name.

## Related

- [Pix Pro on the Booth](../desktop-app/licence-on-the-booth.md)
- [Computers and Pairing](../dashboard/device-management.md)
- [Add or Move a Computer](../tutorials/add-or-move-a-computer.md)
- [Troubleshooting](../desktop-app/troubleshooting.md)
