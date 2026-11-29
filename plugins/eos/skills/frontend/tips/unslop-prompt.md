# Unslop prompt for pages that look AI-made

Use this when a page works but looks generically AI-generated, to fix its craft without touching features, content or section order.

## Prompt

```text
Take the AI look out of this page. Don't touch features, content or section order. Only change the craft.

1. Audit: list every sign of AI slop and where it is. Start with purple gradients, glows, gradient text, emoji labels, "New ✨" badges, all-caps labels with wide letter spacing, animations that never stop, spacing that's bigger here and smaller there.

2. Direction: before you change anything, write a five-line direction and wait for my OK:
Product: one sentence on what it does and who it's for
Character: two or three concrete words, not clean, modern, sleek, minimal or premium
World: the setting or material this product naturally belongs to
Focus: only one or two spots get rich color and detail; everything else stays quiet
Signature: one small detail only this product would have

3. Passes: once I confirm, fix it in this order, one thing per pass, finishing the whole page before starting the next: spacing, color, icons, copy, type, layout, details, visuals, motion.
- Spacing: everything on a 4px grid, things of the same kind the same size
- Color: one slightly tinted neutral scale, three text levels, one accent color. No hue gradients, glows or colored shadows
- Icons: swap emoji for one set of line icons, same size and stroke width
- Copy: no exclamation marks, no "Welcome back!" headings, no words like seamless or supercharge
- Type: font weights 400 and 500 only
- Motion: remove pointless looping animations, transition-all and hover scale-ups

4. Check: swap in another company's product name. If the page still makes sense, it isn't distinctive enough yet. Push World and Signature further.
```

## How to use
- Paste it into the chat in the project, naming the page to fix.
- Stop after step 2 and show the user the five-line direction; start the passes only after they confirm.
- The user gets an audit of AI-look signs, then the page fixed pass by pass with features, content and section order unchanged.
- Check the result in a browser at mobile and desktop widths after the last pass.

## Why it works
It audits like a lead designer before changing anything, forces a concrete product direction instead of generic adjectives, and fixes one dimension at a time across the whole page so changes stay consistent.

---
Adapted from Copybook, "Unslop prompt for pages that look AI-made" (https://copybook.page/t/unslop-prompt-for-pages-that-look-ai-made), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2116515537496993856). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text and the third-party install command, condensed the background, added usage notes.
