---
sidebar_position: 11
title: Let Customers Design Their Own Frame (Frame Lab)
description: Switch on Frame Lab in Pix Design, set perforated paper, share the customer link, and follow a customer from picking a template and stickers on their phone to paying, receiving a voucher and using it at the booth.
tags: [tutorials, frame-lab, pix-design, vouchers]
---

# Let Customers Design Their Own Frame (Frame Lab)

In this tutorial you will switch on Frame Lab for a booth, set its price, share the customer link, and follow a customer all the way from designing a frame on their phone to paying, receiving a voucher code and using it at the booth. Allow about 20 minutes. Frame Lab needs Pix Pro or an Event Pass on the booth computer.

Frame Lab is a page customers open on their phone. They build a frame in a small studio (layout, background, stickers, text and drawing) or upload a print-ready PNG, pay for it, and get a single-use voucher code. At the booth they type the code on the Payment screen, the booth loads their frame as the only template, and the session prints and shares on their own design.

## When to Use It

- **A self-service booth near schools, campuses or offices.** Groups of friends, classes and teams want a strip with their own name and colours. They design it on the bus and pay before they arrive.
- **Birthdays, small weddings and community events at a mall booth.** The host designs one frame and shares it, so every guest who comes by prints on the same design.
- **Brands and small businesses.** A shop or a café uploads its own finished PNG with its logo and uses your booth for a promotion, without you designing anything.
- **Extra income on quiet days.** A custom frame sells at a higher price than a standard session.

Not for a full event where you design the template for the client: make it yourself in **Pix Design** and assign it to the booth (see [Design a Print Template](./design-a-print-template.md)).

## Before You Start

- Pix Pro or an Event Pass on the booth computer. On Pix Starter the switch is locked with a **Pix Pro** badge.
- A payment gateway connected and **Active** under **Settings > Payment Gateway**. Frame Lab charges the customer by QR code payment through your gateway (QRIS in Indonesia), and the gateway must charge in the booth's currency. With Stripe, the QR opens a Stripe payment page where the customer pays by card or wallet on their phone. See [Accept Payments at the Booth](./accept-payments.md).
- At least one print template assigned to the booth. The customer's frame is built at that template's print size and on its paper.
- A session price on the booth and **Payment on this booth** switched on. The voucher is redeemed on the booth's Payment screen, so a booth that runs free sessions cannot accept it.

## Prepare

- **Assign the template whose paper you want customers to design for.** A 2x6 strip booth gets 2x6 frames, a 4x6 booth gets 4x6, and a booth on perforated paper or 2-inch cut gets a frame made for that paper (see [Step 2](#step-2-check-the-paper-and-add-studio-assets)).
- **Tell customers who upload their own design how to make it**, on your sign or social post:
  - A **PNG** at the booth's print size (the drop zone shows it), up to 15 MB.
  - The photo areas either **see-through** (deleted, so the PNG is transparent there) or filled with **one solid, loud colour** that appears nowhere else in the design, such as pure green. A solid colour can be turned into photo spots with one tap of **Pick color** and **Same color**.
  - Keep text and logos a little away from the photo areas, so the photo never covers them.
- **Prepare a few textures and stickers** in your brand style for the studio (Step 2): they make home-made frames look like yours.
- **Price it above a normal session**, since the customer gets a frame of their own: for example Rp 50.000 where a normal session is Rp 35.000.

## Step 1: Switch Frame Lab On and Set the Price

1. Open **Pix Design** and click the **Frame Lab** card.
2. Click the **Selling** tab.
3. Click **Choose booths**, tick the booths that sell frames and click **Save**. A booth that cannot sell yet is locked with the reason: **No template** or **Needs Pix Pro or an Event Pass**.
4. Type the **Price** customers pay per frame, in the booths' currency.
5. Pick how long a frame stays usable after payment in **Frame works for**: **6 hours** up to **7 days**.
6. Need another price at some booths, such as a mall branch? Click **+ Another price for some booths**, tick those booths and type their price.

Every change saves by itself. The tag next to the title then says, for example, **On at 3 of 21 booths**.

![Frame Lab Selling tab: the Frame Lab switch with Choose booths, Price and Frame works for](/img/docs/framelab-page-selling.webp)

**Marketing Studio > Frame Lab** opens this same tab, and each booth page still has its own **Frame Lab** settings in the property grid with **Open Frame Lab** to come here.

## Step 2: Check the Paper and Add Studio Assets

Click the **Studio** tab. **Paper** shows what your booths print on, for example **4x6 · Photo paper** or **4x6 · Perforated**. It comes from the template assigned to each booth, and the studio follows it by itself:

- **Perforated paper.** The customer sees the tear line on screen (it is never printed). Every template keeps clear of it. A photo, sticker or text dragged across it shows "This crosses the tear line", then moves to one side when the customer lets go. Only a hand drawing can still cross it.
- **4x6 with 2-inch cut.** The customer designs one 2x6 strip. The booth prints it twice on the sheet and the printer cuts it into two strips.
- **Plain 4x6 photo paper.** A full 4x6 frame. If the booth's printer cuts 2-inch strips, turn on **Guests can pick 2-inch cut**: customers then choose **One 4x6** or **Two strips**.
- **Any other size.** The studio is not offered; customers upload a finished design.

**Check the Perforated paper row.** Pixture turns it on by itself for a booth that has a 4x6 template with the **Perforated** media type. If a booth uses perforated paper but none of its templates say so, click **Choose booths**, tick the booth and click **Save**. Untick a booth that prints on plain photo paper.

![Frame Lab Studio tab: Paper, Perforated paper with Choose booths, Guests can pick 2-inch cut, Backgrounds and Graphics](/img/docs/framelab-page-studio.webp)

Under **Backgrounds** and **Graphics**, click **+** to add your own textures and stickers (PNG, JPG or WebP, up to 5 MB each, up to 60 for the account). Backgrounds appear as patterns in the studio; graphics appear as stickers the customer can place, resize and turn. They are shared by every booth.

## Step 3: Set the Start Screen and Share the Link

1. Click the **Home** tab. Pick the **Picture** (**Lucy**, **Logo**, **Yours** or **None**), the **Layout**, and change the **Words** if you like. Leave them empty to keep "Make your own frame" and "Start Crafting". The colours follow your Website or your Brand.
2. Optional: add an **Upload page banner**, shown on top of the page for customers who upload their own design.
3. At the top of the page, click **Copy link** or **QR code**. It is one link for the whole account, `pixture.io/m/your-handle`. When more than one booth sells frames, the page first asks the customer "Which booth are you at?".
4. Open the link on your own phone to test it, and print the QR for the booth.

![Frame Lab Home tab: Picture, Layout, Words and the upload page banner, with the phone preview](/img/docs/framelab-page-home.webp)

Customers also find a **Frame Lab** link on the share page of any photo session from a booth that sells frames.

## Step 4: What the Customer Does, Building a Frame in the Studio

The page opens with **Make your own frame** and a **Start Crafting** button. Tapping it asks **How do you want to start?** with two choices: **Create new** (the studio) or **Upload your own** (a finished PNG, covered in Step 5).

<div className="phone-row">
  <figure><img src="/img/docs/framelab-guest-landing.webp" alt="Frame Lab landing page on a phone: Make your own frame, Start Crafting" /><figcaption>The landing page for the booth, with the language toggle top right.</figcaption></figure>
  <figure><img src="/img/docs/framelab-guest-choose.webp" alt="How do you want to start: Create new or Upload your own" /><figcaption>Start Crafting asks how the customer wants to begin.</figcaption></figure>
</div>

In the studio the customer works through the tools at the bottom of the screen. A short Lucy tour explains them the first time; **How it works** at the top replays it.

| Tool | What the customer can do |
|---|---|
| **Layout** | Start from one of six ready-made templates: grid paper, blue sky, pink gingham, night sky, kraft paper or denim. One tap sets the photos, the background and the stickers. Then pick **One 4x6** or **Two strips** where the booth allows it, add or remove **Photos**, and set the photo **Outline** (**Off**, **Thin**, **Medium** or **Thick**). Tapping a photo on the preview selects it to resize or change its shape. |
| **Background** | The **Paper** colour, a **Texture** (built-in ones and the textures you uploaded) and an accent **Line**, or a photo as the background. A new frame has no words: **Add caption** and **Show date** add them under the photos. The date starts as today's date. |
| **Add** | **Text**, a **Graphic** or an **Image** of their own. **Graphic** has 71 stickers in five groups (**Love**, **Sparkle**, **Party**, **Cute** and **Doodles**), plus the graphics you uploaded. Each one can be dragged, resized and turned. |
| **Draw** | Draw on the frame by hand. |

<div className="phone-row">
  <figure><img src="/img/docs/framelab-paper-studio-perforated-layout.webp" alt="The Layout panel on a perforated booth: six templates, the blue sky one picked, with the dashed tear line between the photos" /><figcaption>Six templates to start from. On perforated paper the tear line shows on screen.</figcaption></figure>
  <figure><img src="/img/docs/framelab-studio-stickers.webp" alt="The Graphic panel with the Love stickers: hearts, a kiss, cherries, bows, a locket, a love letter, a rose and sunglasses" /><figcaption>Stickers sit in five groups under Graphic.</figcaption></figure>
  <figure><img src="/img/docs/framelab-paper-studio-plain-twostrips.webp" alt="The studio with Two strips picked: one 2x6 strip design on pink gingham, shown twice" /><figcaption>With Two strips the customer designs one strip; the booth prints it twice.</figcaption></figure>
</div>

When the frame is ready the customer taps **Use →**:

1. **Your frame** shows the finished design. The customer types an email under **Email for your code** (the code is sent there too) and taps **Yes, use this · pay**, or **Edit** to go back.
2. **Scan to pay** shows the QR code from your gateway with the amount and an **Expires in** countdown. The customer pays with their e-wallet or banking app and taps **I've paid** if the page has not noticed yet.
3. **Your voucher is ready** shows the 6-character code, **Copy code**, **Save voucher** and the **Valid until** date and time.

<div className="phone-row">
  <figure><img src="/img/docs/framelab-voucher.webp" alt="Your voucher is ready screen with the six-character code, Copy code, Save voucher and Valid until" /><figcaption>After payment the customer gets a single-use code.</figcaption></figure>
</div>

## Step 5: What the Customer Does, Uploading a Finished PNG

Customers who already have a design choose **Upload your own**.

<div className="phone-row">
  <figure><img src="/img/docs/framelab-upload-dropzone.webp" alt="Upload your own: the drop zone with the booth's canvas size and Pick a design" /><figcaption>The drop zone shows the print size the booth needs.</figcaption></figure>
  <figure><img src="/img/docs/framelab-upload-voucher.webp" alt="Your voucher is ready after an uploaded design, with the code and Save voucher" /><figcaption>The same voucher screen after payment.</figcaption></figure>
</div>

1. Where the booth allows it, the customer first picks **One 4x6** or **Two strips**; with **Two strips** they upload one 2x6 strip (or the whole sheet) and the booth prints it twice. On perforated paper the drop zone shows the tear line.
2. The customer taps **Pick a design** and chooses a **PNG** of up to 15 MB at the booth's print size. A file at another size is refused with "This booth prints" and the size it needs.
3. **Your frame** shows the design and counts the photo spots it found. See-through areas become photo spots by themselves.
4. Photo areas painted in one solid colour (a green box, for example) work too: the customer taps **Pick color**, then taps each photo spot (**This spot**, or **Same color** to take every area of that colour at once), moves the **Exact** to **Loose** slider if the edge is soft, and taps **Done**. **Undo** takes back the last tap.
5. They drag the photo spots to set the order the booth fills them in, type an email under **Email for your code**, and tap **Yes, use this · pay**. **Swap** picks another file.
6. The same **Scan to pay** and **Your voucher is ready** screens follow.

<!-- SHOT-NEEDED: phone: the Your frame screen after an upload, with the photo spot count, Pick color, Email for your code and the pay button -->

<div className="phone-row">
  <figure><img src="/img/docs/framelab-paper-upload-plain.webp" alt="Upload your own with One 4x6 and Two strips, Two strips picked, and a 2x6 drop zone" /><figcaption>With Two strips the drop zone takes a 2x6 strip.</figcaption></figure>
</div>

## Step 6: Redeem the Code at the Booth

1. The customer starts a session on the booth as usual.
2. On the Payment screen they tap the voucher button (**Use Voucher** in the default design) and type the 6-character code.
3. The booth checks the code with Pixture and shows "Frame Lab applied!". The session is paid for by the voucher, so the QR payment is skipped.
4. The Templates screen shows only the customer's frame, already selected; they tap next.
5. Capture, review, filters, printing and sharing run as a normal session on the customer's design.

After the Sharing screen the code is spent and the frame is removed from the booth, so the next customer never sees it.

Rules to tell your staff:

- A code works once, until its **Valid until** time, on the booth it was bought for. In a [Multi-Booth Group](./multi-booth-group.md) it also works at the other booths of the group, unless the frame is for a special paper (perforated or 2-inch cut) that some of them do not print on. The booth says "This voucher is not valid for this booth.", "This voucher has been fully redeemed." or "This voucher has expired." otherwise.
- Checking the code needs internet on the booth. Frame Lab codes are not offline codes, so a booth that has lost its connection answers "Failed to validate voucher. Please try again."
- The code must be entered with the standard single session selected. If the customer first adds extra prints or an extra session, the booth charges those extras and does not load the frame.
- A booth whose payment is switched off cannot accept the code, because its Payment screen is never shown.

## Step 7: See the Orders

- **Pix Design > Frame Lab > Orders** lists every frame sold with the frame, its code and date, the customer's email and booth, the price and the status: **Waiting for payment**, **Paid**, **Printed** or **Expired**. Above it: frames sold, revenue and frames printed over the last 30 days.
- **Transactions** shows each paid order as its own row with a **CT** badge (the export and the phone view say "Frame Lab"), and the Total Revenue subtitle separates session revenue from Frame Lab revenue. The redeemed booth session itself is recorded at zero.
- **Vouchers** lists the code with the other single-use codes of the account.

![Transactions page with Frame Lab rows and the CT badge](/img/docs/transactions-frame-lab.webp)

## Check It Worked

- Open the customer link on your phone: the landing page shows the booth's name and **Start Crafting**, not "Not available".
- Build a frame, pay, and see **Your voucher is ready** with a code.
- Type the code on the booth's Payment screen: the session continues without a QR payment and the Templates screen shows only your frame.
- The order appears on the **Orders** tab as **Paid**, then **Printed**, and as a **CT** row on **Transactions**.

## Tips

- **Online sales always go to the account's Active gateway.** A booth that picks its own gateway on its **Settings** tab still sends Frame Lab sales to the gateway marked **Active**. A venue that must receive these sales directly needs its own Pixture account. See [Create a Payment Gateway](./create-a-payment-gateway.md).
- **Put the QR where people wait,** on the booth and at the start of the queue: a frame takes a few minutes to design, so the waiting time becomes design time.
- **Show two or three example frames** made with your own textures next to the QR. People copy what they see.
- **Keep Frame works for long enough** for the way people use it: 24 to 48 hours for walk-ins, up to 7 days when a host designs a frame before a party.
- **Check Orders before a busy day.** A **Paid** order that is not **Printed** yet is a customer on the way.
- **Only turn on Guests can pick 2-inch cut where the printer really cuts.** On a printer that cannot cut, the customer's two strips print side by side on one sheet.

## Troubleshooting

| Problem | Why | Fix |
|---|---|---|
| The customer page says "Not available" | Frame Lab is off for that booth, or its price is empty or 0 | Turn it on and set a price on **Pix Design > Frame Lab > Selling** |
| A booth is locked in **Choose booths** | **No template**, or **Needs Pix Pro or an Event Pass** | Assign a template on the booth's Templates tab; put Pix Pro or an Event Pass on the computer |
| "This booth has no payment method set up yet" on the pay step | No active gateway, or the gateway cannot charge the booth's currency | Connect and activate a gateway under **Settings > Payment Gateway**; keep the booth on a currency the gateway charges |
| "This booth's paper changed after you uploaded." at checkout | The booth's template (and so its paper) changed between upload and payment | The customer makes the frame again for the new paper |
| "This image is too big." when uploading | The image is far larger than a print needs | Export the design at the print size shown on the drop zone |
| "This booth prints ..." when uploading | The PNG is not at the booth's print size | Export the design at the size shown on the drop zone (for example 2:3 for a 4x6 print) |
| "File must be a PNG image." or "File is too large (max 15MB)." | A JPG, or a very large file | Export as PNG and keep it under 15 MB |
| The upload finds no photo spots | The photo areas are painted, not see-through | Tap **Pick color** and tap each photo area (or **Same color**), or delete the photo areas and export as a transparent PNG |
| The middle of the frame is torn through on the print | The booth uses perforated paper, but none of its templates say so | Tick the booth in **Pix Design > Frame Lab > Studio > Perforated paper** |
| The booth says the code is invalid | Typing error, a different booth, expired, or already used | Check the code on the **Orders** tab; a code is tied to one booth (or its group) and one session |
| The code is accepted but the frame does not appear | Extra prints or sessions were added before the code | Start again and enter the code with the standard session selected |

## Common Questions

### Can customers design for perforated paper or 2-inch cut?

Yes. The studio follows the paper of the template assigned to the booth. On perforated paper the customer sees the tear line while designing, and photos, stickers and text stay off it. If a booth on perforated paper does not show the line, tick it under **Perforated paper** on the **Studio** tab. On a 2-inch cut booth they design one strip that prints twice and is cut. On plain 4x6 photo paper they can choose **Two strips** when you turn on **Guests can pick 2-inch cut** for booths whose printer cuts.

### Can a booth offer my own templates and Frame Lab together?

Yes. Frame Lab does not replace your templates. A customer who types a Frame Lab code gets their own frame as the only template for that one session. Every other customer sees the templates you assigned to the booth and pays as usual. The booth needs at least one of your templates before Frame Lab can be switched on.

### Does Frame Lab work with a card reader (Stripe Terminal)?

Frame Lab is always paid online, on the customer's phone, before they reach the booth. It never uses the card reader at the booth. With Stripe as your gateway, the same Stripe account covers both: the reader takes payment for normal sessions at the booth, and Frame Lab customers pay on a Stripe payment page on their phone. You do not need a separate QR gateway. At the booth the code pays for the session, so the reader is not charged.

### Can I set a different Frame Lab price for each print format?

No. Each booth has one Frame Lab **Price**, whatever the customer picks. Different booths can have different prices: use **+ Another price for some booths** on the **Selling** tab.

## Related

- [Frame Lab in Pix Design](../dashboard/pix-design/frame-lab.md)
- [Marketing Studio](../dashboard/marketing-studio.md)
- [Accept Payments at the Booth](./accept-payments.md)
- [Booth Prices and Payment](../dashboard/booth-pricing.md)
- [Public Links](../reference/public-links.md)
