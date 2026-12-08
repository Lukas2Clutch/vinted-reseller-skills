# AI try-on prompt (optional)

Use only when the user asks for an AI "worn" picture. Upload the real photos (front, back, a fabric close-up as the LAST
image) to an image model and send the prompt below as one line (a line break often sends the message early).
Fill in the parts in `{curly braces}`.

```
Create a realistic photo of a person wearing exactly the jeans shown in the attached photos (they are lying flat). The image will be shown to buyers on a second-hand marketplace, so the jeans must look 100% identical to the real item – accuracy matters more than beauty. Two panels side by side: left front view, right back view, cropped from the waist to the shoes, no face visible, plain light wall, neutral shoes, soft daylight. Copy every detail, do NOT improve, clean up or invent anything: exact wash, colour and fading (whiskers, honeycombs), leg shape {bootcut / straight / slim}, regular fit, length as in the photos, exact fly (button or zipper), waistband, belt loops, pockets, back-pocket stitching and thread colour, patch and logo position, and any wear exactly where it is on the real jeans – and NO damage that is not there. Condition: {condition}. Item: {title}. FABRIC TEXTURE IS THE MOST IMPORTANT POINT: the last image is a close-up of the real fabric; the jeans must have exactly this plain, smooth denim twill with soft natural fading. No pattern of any kind: no cracks, crackle, marbling, squiggles, veins, streaks or printed texture. If in doubt, make the fabric smoother. Do not add text, logos or watermarks that are not on the real jeans.
```

What went wrong in real tests (and the fix):
- Very light, stonewashed denim → invented "squiggle" pattern in 2–3 tries. Skip the try-on for these.
- An inside label (e.g. white "501" tag) appeared as an outside patch → crop a plain fabric area instead of the label
  photo as the last image and describe the real patch explicitly.
- Straight legs became slightly flared → name the cut twice and check it.
- Asking for corrections in the same chat often made the fabric worse → start a new chat instead.
