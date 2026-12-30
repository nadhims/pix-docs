---
title: Release Notes
description: What changed in recent versions of the Pixture Photobooth app.
---

# Pixture Photobooth app Release Notes

The Pixture Photobooth app updates itself in the background and asks to restart when the booth is idle. See [Software Updates](/docs/desktop-app/software-updates). The version a booth is running is shown at the bottom of its operator menu and on the dashboard's Health page.

## 1.2.96 (31 December 2026, Mac and Windows)

- **A free Pix Pro is easy to see**: when an event computer had no licence, its menu said all computers on your plan were in use, even when a Pix Pro or your free trial was free. The menu now says there is one to use, next to the button that turns it on.

## 1.2.95 (30 December 2026, Windows)

- **Installing on a new computer**: the Windows installer sometimes closed before it installed anything. This is fixed. Booths that already have the app were not affected.

## 1.2.94 (30 December 2026, Mac and Windows)

Every booth:

- **Simple mode**: guests tap to start, pick black and white or colour, and get their photos. There is no template to choose, because the booth uses the one you added. With black and white, the camera picture turns black and white too. You can design both screens with your own pictures and click areas. See [Simple mode with your own pictures](/docs/dashboard/pix-design/ui-editor#simple-mode-with-your-own-pictures).
- **The right live photo**: when a guest finished very quickly, their live photo could show for a moment on the next guest's Sharing screen. Each guest now sees only their own.

## 1.2.93 (30 December 2026, Mac and Windows)

Every booth:

- **Help for a dark live view**: with a flash, the live view can look dark even when the photos come out fine. On the booth's **Camera** page, tap **Live view too dark?** to see which setting to change in your camera's menu. It covers Canon, Sony, Nikon and Fujifilm, and tells you when a camera has no such setting. Still dark after that? The room needs a light that stays on. Scan the QR code for the full guide. See [Get a Bright Live View with Flash](/docs/tutorials/bright-live-view-with-flash).
- **2 inch cut on Perforated and Triple strip paper**: the booth can now cut these papers every 2 inches too, for small prints. A 4x6 Perforated sheet becomes four 2x3 prints. Turn on **2 inch cut** in **Create Template Project** on the dashboard. Update your booths first, because older versions print these templates without the cut.
- **Photo emails in the guest's language**: the email with a guest's photos now comes in the language they used on the booth, in all 15 languages. Before, it came in Bahasa Indonesia or English only. See [Email My Photos](/docs/desktop-app/session-flow/email-my-photos).
- **Card readers don't lose a payment**: when a card is approved just as the guest taps Cancel or the time runs out, the guest now gets their session. If the internet drops while the reader waits, the booth keeps waiting for the card and doesn't show a QR code to pay again. See [Take Card, Coin and Cash Payments](/docs/tutorials/connect-a-coin-or-card-reader).
- **A Stripe card reader says Card**: on a booth with a Stripe reader, the payment button now says **Card**, not QR Pay. Keep the **QR Pay** switch on in the UI Editor, because the reader uses it.
- **Coin and card boxes wait for the camera**: if the camera is disconnected, a CASH-Interface2 box stays closed and takes no money until the booth can start a session.
- **Part-paid coins are remembered**: a guest who closes the Cash popup and opens it again keeps the coins they already put in.
- **Extra prints print once**: closing the popup just as the payment goes through no longer prints the photos twice.

## 1.2.92 (28 December 2026, Mac and Windows)

Every booth:

- **Turned photos look the same on every screen**: with a template whose photo slots are turned, the screens before the print showed the photos upright, and cut differently from the print. Capture, Review, Adjust and Assign photos now show the print as it comes out. Prints themselves don't change. See [Adjust Your Photos](/docs/desktop-app/session-flow/review-and-adjust#adjust-your-photos).
- **Review shows what will print**: when a slot is tall and your camera shoots wide, **Keep this photo?** now shows the photo in the slot's shape, not the whole wide photo.
- **Moving a turned photo**: on Adjust, a photo in a turned slot now follows the guest's finger.

Events:

- **The same on events**: Photo Booth, Studio and Photographer show turned photos the way they print, in Light and Dark.

## 1.2.91 (28 December 2026, Mac and Windows)

Every booth:

- **Bahasa Indonesia everywhere**: the operator menu, the Exit popup and the Admin Panel still showed some English words on a booth set to Bahasa Indonesia. They are now translated.
- **Clearer words for your guests**: we read every guest text again in 14 languages and corrected more than 300, mostly around vouchers, promos, copies and prints.
- **Voucher messages in your booth's language**: messages such as "This voucher has expired." used to appear in English in every language.

## 1.2.90 (28 December 2026, Mac and Windows)

Every booth:

- **A language for each design**: every UI project can have its own language for guests. Pick it when you create the project, or later in the UI Editor. Words you typed yourself never change. See [One design in another language](/docs/tutorials/country-currency-language#project-language).
- **A language for one computer's staff screens**: open **Admin Panel > Language** on the booth. The other computers keep your account's language. See [Staff screens in another language](/docs/tutorials/country-currency-language#staff-language).
- **Starter templates download and print**: Classic White, Classic Black and the other templates that come with Pixture could stay on "Designs downloading" and print without their design. They now download and print normally.
- **Your real start screen in the operator menu**: the picture shows your own title, text and buttons, not only the background.
- **Whole letters on the Start button**: letters such as "g" and "p" are no longer cut off at the bottom.

## 1.2.89 (27 December 2026, Mac and Windows)

Every booth:

- **New look for your staff's screens**: the operator menu, Printer, Camera, Capture, Hardware API, Admin Panel, Color grades and pairing screens have a clearer design. The menu shows your templates, camera, printer and paper together, with problems in red. It fits wide, older and vertical monitors by itself. The screens your guests see keep your own design. Phones and tablets keep their menu. See [Operator Menu](/docs/desktop-app/admin-panel).
- **Your plan on the menu**: see your free trial or Event Pass count down, and scan a QR code to buy Pix Pro or an Event Pass on your phone. The booth turns on by itself after you pay. If all your computers are in use, you can unlink one first. See [Pix Pro on the Booth](/docs/desktop-app/licence-on-the-booth).
- **Keep one camera**: the **Always use this camera** switch replaces **Set as Default**. Switch it off to go back to auto-detect. See [Camera Settings](/docs/desktop-app/camera-setup/camera-settings).
- **Your booth in 15 languages**: choose the booth language in **Settings > Preferences**. See [Pick the booth language](/docs/tutorials/country-currency-language#step-3-pick-the-booth-language).
- **Guests choose their language**: switch on **Let guests choose** and the start screen gets a language button. The next guest starts in your booth language again. See [Let guests choose their language](/docs/tutorials/country-currency-language#let-guests-choose).
- **Letters in 15 languages for notes**: guests tap the globe key on the on-screen keyboard to write in their own language.

Events:

- **Events with their templates**: the event list shows pictures of each event's templates and start screen. See [Event Mode](/docs/desktop-app/event-mode).

## 1.2.88 (26 December 2026, Mac and Windows)

Every booth:

- **Camera settings for each photo**: the Staff page shows the ISO, shutter, aperture, lens and flash of every photo in a booth's last sessions, so your staff can see why a photo came out dark or blurry. Webcams don't report these. Older versions of the app show one set of settings for the whole session. See [Camera settings of each photo](/docs/dashboard/staff#camera-settings).
- **Cancelled start codes stop working**: when your staff cancels a sale on the Staff page, the booth no longer accepts its start code. This needs internet. Without it the booth still accepts the code, and the sale counts as paid again. See [Cancel a sale](/docs/dashboard/staff#cancel-a-sale).

## 1.2.87 (26 December 2026, Mac and Windows)

Every booth:

- **See when designs are still downloading**: the Start screen shows a small line, "Designs downloading, 2 of 3", until every template is saved on the booth. It goes away by itself, and guests can start any time. **Preflight Check** shows the same count. See [Template Selection](/docs/desktop-app/session-flow/template-selection#before-an-event-opens).
- **Missing designs keep trying**: a template that didn't download is tried again every minute, without a restart.
- **Ready or not, on the dashboard**: an event's **Computers** list shows **Designs ready** or **Downloading designs, 2 of 3** for each computer. See [Events](/docs/dashboard/events#setup).

## 1.2.86 (26 December 2026, Mac and Windows)

Every booth:

- **No more prints without the design on slow internet**: the booth now waits for a template that is still downloading, and uses a smaller copy when the full one takes too long. If it has no copy at all, it doesn't print a white photo: the Sharing screen says so and guests can tap **Try again**. A template downloaded once stays on the booth.
- **Adjust your photos in every mode**: Studio sessions show it after Assign photos, and AI sessions after the portrait. It is on in new designs. Designs your booths already use keep it off until you switch it on. See [Adjust Your Photos](/docs/desktop-app/session-flow/review-and-adjust#adjust-your-photos).
- **Live view words, small or big**: choose **Small button** or **Big words** for the text on the live view, with your own font. Studio now shows what will not print too, the same as Photo. See [UI Editor](/docs/dashboard/pix-design/ui-editor).
- **Consent question after a restart**: a booth that restarts without internet still asks guests if you may use their photos.
- **Event design from the start**: a booth that joins an event shows the event's own start screen right away, instead of a plain one for up to a minute.

Pix Pro:

- **Start screen popup**: a campaign can show a poster over the booth's start screen. You choose its size, when it shows and how it closes. See [A Poster on the Start Screen](/docs/dashboard/campaigns#a-poster-on-the-start-screen).
- **Stay in touch**: a campaign with **Lead capture** can ask for a guest's email or phone number on the Sharing screen. Guests can skip it. See [Campaigns](/docs/dashboard/campaigns).

## 1.2.85 (25 December 2026, Mac and Windows)

Every booth:

- **"Add something extra?" before the payment**: on a booth that sells products, guests can add them after they press **Pay**, or press **Skip**. They pay once for everything. The pickup code shows on the Paid screen and again on the Sharing screen. A booth with no products goes straight to the payment as before. Not for events. See [Before the payment](/docs/dashboard/products#before-the-payment).
- **Your own words on it**: change the popup's title and buttons in the UI Editor under **Popups**, like every other booth popup. See [Popups](/docs/dashboard/pix-design/ui-editor#popups).
- **Free booths start without internet**: a booth without a price now starts the session when the internet is down, also after a restart. A booth with a price still asks for payment. See [Payments Offline](/docs/desktop-app/offline-mode#payments-offline).

## 1.2.84 (24 December 2026, Mac and Windows)

Every booth:

- **Your own picture on the consent popup**: the popup that asks guests if you may use their photo shows the picture you upload under **Marketing Studio > Consent photos**. Its title stays on one line, and a design without its own popup look shows the Light popup with black buttons. See [Your own words and picture](/docs/dashboard/consent-photos#your-own-words-and-picture).
- **Live photos you sell stay locked**: when **Live Photo** has a price, **AirDrop** and **Share** on the booth send the print only. Guests get the live photo on their share page after they pay. Video takes and events are the same as before. See [Digital files](/docs/dashboard/products#digital-files).
- **Clearer Paid screen for Add-ons**: after a guest pays, one picture shows where to take the prints and another shows where to collect the products. The pickup code has its own large section. See [Merchandise](/docs/dashboard/products#merchandise).
- **Pairing says what went wrong**: after too many tries the booth says to wait 10 minutes, and without internet it says so, instead of "That code didn't work". See [Pair your first booth](/docs/getting-started/pair-your-first-booth).
- **Payment QR text outside Indonesia**: while the QR loads, the line under it says **Scan with your phone**. Booths that charge in rupiah still say **Scan with your banking app**.

## 1.2.83 (23 December 2026, Mac and Windows)

Every booth:

- **Extra prints inside Add-ons**: on a booth that sells products on its Sharing screen, Extra prints is the first item in **Add-ons**, with the guest's own print as its picture. Guests pick prints and products together and pay once. **Add-ons** now sits next to **Finish**, at the same size. Booths that sell no products keep the **Extra Prints** button as it is. See [On the booth](/docs/dashboard/products#on-the-booth).
- **Your own Add-ons button**: in the UI Editor, any button or click area on the Sharing page can open Add-ons with the **Add-ons** action. See [Sharing in the UI Editor](/docs/dashboard/pix-design/ui-editor#sharing).
- **Camera on its side, whole picture**: with **CAMERA ROTATION** at 90 or 270 and no Camera Frame ratio chosen, the live view shows the camera's whole picture with bars at the sides instead of a zoomed strip. The photo check after each shot shows the photo the way it prints. Prints and saved photos are the same as before. See [Camera Frame Ratio](/docs/desktop-app/session-flow/capture-modes#camera-frame-ratio).
- **Payment QR text for every country**: the line under a payment QR no longer names payment apps.

## 1.2.82 (23 December 2026, Mac and Windows)

Every booth:

- **Add-ons on the Sharing screen**: sell keychains, envelopes and other products right after the photos. Guests tap **Add-ons**, pay by QR or on the booth's Stripe card reader, and get a pickup code to show your staff. Choose which products sell here under **Products > Merchandise > Sell it on**. Products you already sell stay on the share page only until you tick the box. A booth with no products looks the same as before. See [Merchandise](/docs/dashboard/products#merchandise).
- **Extra prints wait for the payment**: the Sharing page's timer no longer ends the session and cancels the payment while a guest is still paying for Extra prints.
- **Card reader booths say Pay by card**: on booths with a Stripe card reader, the payment window and Extra prints now say **Pay by card** and show the amount, instead of **Preparing payment**. Extra prints at events too.

## 1.2.81 (22 December 2026, Mac and Windows)

Every booth:

- **Your own package names**: rename Single, Double and Group on **Products**, for example "Duo" or "Squad", and the booth's payment screen shows your names. A booth you don't rename keeps the names it has. See [Rename a package](/docs/dashboard/booth-pricing#rename-a-package-or-change-its-sessions).
- **Choose how many sessions a package gives**: Double can be 2 to 5 sessions and Group 3 to 10. The booth plays that many sessions, for payments on the booth, vouchers and codes sold online. Packages you don't change stay at 2 and 4.

## 1.2.80 (19 December 2026, Mac and Windows)

Every booth:

- **GIF templates on the photo page**: the booth uploads the GIF without a frame, and guests pick **Original** or one of up to 3 frames on their photo page. Add frames under **Booths > booth > Settings > GIF templates**, from Pix Design with **+ Add to booth**, or on an event's **GIF template** tab. See [GIF/Video overlay](/docs/dashboard/pix-design/filters-and-overlays#gif-templates-on-the-photo-page).

## 1.2.79 (19 December 2026, Mac and Windows)

Every booth:

- **Color grades**: pick a color grade for a booth or an event in the dashboard and every photo comes out with the same look, with the guest's Filter on top. Works with Pix Pro or an Event Pass. See [Color grades](/docs/dashboard/pix-design/color-grades).
- **Color grade in Camera Settings**: a **Color grade** card shows the grade in use and has **Edit color grade**. A test shot now shows with the grade, and **Use for Color grades** sends it to the editor.
- **Color grades on the Menu**: **Menu > Color grades** opens the editor on the booth, with this booth's own test shots and last sessions. Grain, vignette and sharpening need graphics acceleration, and the operator checklist says so when it is off.

## 1.2.78 (18 December 2026, Mac and Windows)

Every booth:

- **Cameras in the dashboard**: the dashboard shows each camera of a Multi camera booth and whether it is connected. See [Multi Camera](/docs/desktop-app/camera-setup/multi-camera).

## 1.2.77 (18 December 2026, Mac and Windows)

Every booth:

- **Canon cameras with External Flash**: with **EXTERNAL FLASH** on, the live view no longer switches back on for a split second after each photo before the photo review. Older Canon cameras, such as the EOS 700D, answered "busy" to that and the booth stopped to reconnect the camera mid-session. See [Camera Settings](/docs/desktop-app/camera-setup/camera-settings).
- **The booth recovers by itself**: after the booth reconnects a camera that stopped answering, the next time the camera stops answering it reconnects again instead of showing **Booth Temporarily Unavailable** until the app restarts. See [Camera troubleshooting](/docs/troubleshooting/camera).
- **One camera reconnect at a time**: a camera reconnect no longer starts a second one on top of it, so the camera comes back in about 20 seconds instead of dropping out again.

## 1.2.76 (18 December 2026, Mac and Windows)

Every booth:

- **Frame names off**: with **Names** turned off on the Pick a frame cards in Pix Design, the frame cards keep their size and no longer pile on top of each other. See [UI Editor](/docs/dashboard/pix-design/ui-editor).
- **Carousel follows Photo slots**: frame cards in the **Carousel** style now show empty photo slots the way you picked under **Photo slots** (numbered colours or transparent), the same as the grid.

## 1.2.75 (16 December 2026, Mac and Windows)

Every booth:

- **A new sign-in screen**: a computer that is not paired yet opens on **Pair this booth**. Type the 6-digit code from **Pair a computer** on the dashboard and tap **Pair**. **Sign in with email instead** switches to your email and password. See [Pair Your First Booth](/docs/getting-started/pair-your-first-booth).
- **A new app icon**: the computer app now uses the Pixture Photobooth icon, the same as the phone app.
- **One look for every popup**: the booth's popups, from the staff PIN and pairing code to paper, passes and payment, share one design and follow the booth's Light or Dark look. Prices show with a space, as in **Rp 35.000**.
- **Exit asks first**: **Exit app** in the operator menu and the close button on the window now ask **Leave the booth?** before the app closes.
- **Esc closes popups**: a keyboard's Esc key, or a remote clicker key that sends Esc, closes a popup that a tap outside it also closes. It never closes a payment while the guest is paying.
- **Graphics acceleration on Windows**: with **Graphics acceleration** on **Auto** (Admin Panel, **System**), a Windows PC with its own graphics card now runs with acceleration, so Beautify and the live view are smooth. A PC with built-in graphics stays without it, as before. One graphics crash no longer turns acceleration off for good: the booth tries again after 7 days or the next update.
- **Beautify without acceleration**: on a computer running without graphics acceleration, the **Beautify** button shows faded and does nothing.

Phones and tablets (with the next phone app update):

- **Dark on the business side**: Profile, Delete account, Language and the Exit question show dark, like the rest of the business side.

## 1.2.74 (16 December 2026, Mac and Windows)

Every booth:

- **Session 2 of 2**: after the first session of a Double, a Group or extra sessions, the booth shows a **Session 2 of 2** popup and waits for the guests to tap **Start**. Before, the next session started on its own, so guests who walked away left it to whoever came next. If nobody taps **Start** within 3 minutes, the booth goes back to the start screen and the unused session ends. See [Payment](/docs/desktop-app/session-flow/payment).
- **Instax Link printers (Beta)**: a Mac or Windows booth can print to a Fujifilm Instax Link printer over Bluetooth. Open the operator menu, tap **Printer Settings**, then **Find Instax printer**. Phones and tablets get it with the next phone app update. See [Printer Setup](/docs/desktop-app/printer-setup).

## 1.2.73 (15 December 2026, Mac and Windows)

Events:

- **Photographer waits for Use photo**: after each shot the booth now waits until the photographer taps **Use photo** or **Retake**. Before, the photo was kept after a few seconds and, with **Auto print** on, printed before anyone chose. See [Events](/docs/dashboard/events).

Every booth:

- **Studio waits for Use This Photo**: when the camera's own shutter takes the photos, the review no longer moves on by itself. Turn on **Auto-advance after review** in Pix Design if you want the countdown back. See [Review and Adjust](/docs/desktop-app/session-flow/review-and-adjust).
- **Portrait shots upright**: with **CAMERA ROTATION** at 0, a camera you turn by hand for portrait shots now gives upright photos on the screen, not only on the print. See [Camera Settings](/docs/desktop-app/camera-setup/camera-settings).
- **Test photo follows the camera**: the test photo in Camera Settings now shows the rotation and zoom you set.

## 1.2.72 (13 December 2026, Mac and Windows)

Events:

- **Light or Dark only**: every event shows the Light or the Dark look. An event made with an older look (Darkroom, a colour theme or its own colours) shows as Dark, or as Light when its old look was light, with its text, logo and settings kept. A booth that saved an event before the update shows it the same way. See [Event Start Screen](/docs/dashboard/event-start-screen).

Phones and iPads (with the next phone app update):

- **iPads use the Light pages**: an iPad on the Default Layout, or at a Light or Dark event, shows the pages of your UI project fitted to the way it is turned, landscape or portrait.
- **The phone Kiosk is always Light**: phones and tablets running Default Layout always use the Light look. The Darkroom choice is gone.

## 1.2.71 (13 December 2026, Mac and Windows)

Mac:

- **Intel Macs**: there is now a version for Intel Macs. Get it from **Intel Mac? Download here** on the download page. Until now the Mac download only opened on Apple Silicon Macs.

Events:

- **The frame on Keep this photo?**: on a Light or Dark event, the column next to the photo now shows the picked frame with the shots in their slots, as on Capture. Tap a photo in the frame to see it again.

## 1.2.70 (13 December 2026, Mac and Windows)

Events:

- **Pick a frame slides again**: on a Light or Dark event, a computer or a sideways tablet shows the picked frame big in the middle, with the other frames on each side. Slide with the arrows or a swipe. The frame's name shows under it.
- **The frame on Capture**: on a Light or Dark event, the column next to the live view now shows the picked frame, and each photo lands in its slot as it is taken.
- **New events use the Light design**: a new event on the Default Layout now gets a Light Default Layout, also in accounts made before Light became the default. Events you already made keep their design. An account with a computer on 1.2.55 or older keeps the Classic one.

Every booth:

- **A softer Dark**: Dark is now a charcoal grey instead of near black, on the booth and in the dashboard previews.

## 1.2.69 (12 December 2026, Mac and Windows)

Every booth:

- **Photo cards match the frame**: on the Light pages, the photo cards on Capture now take the shape of the picked frame's photo slot (for example 4:3 for a landscape slot) instead of always being upright.

Events:

- **The lock on Sharing**: on a Light or Dark event, the lock now sits in the timer chip on Sharing, as on the other pages.

Phones and iPads (with the next phone app update):

- **Phones use the Light pages**: a phone on the Default Layout, or at a Light or Dark event, shows the pages of your UI project laid out for its screen. iPads keep today's screens.
- **Full screen on iPad**: from iPadOS 26 an iPad can open apps in a window. The business side menu says when the app is not full screen. See [Lock an iPad with Single App Mode](/docs/single-app-mode).

## 1.2.68 (12 December 2026, Mac and Windows)

Events:

- **The Start screen on the Light pages**: on a Light or Dark event, the Start screen is now the Home page of the event's UI project. It still shows what you set in **Edit appearance**: background, title, date, logo, Gallery and lock. Modes, prices and payment work as before.
- **Mingle, Studio and AI on the Light pages**: these sessions now use the pages of the event's UI project, in the event's colours, logo and timers. AI still asks **Keep this photo?** first, so a retake never uses an extra AI credit.
- **Video and Slow-mo on the Light pages**: Record shows each step (Get ready, the countdown, Recording, Watch it back) with **Retake** and **Next**, in the event's language. Share plays the video and shows its QR code. A video has no print.
- Booths on 1.2.67 or older keep the event screens for these. See [Event Start Screen](/docs/dashboard/event-start-screen).

## 1.2.67 (12 December 2026, Mac and Windows)

Events:

- **Light and Dark events use the Light pages**: on a Light or Dark event, Pick a frame, Capture, Adjust, Filter, Decor and Sharing are now the pages of the event's UI project, in the event's colours, logo and timers. The free print limit and the price of extra prints work as before. The Start screen stays the event's own. Booths on 1.2.66 or older keep the event screens. See [Event Start Screen](/docs/dashboard/event-start-screen).
- **Pick a frame in 4 columns**: on a landscape screen, the frames show in 4 columns that scroll down.
- **Two strips on a 2 inch cut**: the Light event screens now show a 2x6 template on a 2 inch cut as the two strips the guest takes home.
- **Upright screens**: an upright computer runs the Light event screens in the portrait layout.
- **Decor keeps the Note time**: a **Note time** longer than 90 seconds is no longer cut to 90 seconds on Decor.

Every booth:

- **Photo slots**: empty photo slots can show as numbered colours or transparent. Pick **Photo slots** in the UI Editor or in the event's **Edit appearance**, under Colours. See [UI Editor](/docs/dashboard/pix-design/ui-editor).
- **Fast cameras keep every photo**: a very fast camera could lose a photo at capture. Fixed.
- **Promo badges show the full amount**: for example Rp 10.000, never Rp10k.

## 1.2.66 (11 December 2026, Mac and Windows)

Every booth:

- **Two strips on a 2 inch cut**: a 2x6 template on a 2 inch cut now shows as the two strips the guest takes home, on **Choose your print** and **How many?** (for example "4 strips to take home" for 2 copies). Prices and sheets printed do not change.
- **Ready for Dark events**: this version can run an event in the Dark look, from Start to Sharing. The Dark choice on the event page comes with a dashboard update. Older booths show a Dark event in Light.
- **Decor matches the event**: on a Light event, the Draw, Text and Stickers panel now follows the event's look, even when the booth's UI project is Dark.

## 1.2.65 (11 December 2026, Mac and Windows)

Every booth:

- **Staff access on a click area**: in the UI Editor, a click area on the Pay with page can be **Staff access (asks for the PIN)**. Tapping it opens the PIN pad, and only the right PIN starts a free staff session. Booths with no PIN ignore the tap. See [UI Editor](/docs/dashboard/pix-design/ui-editor).
- **Move the Staff access link anywhere**: in the UI Editor, **Move freely** turns the link under the payment cards into its own block that you can drag anywhere on the page. This works on every booth version.
- **QRIS codes from Midtrans load again**: on 1.2.64 they could stay on a grey box. This was fixed on our side the same day, so no update was needed.

Phones:

- **Event codes link the phone to your account**: a phone paired with an event's code can change events and use every event mode, like a computer. It now shows its own name (for example "iPhone 15 Pro") instead of a model code.

## 1.2.64 (11 December 2026, Mac and Windows)

Every booth:

- **Packages on How many?**: on a Light or Dark design, a booth that sells Single, Double and Group packages now lets guests pick their package on the **How many?** page, with additional sessions and the total shown before they pay. The package popup no longer opens over it. Classic designs keep the popup. The Pricing tab's preview on the dashboard shows the same page. See [Payment](/docs/desktop-app/session-flow/payment).
- **Choose the print on How many?**: in the UI Editor, **Print shown** on the How many? preview picks a 4x6 sheet, a 2x6 strip or two 2x6 strips. Automatic follows your templates. See [UI Editor](/docs/dashboard/pix-design/ui-editor).
- **Bigger QRIS codes**: QRIS codes from Midtrans now show at full size on the payment screen, the same size as other QR codes, so they are easier to scan.
- **Staff access link**: easier to tap, and in the UI Editor you can change its words, colour and size, or hide its lock. It shows only on booths with a PIN. See [UI Editor](/docs/dashboard/pix-design/ui-editor).
- **Touch to start**: on the Light Start screen you can change the circle colour, hide the circle, or pick another icon or none.
- **Rupiah and Ringgit prices take a space**: Rp 35.000 and RM 35.00, the same as the dashboard.

## 1.2.63 (10 December 2026, Mac and Windows)

Every booth:

- **New Light look**: a bright studio look for the whole session, from Start through Pick a mode, Templates, Capture, Review, Adjust and Sharing, on computers, tablets and phones. New projects start on it; projects you already have keep their look. See [UI Editor](/docs/dashboard/pix-design/ui-editor).
- **New Dark look**: the same screens in a dark style, popups and keyboard included. Pick it in the UI Editor. See [UI Editor](/docs/dashboard/pix-design/ui-editor).
- **Pay with comes first**: guests pick how to pay first, then can enter a discount code. A code is used only when the payment goes through. See [Payment](/docs/desktop-app/session-flow/payment).
- **Adjust does more**: Beautify, Filter and Decor with stickers and text on the Adjust screen. On a Mac, pinch the trackpad to resize a sticker. See [Review and Adjust](/docs/desktop-app/session-flow/review-and-adjust).
- **Your own pictures on Pay with**: replace the drawing on each payment method tile with your own picture, or reset it. See [UI Editor](/docs/dashboard/pix-design/ui-editor).
- **Your colour for the picked photo**: set the highlight colour of the selected photo on the Adjust strip.
- **Fits any screen**: Pix Design pages fill any display shape, and blocks pinned to an edge stay there.
- **Smaller fixes**: Back on Filter and Adjust, the screen stays awake in kiosk mode, prices show in your currency's usual format, and Crop line shows even when the camera box is already the photo's shape.

Events:

- **Light Sharing**: print progress, the live photo, and QR, Email and AirDrop on one screen. When the free prints run out, guests can buy more prints from the same screen. See [Sharing](/docs/desktop-app/session-flow/sharing).
- **Light screens for Photographer and Roaming** on phones and tablets.

## 1.2.62 (9 December 2026, Mac and Windows)

Events:

- **The Gallery keeps every photo of the event**: an event's **Gallery** on the booth now shows every photo taken on that booth during the event, from the first session to the last, so you can scan or print any of them again. Before, it showed only about the last 50 sessions and older photos had to be downloaded from the dashboard. Photos stay on the booth for 7 days after they are uploaded, or less when the computer is almost out of space. See [Event Start Screen](/docs/dashboard/event-start-screen).

## 1.2.61 (9 December 2026, Mac and Windows)

Every booth:

- **Check in at least once every 30 days**: a computer on Pix Pro, an Event Pass or the free trial now needs to reach Pixture at least once every 30 days. After 30 days without the internet it keeps running, with the watermark on photos and prints, until it is back online. It is never locked. Pix Pro's dates follow Pixture's clock, not the computer's own clock. See [Pix Pro on the Booth](/docs/desktop-app/licence-on-the-booth).
- **Fujifilm cameras say why a photo was refused**: when a Fujifilm camera refuses a photo, the **CAMERA LOG** now says which shutter press it refused, where the drive dial is and the camera's firmware. Live view working but every photo refused usually means the drive dial is on movie, ADV, panorama or multiple exposure: set it to **S**. See [Fujifilm Setup](/docs/desktop-app/camera-setup/fujifilm).
- **Trial times in your account's time zone**: "Trial ends at" on the booth now reads in your account's time zone, the same as the dashboard.
- **Unlink wording**: when every place on your subscription is taken, the booth now says to unlink a computer on its booth page.

On a Pix Starter computer (watermarked):

- **Video and Slow-mo clips carry the watermark**, like photos and prints. A clip that could not get the watermark is not shared, and "Keep original clip" is off.
- **Every shared file follows the watermark**: single photos, GIFs, live photos and AirDrop are shared only when soft files are on, and always with the watermark.
- **Two templates offline**: a Kiosk that drops to Pix Starter while offline keeps at most two of its saved templates.

## 1.2.53 (24 November 2026, Mac and Windows)

Every booth:

- **Cashier codes last until the end of the next local day**: a Central Cashier code now works until the end of the day after the sale in the booth's own time zone (or your account's), not until midnight UTC. In Jakarta that is up to 17 hours longer for codes sold early in the morning. The sale email and the dashboard's **Tickets** list show the last day as "Valid until". See [Queue Line](/docs/guides/queue-line).

## 1.2.52 (24 November 2026, Mac and Windows)

Every booth:

- **Extra prints show up sooner on Windows**: the button to buy extra prints on the Share screen now appears as soon as the print reaches the printer, instead of up to about 40 seconds later. If the printer then gets stuck, the button goes away again and an unpaid extra prints payment is cancelled. Mac booths already worked this way. See [Sharing](/docs/desktop-app/session-flow/sharing).

## 1.2.51 (24 November 2026, Mac and Windows)

Every booth:

- **Print again keeps the cut**: a reprint from **Admin Panel** › **Print history** (and from an event's Gallery) is cut like the original print, including templates tagged **2 inch cut**, and comes out as one sheet instead of **Copies per session** sheets. See [Set Up a Printer](/docs/tutorials/set-up-a-printer).
- **Email my photos says when an email can't be sent**: if Pixture refuses the email (the day's 500 emails or the session's 3 addresses are used up), the customer sees "We couldn't send that email. Try again or scan the QR." with **Try again**, instead of "Sent to". See [Let Customers Email Their Photos](/docs/tutorials/email-my-photos).
- **Free booths stay free offline**: a booth whose sessions are free no longer shows the Payment screen when its internet drops.
- **Camera status reaches the dashboard at once**: when the camera is unplugged, fails or comes back, the booth tells Pixture within seconds, so **Health** never shows a camera as ready while the booth says Camera Disconnected.

## 1.2.50 (24 November 2026, Mac and Windows)

Every booth:

- **Click areas that start one mode**: on the Home page of a design in the UI Editor, a click area can now start one mode, with the action **Start Photo**, **Start Studio**, **Start Notes** or **Start AI**. When AI can't run (no styles or no AI credits), a **Start AI** area shows "AI photos are not available right now." instead of doing nothing. An area for a mode the design no longer offers starts a normal session. See [UI Editor](/docs/dashboard/pix-design/ui-editor).

Events:

- **Templates start without the slideshow by default**: with **Start shows** set to **Templates**, the start screen now shows the round mode buttons, the same as **Mode buttons**. Turn on **Template slideshow** to show the templates and one Start button again. See [Event Start Screen](/docs/dashboard/event-start-screen).
- **One mode, one Start**: an event on the Darkroom look with only one mode shows the mode's name, the event title and date, and one Start button, instead of a single round mode button.

## 1.2.49 (22 November 2026, Mac and Windows)

Every booth:

- **Button keys**: set your own keys for **Capture**, **Retake** and **Keep** once, and a USB button box, clicker or foot switch works them on the Capture screen of every booth on your account. A held button fires once, and a key set here never triggers a menu shortcut such as full screen. Computers only, not phones or tablets. See [Button keys](/docs/dashboard/pix-design/button-keys).

## 1.2.48 (22 November 2026, Mac and Windows)

Every booth and events:

- **Move drawing**: a new tool with four arrows on the note screen. Drag anywhere on the note to slide the whole drawing, pens and texts together. It can't be pushed off the note.
- **Turn text**: tap a text with the Text tool, then drag the round handle under it to turn it. Close to level or upright, it snaps straight. The print matches the screen. See [Run a Notes Session](/docs/tutorials/notes-session).

## 1.2.47 (21 November 2026, Mac and Windows)

Every booth and events:

- **Filter's Next works once**: tapping Next on the Filter screen many times while the filter was being applied could later jump the booth to the Share screen, even during the next customer's payment. Now only the first tap counts, and the booth only moves on while it is still on Filter. This also covers the event Looks screen.
- **Filter shows it is working**: while Next applies the filter, the screen dims and shows a spinner, so customers stop tapping. A customer who leaves while the filter is applied no longer leaves their photos in the next session. See [Filters](/docs/desktop-app/session-flow/filters).

## 1.2.46 (21 November 2026, Mac and Windows)

Every booth and events:

- **Printed notes really print**: with **Notes button, printed** and a note design (the event's Note template or a booth's Notes template), the booth now prints the note picture instead of the plain photo strip. Before, the note only reached the soft file. A reprint from the Share screen or the event Gallery prints the note too.
- **After Photo, printed**: a new Note booth choice for booth designs and events. There is no Notes button on the start screen; after Photo (or Studio on a booth), customers and guests write a note and the print has it. See [Run a Notes Session](/docs/tutorials/notes-session).

## 1.2.45 (21 November 2026, Mac and Windows)

Every booth:

- **Notes like events**: a booth's design in the UI Editor now has the **Note booth** choice, as events do. Pick **After Photo, not printed** to add the note after Photo or Studio with no Notes button, or **Notes button, not printed** for notes that never print and go to the soft file only.
- **Notes template**: turn on **Notes template** for a template in the Template Editor and assign it to the booth, and the note is written on it as a separate picture. It is never offered as a photo layout. See [Run a Notes Session](/docs/tutorials/notes-session).

Every booth and events:

- **Done says Skip**: on the note screen, Done reads **Skip** until something is drawn or typed, because the session goes on without a note.

## 1.2.44 (18 November 2026, Mac and Windows)

Events:

- **A new default look, Darkroom**: a warm gradient, prints on cream paper, new fonts and a big number countdown. An event you never styled shows it on its own. With your Brand set up, a dark Brand gets a soft gradient from your Brand colour instead. See [Event Start Screen](/docs/dashboard/event-start-screen#the-default-look).
- **One design for every event**: every event runs the new guest screens, from start to share, styled by your **Edit appearance** settings.
- **Start shows** (**Edit appearance** › **Modes**): **Mode buttons** (the default) or **Templates**, where guests see the event's templates before they start. **Button style** (**Illustration**, **Mono** or **Icon**) and **Button names** work on both.
- New **Gradient** background, from a **Top** colour into a **Bottom** colour, next to **Photo or video**, **Colour** and **Live view**. A booth on 1.2.43 or older shows the bottom colour.
- **The lock sits in the timer** during a session. Change it in **Edit appearance** › **Gallery & lock**: **During a session** is **In the timer** or **In its corner**, and the timer goes **Top right** or **Top centre**.
- Studio at an event: tap the **x** on a photo to delete it and shoot again. The photo row scrolls when there are more photos than fit. There is no start over button any more.

Every booth:

- A full-screen flash on every shot, and the photo flies to its slot at once.
- Empty photo slots are coloured and numbered, as on the dashboard.
- Studio: the same photo can fill more than one slot.
- **Paper counter**: for printers that never say how much paper is left. Tap **New roll** in the operator menu, pick the roll size or type your own, and the booth counts down every print. You can also press **New roll loaded** on the dashboard's **Health** page. See [Printer Setup](/docs/desktop-app/printer-setup#paper-counter).

## 1.2.43 (16 November 2026, Mac and Windows)

- **2-inch cut per template**: a template with the Media Type **2 inch cut (4R)** now comes out as two 2x6 strips by itself, with no printer setting to change. It works on the DNP DS620 and DS-RX1 (Windows and Mac) and the Kodak 305 (Windows). Other templates keep printing whole, and the printer's own setting is the same after the print as before. See [Creating Templates](/docs/dashboard/pix-design/creating-templates).

## 1.2.42 (16 November 2026, Mac and Windows)

- **Fujifilm**: an older body such as the X-S10 that refused every photo with "Fujifilm capture failed (4104)" now takes the shot. The booth hands control of the camera to the computer and tries again. If a Fujifilm still refuses a photo, the **CAMERA LOG** on the Camera Settings page says why. See [Fujifilm Setup](/docs/desktop-app/camera-setup/fujifilm#troubleshooting).

## 1.2.41 (16 November 2026, Mac and Windows)

- **Multi camera**: one booth with two or more cameras, and the customer picks the camera before every photo. Switch it on per booth on the dashboard (**Booths** › the booth › **Settings** › **Multi camera**), then match each camera in the booth's **Camera Settings**. Kiosk booths on Pix Pro. See [Multi Camera](/docs/desktop-app/camera-setup/multi-camera).
- The dashboard's **Health** page now shows what the printer is really doing: out of paper, paper jam, cover open, off, paused or in error, or that the last print failed. Each one also sends you an alert. **Admin** › **Printer** on the booth shows the same.
- On a Mac booth with DNP's own printer driver, **Health** shows the prints left on the loaded roll. It updates after each print.
- A printer check that hangs twice in a row is reported, instead of reading as healthy.
- Event sessions: the live view now shows exactly the part of the camera picture the print keeps, on screens shaped differently from the photo slot.

## 1.2.40 (15 November 2026, Mac and Windows)

AI sessions, for accounts in the Pix AI beta:

- The booth checks there are AI credits before an AI session starts, before any payment or photo. With none, the AI option is hidden and the guest reads "AI photos are not available right now."
- When an AI picture fails, the booth first tries again by itself. If it still fails, the guest can pick another preset once, take another photo when the AI refused the photo, or use their own photo. One picture is never paid for twice.
- A paid AI session that ends on the guest's own photo is marked **AI failed** on the dashboard's **Transactions** page, with the reason, so you can see who may need a refund.
- Before the photo is sent, the guest sees: "Your photo is sent to our AI partner to create this picture." See the [Privacy Policy](https://pixture.io/Public/Privacy).
- A Pix Design project in AI mode counts as an AI session at Capture and Share.

## 1.2.39 (15 November 2026, Mac and Windows)

- **Notes** sessions can now type on the note, not only draw. The customer taps **Aa**, taps the note and types on the booth's on-screen keyboard, then picks a font, colour and size. A text can be dragged, edited and removed. See [Session Flow](/docs/desktop-app/session-flow/overview).
- You choose the fonts customers can type with, and can upload your own: in the UI Editor's **Note Palette** block (**Text fonts**), or on an event's **Notes** tab. Without a choice the booth offers Caveat, Inter, Pacifico and Bebas Neue. See [UI Editor](/docs/dashboard/pix-design/ui-editor#text-fonts) and [Events](/docs/dashboard/events#decor).

## 1.2.38 (8 November 2026, Mac and Windows)

- **Max prints per session** for an event now goes up to 99 (it was 10). Set it on the event page: **Output** › **Change** › **Max prints per session**. Booths on 1.2.37 or older still stop at 10.

## 1.2.37 (7 November 2026, Mac and Windows)

- Canon: new **EXTERNAL FLASH** switch in **Camera Settings** › **CAPTURE**. Canon DSLRs such as the EOS 600D do not fire a non-Canon flash or a wireless trigger during live view, which the booth uses. With the switch on, the booth pauses live view for each photo so the flash fires. See [Lighting & Flash](/docs/desktop-app/camera-setup/lighting-and-flash).
- Canon: the **Camera Settings** menus (ISO, aperture, shutter speed and the rest) list only the values the camera allows, and follow the mode dial and the lens. They used to show Canon's whole list.
- New **Queue Line**: customers take a number on their phone and a screen calls them to the booth. Every booth in the Multi-Booth group needs 1.2.37 or newer. See [Queue Line](/docs/guides/queue-line).

## 1.2.36 (7 November 2026, Mac and Windows)

- The **Print** button on the Share screen appears right away. On some Windows computers it took up to 10 seconds, while the app waited for a slow printer list.

## 1.2.35 (6 November 2026, Mac and Windows)

- The sign-in screen no longer offers **Try it without an account**. Every booth runs on a Pixture account; a computer that was running without one asks you to sign in at its next start.
- Tapping **Retake** after the session time is up shows "Time's up. No more retakes." instead of doing nothing.
- The strip and live photo on the Sharing screen fill their box edge to edge, with no rounded corners.
- On weak Wi-Fi, **Start** no longer waits up to 4 seconds for a layout check the booth made in the last two minutes.
- The filter screen opens and responds more smoothly: filter previews are prepared in the background.

## 1.2.34 (5 November 2026)

- On a portrait event start screen, the mode buttons sit two per row with every row centred. A single mode no longer sits off to the left. See [Event Start Screen](/docs/dashboard/event-start-screen).

## 1.2.33 (5 November 2026)

- Email and text fields on the booth share one full touch keyboard, with capitals, numbers and every symbol. Email fields keep **@** and **.com** on the letters page.
- The PIN pad also takes a physical keyboard: the number keys or the numpad, Backspace, Enter to check and Escape to cancel.

## 1.2.32 (5 November 2026)

- New **Photo review** setting for events, under **Timer** in the start screen editor: how long each photo stays on screen with Retake and Next before the booth moves on. 10 seconds by default. See [Event Start Screen](/docs/dashboard/event-start-screen).

## 1.2.31 (5 November 2026, Mac and Windows)

- New **Email my photos**: Pix Pro booths show an **Email** button on the sharing screens, so people send their photos to themselves. See [Email My Photos](/docs/desktop-app/session-flow/email-my-photos).

## 1.2.30 (5 November 2026, Mac and Windows)

- Promos from **Marketing Studio** › **Promo** reach the booth. Discounted packages show a badge, the old price struck through and a countdown to the end of the promo. See [Marketing Studio](/docs/dashboard/marketing-studio).
- A promo that ends while a customer is choosing is never charged at the old price: the booth goes back to the packages with "That promo just ended."
- Promo codes typed in the voucher box apply to the chosen package. The start screen can show a promo line, and Pay 1 get 1 promos offer the free extra session.

## 1.2.29 (4 November 2026, Mac and Windows)

- New **Photographer** mode, which replaces Roaming. A photographer shoots each group, and every group gets its print and QR. See [Photographer](/docs/dashboard/events#photographer).
- New **Mingle** mode: carry the booth to your guests. It runs the Photo session on a computer you carry around. See [Mingle](/docs/dashboard/events#mingle).
- A Kiosk computer gets its own video and slow-mo settings (clip length and so on) back after leaving an event.

## 1.2.28 (4 November 2026, Mac and Windows)

- A computer used for both Kiosk and Event no longer keeps the event's GIF, video or slow-mo overlay in Kiosk sessions after leaving the event. It was applied even after the GIF template was deleted. A computer that already had a leftover overlay clears it on its next check-in.

## 1.2.27 (2 November 2026)

- A Sony on a Mac no longer makes the booth restart the camera after most Studio shots. The booth now treats the live view as frozen only when the picture stays the same for 5 seconds, which a Sony saving a photo never reaches.

## 1.2.26 (2 November 2026)

- A camera restart in the middle of a Studio session no longer deletes the live photo frames of the shots already taken, so the session keeps its live photo.

## 1.2.25 (31 October 2026, Mac)

- On a Mac, **MEDIA SIZE** in **Printer Settings** lists the printer driver's own paper names with their sizes, and marks 4x6" (10x15 cm) as **4R**. Some printers, such as the Epson L8050, showed no 4R before. See [Printer Setup](/docs/desktop-app/printer-setup).
- Windows stays on 1.2.24; nothing changed there.

## 1.2.24 (31 October 2026, Mac and Windows)

- New event **Steps**: the start screen editor can turn off **Adjust your photos**, **Choose a filter** or **Retake** for quicker Photo and Notes sessions. See [Event Start Screen](/docs/dashboard/event-start-screen#steps).

## 1.2.23 (30 October 2026, Mac and Windows)

- When a template uses one photo in more than one slot, the strip on the booth shows each copy with its photo, as on the print.
- The sign-in screen says why a sign-in failed instead of "HTTP 401:".

## 1.2.22 (29 October 2026, Mac)

- New **2-INCH CUT** switch in the booth's **Printer Settings** for DNP printers on a Mac, so a 2-inch cut template is cut into two strips. See [Printer Setup](/docs/desktop-app/printer-setup) and [Printer troubleshooting](/docs/troubleshooting/printer).
- A Mac-only release. Windows stays on 1.2.21.

## 1.2.21 (29 October 2026, Mac and Windows)

- With **Payment on this booth** off, the booth skips the Payment screen, whatever payment methods its UI project's Payment page has. Before, a Payment page with the **Voucher** method on still asked for a code. See [Booth Pricing](/docs/dashboard/booth-pricing).
- Windows booths move up from 1.2.17 and also get Newspaper mode and the corner padlock from 1.2.19.

## 1.2.20 (29 October 2026, Mac)

- Fujifilm and Nikon cameras are detected on a Mac. Since their support arrived in 1.1.123, a Mac did not find them. See [Fujifilm](/docs/desktop-app/camera-setup/fujifilm) and [Nikon Z](/docs/desktop-app/camera-setup/nikon-z).
- Windows stays on 1.2.17.

## 1.2.19 (28 October 2026, Mac)

- New **Newspaper** mode: customers see themselves live in a newspaper page on the Start screen, swipe between newspapers, pay, then fill the page shot by shot. It uses templates whose **Media Type** is **Newspaper**. See [UI Editor](/docs/dashboard/pix-design/ui-editor).
- Every Pix Design page, Start included, shows the faint corner padlock: double-tap the corner to open the operator menu, then type the PIN if your account has one. It replaces the round lock button; event screens keep their own lock button.
- A Sony such as the A7 IV connects on a Mac. macOS kept hold of the camera, so the connection failed after a few seconds.
- Windows stays on 1.2.17; these changes reach Windows in 1.2.21.

## 1.2.18 (27 October 2026, Mac)

- Cameras work again on Macs running macOS 13 to 15. Since late September the app's camera helper failed to start on those versions, so no camera (Canon, Sony, Nikon, Fujifilm or webcam) could connect, and the booth showed `BRIDGE_NOT_CONNECTED`. Download the update from [pixture.io/download](https://pixture.io/download).
- Windows stays on 1.2.17; this fix only affects Macs.

## 1.2.17 (26 October 2026, Windows)

- Fixes "Camera Disconnected" on Windows booths where the camera helper could not unpack its files. Install it from [pixture.io/download](https://pixture.io/download); the booth stays paired.

## 1.2.16 (24 October 2026, Mac and Windows)

- The start-up screen no longer hangs on "Restoring cached data" when the venue's internet stalls while the booth downloads new template art. It gives up after 30 seconds and loads the art when it is needed.

## 1.2.15 (23 October 2026)

- **Start Booth** moves to the corner of the operator menu's top bar, and **Exit** to the bottom of the settings column.
- **Launch event** goes straight to the start screen when Pix Pro or an Event Pass is already running on the computer.
- **Back to events** always returns to the event list in one tap.

## 1.2.14 (23 October 2026)

- New operator menu: a top bar with the Internet, API and Uploads status and the plan badge, a card that checks the camera, printer, price, payments, storage and clock before you start, with start screen and template previews, and the settings buttons in a column on the right. See [Operator Menu](/docs/desktop-app/admin-panel).

## 1.2.13 (23 October 2026, Mac and Windows)

- Video mode records the guest's voice through the computer's default microphone. A Mac asks for microphone access once. 360/Slow-mo stays music only, and a computer without a microphone makes a silent video as before. See [Event Video Modes](/docs/desktop-app/event-video-modes).

## 1.2.12 (23 October 2026, Mac and Windows)

- Event Video and 360/Slow-mo sessions end on the event Share screen, with the video playing beside **Scan QR**.
- An event can have a list of video overlays: each guest gets the next one in turn. Still and moving overlays both work, and if an overlay cannot be laid over the clip, the guest still gets the video without it. See [Event Video Modes](/docs/desktop-app/event-video-modes).

## 1.2.11 (23 October 2026, Mac and Windows)

- A fresh install on a Mac goes full screen after pairing, without a restart.
- **Exit** and **Logout** never end an event, and the booth no longer asks "Is the event over?". An event ends by its dates or from the dashboard.

## 1.2.10 (22 October 2026, Mac and Windows)

- The sign-in and pairing screens open in a normal window you can move and close. The booth goes full screen once it is paired, and back to a window after a logout.

## 1.2.9 (21 October 2026, Mac and Windows)

- **Event mode**: an event computer stays signed in between events and opens on the list of your events. Pick one and click **Launch event**; **Start Booth** in the operator menu puts Pix Pro or an Event Pass on the computer. Email sign-in can also put a computer in Event mode, and an archived event sends the computer back to its list. See [Event Mode](/docs/desktop-app/event-mode).
- Payment method tiles follow your Brand colour.
- Text and icons over a photo or live view background stay light and readable, whatever the screen's background colour.
- Dashboard links in the app open in the computer's browser.

## 1.2.8 (17 October 2026, Mac and Windows)

- Accounts in the Pix AI beta whose UI project has no AI page no longer get a blank page after the photos.

## 1.2.7 (17 October 2026, Mac and Windows)

- Pix AI comes back by itself after the booth restarts. Available to beta accounts.

## 1.2.6 (17 October 2026, Mac and Windows)

- An event's settings are kept through a restart, even without internet.
- Notes at events: the guest writes on the event's note template, which shows their latest photo. The note is saved as its own file, so the photo strip and live photo stay clean.
- **Adjust your photos**: after the last shot, Photo and Notes sessions can show every photo at once to move, zoom and swap them. See [Review and Adjust](/docs/desktop-app/session-flow/review-and-adjust).

## 1.2.5 (17 October 2026, Mac and Windows)

- Payment method pictures fill their tiles.
- Category buttons animate and can be centred.
- The **Share buttons** block can show the QR code right on the screen.

## 1.2.4 (17 October 2026, Mac and Windows)

- **Several modes on one booth.** A UI project can offer Photo, Studio and Notes side by side: the Start screen gets **Mode buttons** and each session follows the mode the customer taps. Each mode can have its own price under **Price per mode** on the booth's Pricing tab. See [UI Editor](/docs/dashboard/pix-design/ui-editor) and [Booth Pricing](/docs/dashboard/booth-pricing).
- New **Payment methods** block, one tile per method, hidden when a method is not available. The **Cash** tile opens "Insert cash" and says how many coins or notes to put in when the booth knows their value.
- New **Share buttons** block with **Scan QR**, **AirDrop** on a Mac and **Print**. Print asks for payment first when extra prints have a price, and reads **Extra print** when the screen already prints by itself. There are no free extra prints unless you set some.
- Pix Design pages move like the event screens. Timers show as a clock pill whose last seconds turn red, and the Start screen shows the lock button in the corner and at the opacity set in Pix Design.
- Template cards scroll in the same carousel as the event's Pick a layout screen.
- One Review design for events and Pix Design: **Next** shows the time left, such as "Next (8s)". On Review, customers drag a photo to move it, pinch to zoom, and **Mirror** flips every photo of the session.

## 1.2.3 (16 October 2026)

- Unlinking a computer on the dashboard signs the booth out at its next idle moment on the start screen, never in the middle of a session.
- Mac booths can send the photos to a guest's iPhone with AirDrop from the event Share screen.
- With no menu PIN, the event lock button opens the operator menu on a double tap instead of a press and hold.
- Event screens fill any screen shape with no bars, and Capture is a full-screen live view with icon-only Retake and Mirror.
- The event filter screen shows the print with the filters in one row under it, and is skipped when the Pix Design Filter page is off.

## 1.2.2 (15 October 2026, Mac and Windows)

- Each event mode can have its own price. See [Events](/docs/dashboard/events).
- **AI** joins the event modes for accounts in the Pix AI beta: the guest picks a style, takes one photo and gets an AI portrait in the event's layout. See [Pix AI](/docs/dashboard/pix-design/pix-ai).
- Event sessions get a **Choose a filter** screen with **Next**, a review of each shot beside the strip so far, and a Share screen that shows the print and the live photo.
- The event payment popup is redesigned, with a **QR payment** tab (QRIS payment on rupiah booths) and a small **Staff access** link.
- On event Capture, the live view shows only the photo's crop, darkened under **TAP TO START**. One countdown ring runs, and each shot flies into its place in the tray.

## 1.2.1 (15 October 2026, Mac and Windows)

- New **Show a Print button on Share** setting for events, on by default. Off, guests only get the auto print. When the limit is reached the button reads "No prints left".
- More event start screen design: subtitle, title and date lines with their own size, colour and show switch, three new fonts, a free logo position, a hint line switch and background blur. See [Event Start Screen](/docs/dashboard/event-start-screen).
- The event lock button always shows on the start screen, with an opacity setting. With no menu PIN it opens the operator menu after a 1.5-second hold.
- Events can set the **Session time** and the **Note time**. The session clock shows on Capture, and a strip cut short by the time repeats the photos already taken.
- Events choose how Notes prints: the print with the note, soft files only, or the strip without the note.
- Event modes are named **Photo**, **Notes** and **360/Slow-mo**.
- New **Roaming** mode (now [Photographer](/docs/dashboard/events#photographer)): a photographer shoots, and each photo is its own session, with **Retake** or **Use photo** before it is saved.
- On or after an event's last day, an event computer asks "Is the event over?" before it exits or logs out. (Removed in 1.2.11.)

## 1.2.0 (10 October 2026, Mac and Windows)

- New event **start screen**: guests pick a mode (Photo, Video, 360/Slow-mo, Studio or Notes) from round buttons on a screen you design on the event page. Events created before it keep working as they are. See [Event Start Screen](/docs/dashboard/event-start-screen).
- Event sessions run on the Pixture event screens in your colours: Pick a layout, Capture with a countdown ring and a tray of shots, a look and filter screen, Write a note and Share.
- Share prints one sheet by itself and keeps to the event's prints per session. A **Gallery** button reopens this booth's event sessions to scan or print again.
- When the event takes payment, guests pay in a popup after tapping a mode. Staff can start a free staff session with the menu PIN (4 to 8 digits); the PIN pad locks for 60 seconds after 5 wrong tries.

## 1.1.132 (9 October 2026, Mac and Windows)

- Codes from the online session shop grant the package the customer bought (Double, Group or extra sessions) again. Since 1.1.101 they granted one Single session. See [Sell Sessions Online](/docs/tutorials/sell-sessions-online).
- On a touchscreen, only the booth's own keypad opens; the system keyboard no longer pops up as well.

## 1.1.131 (9 October 2026, Mac and Windows)

- The app is now called **Pixture Photobooth** (it was Pix), on the Mac, in the Windows shortcuts and in the operator menu's version line. It updates in place and keeps the booth's sign-in, pairing, settings and waiting uploads. Window titles keep their "Pix" names, so cash systems set up with them keep working. See [Installation](/docs/desktop-app/installation).

## 1.1.130 (8 October 2026)

- Behind-the-scenes fixes and stability work.

## 1.1.129 (8 October 2026)

- A computer just paired to an event no longer shows "Device limit reached, please call the operator" over its "Use an Event Pass for today?" screen.

## 1.1.128 (7 October 2026)

- New drawing screen for Notes sessions: customers draw on their photos with a pen, marker, pencil or highlighter, a colour wheel, swatches and a size slider, with erase, undo and redo. The drawing goes on the print, the share and the live photo. See [UI Editor](/docs/dashboard/pix-design/ui-editor).

## 1.1.127 (4 October 2026, Mac and Windows)

- On an event computer without Pix Pro or an Event Pass, the start screen asks "Use an Event Pass for today?" with **Use Event Pass**, **Use Pix Pro** when one is free, or a QR code to **Buy Event Passes** on your phone. See [Pix Pro on the Booth](/docs/desktop-app/licence-on-the-booth).
- New **Pair with a code** in the operator menu moves a running computer to another booth or event without logging out, so its Pix Pro moves with it.

## 1.1.126 (3 October 2026)

- A tap beside the payment QR no longer cancels the payment. Customers steadying their phone to scan had cancelled payments that their bank still completed. While a QR is showing, only the corner X closes it.

## 1.1.125 (29 September 2026)

- Behind-the-scenes fixes and stability work.

## 1.1.124 (29 September 2026)

- Camera settings are saved as soon as the camera confirms a change. A quick **Save** could store the old value, so settings seemed to shift after a session.

## 1.1.123 (28 September 2026)

- Support for Sony Alpha, Nikon Z and Fujifilm X and GFX cameras. See [Supported Cameras](/docs/reference/supported-cameras).

## 1.1.122 (27 September 2026)

- Behind-the-scenes fixes and stability work.

## 1.1.121 (26 September 2026)

- Filtered live photos no longer swap red and blue.
- Lighter on low-end PCs: live view, hand gestures, filters and video encoding use less of the computer, with the same output quality.
- Live photo clips keep their full length when the camera is late or a dialog covers the window.
- New **Graphics acceleration** setting in **Admin Panel** › **System**: Auto, On or Off. Auto keeps it off on Windows and on on Mac; if the graphics card crashes, the app turns it off by itself.
- The Admin Panel's uploads list shows one status per session (Uploaded, Uploading, Waiting or Failed) with a date filter, next to a tidier print history.

## 1.1.120 (26 September 2026)

- The line under the payment QR follows the booth's currency, naming QRIS, QR Ph, PromptPay or PayNow, or "Scan with your phone camera to pay" for a card checkout link.

## 1.1.119 (26 September 2026)

- New **Mirror live view** switch in **Camera Settings**. It is the same switch as Pix Design's Capture setting, so every booth on the UI project follows it.

## 1.1.118 (25 September 2026)

- Overlapping photo slots are drawn in the order set in the template editor with **Bring to front** and **Send to back**.
- A booth priced at 0 shows the Payment screen when its Voucher payment method is on, so customers enter a code. (Changed in 1.2.21: with payment off, the booth skips Payment.)

## 1.1.117 (23 September 2026)

- The QR block's code fills the block, as the editor draws it, instead of sitting small with a wide margin.

## 1.1.116 (23 September 2026)

- Live photos no longer show black bars when the Live View block uses a Camera Frame ratio.
- On a screen shaped differently from the design, the bands beside a background picture continue its edge, with no seam or hairline.

## 1.1.115 (22 September 2026)

- Apple Silicon Macs run live photos, filters and GIFs natively again. The app now bundles its own arm64 video tools, so Rosetta is no longer needed. Encoding had failed on Apple Silicon without Rosetta since 1.1.111.
- The live photo tile on the Sharing screen stops waiting if encoding fails, instead of spinning.

## 1.1.114 (21 September 2026)

- New **Preview Cards** block for the Capture screen in Pix Design: one square card per template slot, numbered while empty, filled as each shot lands, with the current slot ringed. The row scrolls when a template has many slots.

## 1.1.113 (21 September 2026)

- Live photos compose and encode much faster on the Sharing screen. They had taken 30 to 60 seconds.

## 1.1.112 (21 September 2026)

- The event's GIF overlay is now drawn on session GIFs.
- Tap-to-start works on the first launch after installing.

## 1.1.111 (20 September 2026)

- Bad venue internet no longer loses photos. Network failures retry on a short schedule (up to every 5 minutes) and never count toward the upload give-up limit.
- AI generation runs as a job and the booth checks on it for up to 5 minutes, so a slow generation no longer times out. Available to beta accounts.

## 1.1.110 (19 September 2026)

- **AI portrait pickup**: a guest who bought an AI portrait print on their phone gets a 7-character pickup code. Typed into the voucher box on the Payment screen, the booth prints the portrait, shows "Printing your portrait. Take it from the tray." and returns to the start screen. Available to beta accounts.

## 1.1.109 (15 September 2026)

- Before skipping the Payment screen for a free session, the booth confirms the price with a fresh check (up to 1.5 seconds), so a booth that was just switched to paid does not give away a session.

## 1.1.107 and 1.1.108 (15 September 2026)

- Stills from a vertically mounted Canon are no longer sideways.
- The crop guide follows the actual camera frame for portrait-mounted cameras.

## 1.1.106 (14 September 2026)

- Every ISO currency displays the way the dashboard shows it, for example MX$150.50 or KWD 1.250. Needed for booths priced in a currency other than rupiah or dollars.
- The tax label follows the currency (IVA for MXN and CLP).
- Coin payments settle correctly on currencies with fractional units.

## 1.1.105 (10 September 2026)

- When Pix Pro, an Event Pass or the free trial ends on a computer, the popup names what ended and offers **Manage devices**, a QR code to your Licenses page on pixture.io. Guests see "Please call the operator."

## 1.1.104 (9 September 2026)

- **Pix Pro per computer.** Pix Starter accounts run watermarked with printing on. On a Pix Pro account, a computer beyond the devices you own is blocked: it refuses to start sessions and shows a notice.
- New **Use a pass on this device** button and a licence badge in the operator menu. The start screen only informs; actions sit behind the PIN.
- Notices on the idle screen 60 and 15 minutes before an Event Pass or trial ends, and a banner when a payment fails.
- Output never downgrades in the middle of a session. If the computer is offline when Pix Pro ends, it turns watermarked rather than blocked.
- **Try it without an account** on the login screen runs the booth with built-in frames and screens, watermarked, without cloud sharing.

## 1.1.103 (5 September 2026)

- The operator menu shows a banner when the computer's clock is more than 2 minutes off, since a wrong clock breaks payments and licence checks.

## 1.1.102 (5 September 2026)

- **Multi-Booth group codes**: 8-character codes bought at a central cashier work at any booth in the group. The voucher box accepts 6 to 8 characters, and Central Cashier booths open the Payment screen straight on the code step.
- Event video mode reaches the booth, with the event's intro, outro and soundtrack added to the guest's video, portrait recording, the overlay designed in the dashboard, and a **Keep original clip** option that saves the untouched recording next to the app's videos.
- Template cards on the booth use the thumbnail rendered by Pix Design.

## 1.1.101 (28 August 2026)

- Vouchers bought in the online session shop carry the package (Single, Double, Group and additional sessions) in a 7-character code. Older 6-character codes still work and grant one Single session.

## 1.1.100 (28 August 2026)

- New **CAMERA ROTATION** setting (0, 90, 180 or 270) under Camera Settings for cameras mounted sideways or upside down.
- Studio mode: every shot from the pool is shared as a single, and pool shots get live photos.

## 1.1.99 (28 August 2026)

- Studio mode: **Done** appears only once the template's minimum number of shots is reached, and the last-shot card opens a session gallery where a shot can be removed.
- The built-in buttons on the Review screen size to their blocks, and the Retake button and photo counter can be switched off in Pix Design.

## 1.1.98 (28 August 2026)

- **Studio mode.** The guest takes free shots, then assigns them to the template's slots on the Assign photos screen. The shoot ends on time, on a shot count or when the guest taps Done, with a cap of 40 shots. Each shot gets a Next or Retake review.
- A remote shutter (clicker, foot switch or F13 key) takes the shot in Studio mode.

## 1.1.97 (27 August 2026)

- The package picker on the payment screen now uses its full width, so booths with a single package no longer get a cramped "Additional sessions" row.

## 1.1.96 (27 August 2026)

- **Print format**: the payment screen shows the number of pieces guests take home when Booth Pricing is set to 2 inch cut or triple strip. What is printed does not change.
- The total line on the payment screen now counts prints correctly for multi-session purchases.

## 1.1.95 (25 August 2026)

- **Tax and fees** from Booth Pricing are shown on the payment screen as separate lines, with the subtotal sent to the payment gateway.
- The QR payment popup can be branded from the UI Editor, and the print mockup follows the print format, up to 12 prints.
- Operator settings pages use a consistent slider control.

## 1.1.94 (24 August 2026)

- Live photos are ready in about a second on the Sharing screen instead of about eight.
- Live Photos now carry the guest's chosen filter, as the composite and GIF already did.
- Live Photos match the mirror orientation of the prints on webcam booths.
- Template cards on the booth draw the card shadow set in Pix Design.

## Earlier

Older versions are listed in the dashboard's Health page per booth. If a booth is more than a few versions behind, leave it on the start screen with internet for a few minutes and it will update itself.
