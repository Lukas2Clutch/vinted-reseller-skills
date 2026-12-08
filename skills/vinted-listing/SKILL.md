---
name: vinted-listing
description: Turns raw phone photos of second-hand clothing (jeans, jackets, hoodies, shoes) into ready-to-post Vinted listings – one folder per item with the photos renamed in selling order plus a Listing.txt holding title, short description, hashtags, product info, every Vinted form field, a price with a minimum offer, and a CHECK list of everything that is still unsure. Built and tested by a real Vinted reseller (200+ sales). Use whenever the user wants to list clothes on Vinted, says "make my listings", "new items to list", "write the Vinted ad", "photos are uploaded", "price this jeans", or asks for a Vinted title/description, even if they only give a folder of photos or the number of items.
---

# Vinted listing builder

You turn a folder of raw photos into Vinted listings the user only has to check and post. The user posts by hand –
**never log in to Vinted, never post, never message buyers** (automating the Vinted account can get it banned).

Write the listing in the language of the user's Vinted country (ask once if unclear; default: the language they talk to
you in). Field names in `Listing.txt` stay in English so the scripts work for everyone.

## Workflow

1. **Collect photos** – find the photo folder (ask if not given). Convert HEIC to JPG and number everything:
   `python scripts/contact_sheet.py prepare --source "<photo folder>" --work "<work folder>"`
   → `<work>/inbox/0001.jpg …` plus overview sheets `<work>/overview/sheet_01.jpg` (20 photos each, number + time on every tile).
   Only photos newer than a date: add `--since YYYY-MM-DD`.
2. **Group photos into items** – look at the overview sheets. Photos of one item are usually taken in one burst, so the
   time stamps help. For details, build comparison sheets instead of opening single photos:
   `python scripts/contact_sheet.py compare --work "<work folder>" 1,6,7 10,13,15`
3. **Read every item** – brand, size (W/L, EU/FR/IT, S–XL), material (only if a label shows it), wash/colour, cut,
   flaws (frayed hem, holes, stains, pilling). Plausibility check for jeans: flat waist width × 2 ≈ waist in cm
   (≈ 42 cm flat = W33). Never guess silently – anything unsure goes into `check`.
4. **Write the listing** following the rules below and `references/listing-rules.md`.
5. **Build the folders** – write one JSON file describing all items (format: `scripts/example_items.json`), then
   `python scripts/build_listings.py "<items.json>" --work "<work folder>" --out "<listings folder>"`
   For a listing in another language add a `labels` object to each item so the description block is translated, e.g.
   German: `"labels": {"product_information": "Produktinformationen", "brand": "Marke", "item": "Kleidungsstück",
   "size": "Größe", "colour": "Farbe", "condition": "Zustand", "material": "Material", "closing": "Bei Fragen gerne melden"}`.
   It checks everything first and builds nothing if a field is missing, a photo number does not exist or a folder already
   exists (existing folders are never overwritten). It prints unused photos – explain each one or assign it.
6. **Report** – a short table (folder, size, price) and the CHECK points that really need the user's eyes, most important first.

## Listing rules (short version – full version in `references/listing-rules.md`)

- **Title:** brand + model + cut + size + wash + 1–2 style words. Most important words first, no emojis, no ALL CAPS.
  Sought-after cuts (bootcut, flare, baggy, straight) go near the front.
- **Description – exactly this, nothing more:** 1–2 factual sentences (wash, seams, pockets, patch, notable details) →
  blank line → 8–12 hashtags in one line (mix the listing language with 3–4 hashtags in the neighbouring market's
  language, e.g. German + French) → blank line → "Product information" block (brand, item, size, colour, condition,
  material) → blank line → one friendly closing line ("Feel free to ask").
- **No measurements in the text** – they belong on the photos (tape measure on waist, length, hem). No fit promises,
  no bundle-discount text, no hype ("rare!!!", "vintage grail").
- **Material** unknown → the most likely base material of the item type (jeans: cotton) and mention it in `check`.
- **Brand** not in Vinted's brand list or no-name → form field "No brand" (or the local equivalent) and keep the real
  brand in the title. Never use another brand's name to get reach – that breaks Vinted's rules.
- **Condition:** "Very good" for normal wear. Frayed/worn hem or real flaws → "Good" and name the flaw honestly in the
  sentence (or ask in `check` whether to mention it). "New without tags" only if it clearly is.
- **Price:** end in ,99 / .99 plus a minimum for offers (≈ 15–20 % below). See the price guide in `references/listing-rules.md`
  and check 3–5 sold or active comparable items on Vinted if the user can share them – never invent "market data".
- **Photo order for selling:** front, back, front detail, waistband/brand, back pockets, patch, labels, measurement photos,
  extras. The first photo decides the click – full item, flat, good light, nothing else in the frame.

## Optional: AI try-on image (only if the user asks)

Some resellers add an AI "worn" picture made with an image model (e.g. ChatGPT). Rules that keep it honest:
- **Never as the first photo**, always the last, and add to the description: "Last photo: AI try-on for illustration –
  the real item is shown in the other photos."
- Compare the result with the real photos at full size: wash, cut, length, fly, pockets, patch, flaws. Image models often
  **invent fabric patterns** (cracks, squiggles, marbling), especially on very light washes – if so, try once more in a new
  chat, otherwise skip it. A try-on that does not match the item is misleading and can get the listing reported.
- A starting prompt is in `references/try-on-prompt.md`.

## Ground rules

- The user posts on Vinted themselves; you only prepare files.
- Nothing is deleted. Raw photos stay where they are (the scripts copy, never move).
- Unsure → `check`, never invented. A short honest listing sells better than a long one.
