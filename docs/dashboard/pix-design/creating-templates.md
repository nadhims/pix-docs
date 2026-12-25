---
sidebar_position: 2
title: Template Editor
description: Create a print template from a PNG or JPG, choose its print size and media type, turn solid areas transparent with Remove BG, cut photo slots out of the artwork, arrange, snap and layer slots, tilt a photo slot to any angle, and turn a whole template.
tags: [dashboard, pix-design, templates, printing]
---

# Template Editor

**Prefer video?** Watch Pixture Academy [Lesson 5: Fix White Photo Spots in Your Photo Booth Frame](https://www.youtube.com/watch?v=H4S7Yr8-pXw&list=PLZTf3mqbG8po) and [Lesson 11: Photo Booth Templates: Photo Order, Slot Size and Categories](https://www.youtube.com/watch?v=UkAy5UMBkTQ&list=PLZTf3mqbG8po).

A print template is the layout a customer's photos land in: the 4x6" print, the 2x6" strip, the sticker sheet. In Pix Design you build one from a single PNG. Wherever the PNG is transparent, the editor places a photo slot; everything opaque (frames, logos, text) prints on top of the photos. By the end of this page you will have a template project saved and assigned to at least one booth.

## Before You Start

- A PNG of your design at the print size you want (see [Preparing the PNG](#preparing-the-png)). The file can be up to 30 MB.
- Any plan. Pix Starter holds two templates; Pix Pro has no limit. See [Pix Design Overview](./overview.md).

## The Template Projects List

**Pix Design > Template Editor** opens the Template Projects list.

![Template Projects list with folders, filters, the two ready-made templates with booth counts, Manage Template and, on Pix Starter, Upgrade to Create](/img/docs/pix-design-templates.webp)

- The category column on the left starts with **All Projects**; **New Category** adds your own. Categories also appear as guest selection buttons on the booth. See [Template Categories](./folders-and-collections.md).
- The **Category**, **Paper Size**, **Media Type** and **Booth** filters and the search box narrow the grid. **Booth** shows only the templates assigned to one booth, and adds a **Manage templates** button for that booth; see [Assigning Templates](./assigning-templates.md).
- Each card carries a booth count badge, such as "20 booths", so you can see where a design is in use. The card menu offers **Rename**, **Assign to booths** and **Delete**.
- **Delete** asks you to type DELETE. If booths still use the template, a second step lists them ("In use on ...") and offers **Unassign & delete**, which removes it from those booths and deletes it in one go.
- **Manage Template** picks a booth and opens that booth's template list in a window on this page.
- **New Project** starts a template. On Pix Starter, once you have two templates, the header reads **2 / 2** and the button reads **Upgrade to Create**, as in the screenshot above; the two ready-made templates, Classic Black and Classic White, come with every account.

## Preparing the PNG

Pixture prints at 600 DPI, so the PNG should match the print size in pixels:

| Print size | Pixels | Typical use |
|---|---|---|
| 2x6" | 1200 x 3600 | Classic photo strip |
| 4x6" | 2400 x 3600 | Standard print, the default |
| 6x8" | 3600 x 4800 | Large print |
| A4, A3 | Shown on the size card | Poster-size prints |
| Custom | **Set pixels** | Anything else |

Three rules make a PNG work as a template:

1. **Transparent areas become photo slots.** Cut a fully transparent window wherever a photo should appear. One window is one slot, and the booth takes one photo per slot, in slot order.
2. **Keep everything else opaque.** Frames, logos and text print over the photos. Transparent areas outside the photo slots print white.
3. **Match the size.** A file at another size is auto-resized to fit the chosen print size, so keep the same aspect ratio to avoid stretching.

No transparency in your design? A PNG with solid boxes where the photos go still works (save a JPG as PNG first: the create window takes PNG only; **Re-upload** in the editor also takes a JPG). Fill the boxes with one loud colour used nowhere else in the design, such as bright green, then use **Remove BG** in the editor to turn them transparent, or draw slots over the artwork and let **Cut out artwork** clear them. Both are described under [The Editor](#the-editor).

## Creating a Template Project

**New Project** opens **Create Template Project**: pick a **Media Type**, a **Print Size** (2x6" to A2, or **Custom** with **Set pixels**), drop a PNG (up to 30 MB) on **Template PNG** and click **Create Project**. The canvas follows the PNG's orientation. Step by step, with how to prepare the photo boxes: [Design a Print Template](../../tutorials/design-a-print-template.md).

![Create Template Project modal with Media Type, Print Size and Template PNG](/img/docs/pix-design-create-template-modal.webp)

What each **Media Type** means for the customer:

- **Photo paper** (Standard prints): one print per sheet.
- **2 inch cut (4R)** (Cut in two): a 4x6" sheet the printer cuts into two 2x6" strips, so the customer gets two strips. From app 1.2.43 the booth cuts this template's prints by itself on a DNP DS620 or DS-RX1 (Windows and Mac) and a Kodak 305 (Windows), and leaves the printer's own setting as it was for other templates.
- **Perforated** (Tear-off strips): perforated media the customer tears apart.
- **Triple strip** (3-strip media): a sheet that becomes three strips.
- **Sticker** (Adhesive media): sticker paper.
- **Newspaper** (Newspaper booths): a newspaper page for a [Newspaper mode](./ui-editor.md) booth. It "Shows only on Newspaper booths. A3 recommended, any size works." Picking it pre-picks A3.
- **Custom** (**Set name**): any other stock, named by you.

## The Editor

The project opens in the editor. If no PNG is loaded yet, the canvas reads "Drop PNG here or click to browse. Target: 2400 × 3600 px (4×6 at 600 DPI), images will be auto-resized to fit." The target follows the print size you chose.

![Template editor with the Classic Black template: two photo slots, the toolbar with Preview, Remove BG, Re-upload and Save, and the Photo Slots panel](/img/docs/pix-design-template-editor.webp)

- The toolbar has **Undo**, **Redo**, zoom, **Preview** (the layout with sample photos), **Remove BG**, **Re-upload** (swap the artwork and keep the project) and **Save**.
- The side panel lists **Photo Slots (n)**, detected from the transparent areas. Use **Add slot manually** for a slot the detection missed, or for a slot over an opaque area.
- **Add QR code** places a QR block on the print. The booth fills it with the customer's share link, so a printed strip leads back to the digital copies.
- **+ Add decor area** places the **Decor area** for Decor sessions: "where the guest's drawing from the Decor screen is printed." One per template; without it the customer draws on the whole print. Drag and resize it on the canvas; select it and press its **x** (or Delete) to remove it.
- **Media Type** can be changed here as well.
- The canvas shows white under the artwork, because the booth prints on white. If the artwork takes a while to arrive, a **Loading artwork...** bar shows the progress; if it stalls, click **Retry**.

### Remove Background

**Remove BG** makes a colour in your artwork transparent, so the photos show through it. Use it on a PNG exported with coloured boxes where the photos go. The fastest way (one loud green used only in the boxes, **Connected area only** unticked, one click) is in [Design a Print Template](../../tutorials/design-a-print-template.md#step-3-clear-the-green-boxes-with-remove-bg).

![Template editor with Remove BG on: the Remove background panel with Tolerance, Smooth edge, Expand, Connected area only and a picked colour](/img/docs/pix-design-template-remove-bg.webp)

1. Click **Remove BG**. The cursor becomes an eyedropper.
2. Click the colour to remove. The area it selects is hatched with a moving outline, and the colour appears under **Picked colours** with its hex code and how much of the artwork is selected.
3. Hold **Shift** and click to add another colour, or **Alt** (Option on a Mac) and click to take an area out. The **x** on a picked colour drops just that pick.
4. Adjust the selection if needed:
   - **Tolerance** (1 to 60, default 10) sets how close a colour must be to the one you clicked.
   - **Connected area only** keeps the selection to the area around your click; untick it to take the same colour everywhere on the artwork.
   - **Expand** grows or shrinks the selection by a few pixels.
   - **Smooth edge** softens the cut by 0 to 3 px, so no hard white fringe is left around the photo.
5. Click **Remove** (or press Enter). The editor makes the area transparent, saves the new artwork and adds a photo slot for each new transparent area. **Clear** starts the selection over, **Done** closes the tool.

When a removal widens the hole around one existing slot, that slot grows to fill the cleared area, so no white gap prints around the photo; the editor says "A slot now fills the cleared area". One **Undo** reverts a removal together with the slots it added. Running **Remove BG** again never adds a second slot over an area your slots already cover.

### Photo Slot Options

Select one slot to see its extra rows in the side panel:

- **Cut out artwork** appears when a slot sits over part of your design. With it ticked, the editor clears that rectangle from the artwork when you save, so the photo shows. A slot you draw over artwork is ticked by default.
- **Copy of** makes the slot repeat another slot's photo, so the customer takes fewer photos than the template has slots, for example a strip with the same photo printed twice.
- **Layer** buttons appear when slots overlap: **Send to back**, **Send backward**, **Bring forward** and **Bring to front**, with a "Layer 2/3" readout. Slot numbers, and so the order photos are taken in, never change.

### Tilt a Photo or Turn the Whole Template {#tilt-or-turn}

**Tilt one photo slot.** Click the slot, on the canvas or under **Photo Slots**. A slider from 0° to 359° appears under it in the side panel. Drag it to the angle you want, or double-click it to go back to 0°. The round arrow button on the selected slot turns it to the next quarter: 90°, 180°, 270°, then 0°. The booth prints the photo at that angle. The slider shows only while exactly one slot is selected.

If the photo window is part of your artwork, tilt the window in your design tool too, make it transparent and use the same angle on the slot. **Cut out artwork** always clears a straight rectangle, also under a tilted slot, so it does not fit a tilted photo on solid artwork.

**Turn the whole template**, artwork included, for example from portrait to landscape: the editor has no button for this. Turn the design in your own design tool, export the PNG and create a **New Project** with it. The canvas follows the PNG's orientation, so a landscape PNG gives a landscape template. To tilt only the artwork by a few degrees, do that in your design tool as well.

### Selecting and Moving Slots

![Template editor with both photo slots selected in one box with eight handles](/img/docs/pix-design-template-multiselect.webp)

- Drag on an empty part of the canvas to draw a selection box; every slot it touches is selected. **Shift** or **Cmd/Ctrl**-click a slot, on the canvas or in the side panel, to add or remove it.
- A group gets one box with eight handles. Drag any slot to move the group, drag a handle to resize it, and hold **Shift** on a corner to scale it evenly.
- While you drag or resize, slots snap to the canvas edges and centre, to other slots and to the QR code. Hold **Alt** (Option) to place freely.

| Shortcut (Mac / Windows) | Does |
|---|---|
| Cmd+A / Ctrl+A | Select all slots |
| Cmd+C, Cmd+V / Ctrl+C, Ctrl+V | Copy and paste the selection |
| Cmd+D / Ctrl+D | Duplicate the selection |
| Arrow keys | Nudge 1 px (Shift: 10 px) |
| Delete or Backspace | Delete the selected slots |
| Cmd+[ and Cmd+] / Ctrl+[ and Ctrl+] | Send backward, bring forward (add Shift for back and front) |
| Cmd+Z, Cmd+Shift+Z / Ctrl+Z, Ctrl+Shift+Z | Undo, redo |
| Esc | Clear the selection |

On the first **Save** the editor asks you to **Name Your Template** and offers **Assign to booths** right away. You can also assign later; see [Assigning Templates](./assigning-templates.md).

## Tips

- **Slot order is capture order.** Slot 1 gets the first photo. Check the numbering under **Photo Slots** before you save.
- **Prints per sheet is a pricing setting.** With 2 inch cut or Triple strip media, set **Print format** in the booth's prices on [Products](../products.md) so the booth shows the customer the right number of prints. It changes what is shown, not what is printed.
- **Many PNGs at once?** **Settings > Data > Import Templates** takes a ZIP of up to 50 PNGs at one print size.
- **Categories** on templates become buttons on the booth's Templates screen. See [Template Categories](./folders-and-collections.md).

:::tip
The booth shows each template card using the thumbnail rendered by this editor, so what you see in **Preview** is what customers pick from.
:::

## Related

- [Assigning Templates](./assigning-templates.md)
- [Template Categories](./folders-and-collections.md)
- [Booth Prices and Payment](../booth-pricing.md)
- [Design a print template](../../tutorials/design-a-print-template.md)
