---
sidebar_position: 3
title: Customise the Booth Screens
description: Build your own booth screen design in the Pix Design UI Editor, from the Start Screen to Sharing, then assign it to a booth.
tags: [tutorials, pix-design, ui-editor, booth]
---

# Customise the Booth Screens

**Prefer video?** Watch Pixture Academy [Lesson 8: Design Your Photo Booth Screens with the Pixture UI Editor](https://www.youtube.com/watch?v=1c1mb_lEsbA&list=PLZTf3mqbG8po).

In this tutorial you will create a UI project in Pix Design, design the Start, Payment, Templates, Capture, Review, Filter and Sharing screens, preview and save the design, and assign it to a booth. Allow about 45 minutes for a first design.

This is for a booth's own screen design (a Kiosk booth). Screens for an event are designed on the event page instead: see [Design an Event Start Screen](./event-start-screen.md).

## When to Use It

- **Self-service mall booth:** customers walk up alone, so the screens do the selling. Put your price, your best template and a big start button on the Start Screen, and a clear QR payment screen after it.
- **Multi-booth studio:** one design for every branch keeps the look the same everywhere. **Duplicate** it for a branch that needs a small change.
- **Pop-up box for a brand:** the sponsor's colours, logo and a looping video on the Start Screen. Make a copy of your usual design for each client.
- **Coin or card payments:** the Payment Screen and its coin and card sub-screens tell customers what to do with the machine.

Just want your colours and logo everywhere without designing each screen? Set up [your Brand](./set-up-your-brand.md) first: new designs start in your colours.

## Before You Start

- **Plan:** any. Pix Starter can edit and save its one screen design; a new project needs Pix Pro or the free trial.
- **Your booth screen's orientation:** Landscape (1920 x 1080) or Portrait (1080 x 1920). It is fixed once the project is created.
- **A booth** paired with the Pixture Photobooth app, to test the design. See [Set Up a Booth From Scratch](./set-up-a-booth.md).

## Prepare

- **Backgrounds at screen size:** 1920 x 1080 px for landscape, 1080 x 1920 px for portrait, one per screen you want to dress up. Keep the middle calm: buttons, the live view and the template cards sit on top.
- **A short looping video** (optional) for the Start Screen. It catches the eye of people walking past.
- **Your logo** as a PNG with a transparent background.
- **Big tap targets.** Customers tap with a finger, often in a hurry. Leave room for buttons that are easy to hit, and keep the top-right corner free: the hidden operator menu opens there (you can move it, see [Tips](#tips)).

## Step 1: Create the UI project

1. Click **Pix Design** in the sidebar, then open **UI Editor**.
2. On **UI Projects**, click **New Project**.

![UI Projects list with project cards, Manage UI Project and New Project](/img/docs/steps/tutorials-customise-kiosk-screens--pix-design-ui-projects.webp)

3. Type a **Name**, pick the **Screen** (**Computer** Landscape 1920×1080 or Portrait 1080×1920, an **iPhone**, **iPad** or **Android** model, or a **Custom** size), pick the **Language** guests read, keep the **Look** on **Light** (or pick **Dark** or **Classic**), tick one or more **Modes**. See [One design in another language](./country-currency-language.md#project-language).

![New UI Project window with Name, Screen, Language, Look and Modes](/img/docs/steps/tutorials-customise-kiosk-screens--pix-design-new-ui-project-modal.webp)

Each mode sets the flow its sessions follow:

| Mode | Flow |
|---|---|
| Photo | Start, Pay, Template, Shoot per slot, Filter, Share |
| Studio | Start, Pay, Template, Timed shoot, Pick photos, Filter, Share |
| Decor | Start, Pay, Template, Shoot, Filter, Draw, Share |
| Simple | Start, Pay, B&W or colour, Shoot, Share |
| Newspaper | Start, Pay, Newspaper, Shoot, Share |

"Pick one or more. Photo, Studio and Decor can change later in the editor; Simple and Newspaper can't be combined." With two or more modes, customers pick one with the **Mode buttons** on the Start Screen; that needs Pixture Photobooth 1.2.4 or newer. Studio mode needs 1.1.98 or newer. See [Studio Sessions](../desktop-app/studio-sessions.md).

4. Pick the **Look**: **Light** ("Bright, clean, studio style"), **Dark** ("Same layout, dark colours": the Light layout in dark colours, needs Pixture Photobooth 1.2.63 or newer) or **Classic** ("Today's look"). **Light** is ticked by default. Light is a white, Korean self photo studio look with a letter-tile title, black pill buttons and a studio-paper backdrop. Every part of it is a normal block you can move, resize and recolour. If you pick only Newspaper and/or Decor, the Look switches to Classic and Light and Dark are switched off with "Light and Dark aren't ready for this mode yet". Then click **Create Project**.

<!-- SHOT-NEEDED: dashboard: New UI Project modal with the Look choice, Light and Classic -->

:::tip When to pick Light
Pick **Light** for a bright, clean studio feel, or when your [Brand](./set-up-your-brand.md) is light and simple. Light projects need Pixture Photobooth 1.2.56 or newer to show the letter tiles and the header band. Older booths show plain text and a plain box. On a light page, set **Padlock colour** to **Dark** so staff can see the faint padlock. A new account's first project is Light when all its booths run 1.2.56 or newer.

With two or more modes, a Light project shows **Touch to start** on Start. Tapping it opens a **Pick a mode** popup. To change that, select the Mode buttons block and change **Show as**. To restyle the payment, PIN, consent and other popups in one place, open **Popups: Edit** under the lock settings. See the [UI Editor](../dashboard/pix-design/ui-editor.md#popups).
:::

## Step 2: Find your way around the editor

- **Page list** down the left: Start, Custom, Payment, Templates, Capture, Adjust, Filter and Sharing (a Studio project adds Assign photos, a Decor project adds Decor). Review sits under Capture, and a Light project's payment pages sit under Payment. Each page is one booth screen; click it to open it. Custom is an optional extra page; include it with **Enabled in session flow**.
- **Canvas** in the middle. At its top right, **Snap** for alignment, **Popup** to show a booth popup over the page, and **Print** for the sample print. At its bottom right, **Fit**, zoom and **1:1**.
- **Floating palette** at the bottom of the canvas adds blocks: Text, Image, Start Button, Next Button, Live View, Template Cards, Preview Cards, QR Code, Session Timer, Filter Strip and more.
- **Right rail**: **PAGE BACKGROUND** first (Type: **Solid Color**, **Image**, **Gradient**, or **Video** on the Start page), then the page's own settings, then the settings of the selected block.
- **Layers** under the page list, at the bottom left, lists the blocks on the page.
- The top bar shows the project name and where it is used (**Unused** or **N booths**). The Pixture logo at its left goes back to the dashboard. At its right: undo and redo, **Preview**, which shows the design as the booth will, and **Save**, which stores it. The top bar reads **Saved** when nothing is pending.

## Step 3: Design the Start Screen

1. On the **Start** page, set **PAGE BACKGROUND > Type** to **Image** and upload your artwork, or **Video** for a looping clip. **Solid Color** and **Gradient** work too.
2. Under **SESSION TRIGGER**, tick how a session starts: **Touch Screen** (tap anywhere), **Start Button** (Classic designs only, adds a button block you can style; Light and Dark always have **Touch to start**), **F13** (for a cash system or a remote button) and **Space, S, Page Up, Page Down Keys**.
3. In the **Start** page settings, keep **Enabled in session flow** on and set the **Idle Timeout**, the number of seconds before the booth returns to the start.

![UI Editor on the Start page with the page list, the canvas with a Start button, and Page Background, Idle Timeout and Session Trigger marked](/img/docs/steps/tutorials-customise-kiosk-screens--pix-design-ui-editor-start.webp)

**CAPTURE SETTINGS > Show live view** puts the camera feed on the Start Screen, so passers-by see themselves. Every page has **Enabled in session flow**; when it is off, the booth skips that screen.

## Step 4: Design the Payment Screen

1. Open the **Payment** page. On a Light project its pages sit under it in the page list: **Choose your print**, **How many?**, **Pay with** and **QR Pay**. **Advanced** adds **Voucher**, **Coin**, **Card** and **Payment Success**. Besides the main screen with the QR payment, it has sub-screens for **voucher**, **coins**, **card** and **success**. Design the ones your customers will meet; a sub-screen with only a background counts as designed.
2. Add the blocks the screen needs: **Payment QR** shows the gateway's QR code; **Voucher Input** has an editable title, subtitle and button colours (an empty title hides the line), or use the plain **Voucher Field** code box for your own artwork; **Payment Status** shows where the payment stands.
3. Under **Inactivity** and **Timeout**, keep or adjust the defaults: the screen returns to the start after 120 seconds idle (0 = never), a voucher, coin or card step returns to the methods after 60 seconds, and the success screen stays 3 seconds (0 = wait for a tap).

![UI Editor on the Payment page of a Light design, with Inactivity and Timeout marked](/img/docs/steps/tutorials-customise-kiosk-screens--pix-design-ui-editor-payment.webp)

On Light, running out of time on **Pay with** goes back to Start and nothing is charged. Templates continues with the highlighted frame, Filter with the current filter, and Choose your photos fills the empty slots. No timer runs while a payment is in progress.

Prices show in your account's currency, for example Rp 35.000 or $35.00.

**Older Light project?** Click **Update to the latest Light layout** in the editor. It rebuilds the pages to the newest Light design and keeps your colours, logo, texts and page settings. Nothing changes until you click it. The new look needs booth app 1.2.63 or newer.

On Light projects a button can show an icon: select it and open **Properties > Icon**.

The success screen also shows when a voucher covers the whole price; free sessions skip the Payment Screen entirely. The QR payment popup takes its colours, fonts and buttons from this design.

## Step 5: Design the Templates screen

1. Open the **Templates** page and select the **Template Cards** block. It shows every template assigned to the booth, using the thumbnail rendered in the Template Editor.
2. Size and place the block, and set the card shadow and corner radius (the default radius is 0). Templates with categories get a category rail that scrolls when there are many.

![UI Editor on the Templates screen](/img/docs/steps/tutorials-customise-kiosk-screens--pix-design-ui-editor-templates.webp)

## Step 6: Design the Capture and Review screens

1. On the **Capture** page, place the **Live View** block where customers see themselves while they pose, and set its camera frame ratio to match your template's slots. The countdown to each shot runs on this screen.
2. Set **Session Time** in the page settings. The countdown starts at the first capture; a **Session Timer** block only displays it, always as MM:SS.
3. Add the **Preview Cards** block: one square card per template slot, numbered while empty, filled as the shots land, with the current slot ringed. A **Photo Counter** block shows how many shots are done.

![UI Editor on the Capture screen](/img/docs/steps/tutorials-customise-kiosk-screens--pix-design-ui-editor-capture.webp)

4. On the **Review** page, place the **Review Photo** block and the **Retake Button** and **Next Button**; the built-in buttons size to their blocks. Under **Review Settings**, turn on **Advanced mode** if customers should adjust each photo: tapping a slot on the composed preview lets them scale, move and mirror that one photo.

On a Light project, guests can also tap a photo in the strip to retake just that one. Select **Preview Cards** to change it, and tick **Countdown inside the button** on the Next button if you want the button to empty instead of showing seconds. On the Adjust screen, guests get a **Beautify** button above Mirror.

## Step 7: Design the Filter and Sharing screens

1. On the **Filter** page, add the **Filter Strip** block, a grid of filter cards, and choose its card ratio (16:9 to square; square is the default). Filter cards take their corner radius from the strip. Add a **Filter Preview** block so customers see the chosen filter on their photo.
2. On the **Sharing** page, add the **QR Code** block (the link to the customer's photos), the **Composed Preview** block (the finished print) and a **Finish Button**. With the showcase loop off, the preview shows the live photo once it is ready; GIF previews show the real GIF. If you sell extra prints, the price comes from **Extra prints** under **Extras** in the booth's prices on Products and the extra prints control appears on this screen.

![UI Editor on the Sharing screen](/img/docs/steps/tutorials-customise-kiosk-screens--pix-design-ui-editor-sharing.webp)

## Step 8: Preview, save and assign

1. Click **Preview** to walk through the screens as a customer would, then **Save**.
2. Assign the design: on **UI Projects**, open the card's menu and choose **Assign to booths**; or open the booth's **UI Project** tab, pick the project from the dropdown and click **Save**.

![Booth UI Project tab with the grouped project dropdown open on Several modes, Photobooth mode and Newspaper mode, and the Save button](/img/docs/steps/tutorials-customise-kiosk-screens--booth-ui-project-tab.webp)

The card menu also offers **Duplicate** (start a variant for another client), **Rename**, **Add frame template to this project** and **Delete**.

:::caution A cash system needs F13 alone
If a coin acceptor or card reader starts sessions by pressing F13, tick **F13** as the only session trigger and turn the Payment Screen off. Any other trigger lets customers start without paying. See [Connect a Coin Acceptor or Card Reader](./connect-a-coin-or-card-reader.md).
:::

## Check It Worked

- The project card on **UI Projects** shows the booth count, and the editor header reads **N booths** instead of **Unused**.
- The booth's **UI Project** tab shows the project and its **Booth mode**.
- On the booth, run a test session and walk through every screen you designed.

## Tips

- **Duplicate before you experiment.** **Duplicate** in the card menu copies a working design, so a test never breaks a booth that is earning.
- **Move the hidden lock** if your design puts a button in the top-right corner: on the Start Screen, set **Lock button** to another corner.
- **Turn off screens you do not need.** Every page has **Enabled in session flow**. Fewer screens means shorter sessions and more customers per hour.
- **Preview on the booth, not only in the browser.** Text that looks fine on a laptop can be too small on a booth screen across the room. Run one full test session after every change.
- **Free sessions skip the Payment Screen.** No need to design it for a booth that does not charge.

## Troubleshooting

| Problem | Why | Fix |
|---|---|---|
| **New Project** reads **Upgrade to Create** | Pix Starter holds one screen design | Start the free trial or buy Pix Pro |
| A screen never appears on the booth | **Enabled in session flow** is off for that page; for the Payment Screen, **Payment on this booth** is off or the computer is on Pix Starter | Turn the page on; check the booth's Payment tab |
| The booth still shows the old design | The project is not assigned to that booth | Booth > **UI Project** tab, pick the project, **Save** |
| A booth with a Studio project still runs the normal photo session | The booth's Pixture Photobooth app is older than 1.1.98; the booth's page shows a warning to update it. An older booth runs the normal photo session until it updates | Update the app from the operator menu (**Updates**) |
| Customers cannot start a session | No session trigger ticked and no Start Button on the canvas | Tick **Touch Screen** or add a **Start Button** |

## Related

- [UI Editor](../dashboard/pix-design/ui-editor.md)
- [Photo Session Flow Overview](../desktop-app/session-flow/overview.md)
- [Branding Your Booth](../guides/branding-your-booth.md)
- [Set Up a Booth From Scratch](./set-up-a-booth.md)
- [Set Up Your Brand](./set-up-your-brand.md)
- [Design an Event Start Screen](./event-start-screen.md)
