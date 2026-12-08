# Vinted Reseller Skills for AI agents

**Free AI skills for Vinted resellers – made by a real reseller (200+ sales in 2026).**
Drop your raw phone photos in a folder, ask your AI agent, get ready-to-post listings.

Works with Claude Code and any agent that reads `SKILL.md` skills (Cursor, Codex, Gemini CLI, …).

## What's inside

| Skill | What it does |
|---|---|
| [`vinted-listing`](skills/vinted-listing/SKILL.md) | Raw photos → one folder per item with photos in selling order + `Listing.txt`: title, short description, hashtags, product info, all Vinted fields, price with minimum offer, and a CHECK list of everything that is still unsure |

Example output (`Listing.txt`):

```
TITLE
Levi's 517 Bootcut Jeans Men W32 L34 Mid Wash Vintage 90s

DESCRIPTION
Levi's 517 in a mid vintage wash with soft fading on the thighs, classic bootcut leg and orange contrast stitching. Red tab and leather patch on the back.

#levis #levis517 #bootcutjeans #vintagejeans #90sjeans #mensjeans #midwash #jeanbootcut #jeanvintage #jeanhomme

Product information:
Brand: Levi's
...

VINTED FIELDS
Category: Men > Jeans > Bootcut jeans
Brand: Levi's
Size: W32 L34
Condition: Very good
Price: 34.99 €, offers from 29 €

CHECK
1. Length L34 only from the measurement photo (#5) – read the label inside to confirm
```

## Install

**Claude Code** – copy the skill folder into your skills folder:

```bash
git clone https://github.com/Lukas2Clutch/vinted-reseller-skills
cp -r vinted-reseller-skills/skills/vinted-listing ~/.claude/skills/
```

Windows (PowerShell):

```powershell
git clone https://github.com/Lukas2Clutch/vinted-reseller-skills
Copy-Item -Recurse vinted-reseller-skills\skills\vinted-listing $HOME\.claude\skills\
```

Python 3.9+ and Pillow are needed for the photo scripts (`pip install pillow pillow-heif` – the second one for iPhone HEIC photos).

Then just say: *"Make Vinted listings from the photos in C:\Users\me\Pictures\new-jeans"*.

## Rules this skill follows

- **It never logs in to Vinted, never posts, never messages anyone.** You post yourself – automating your Vinted
  account can get it banned.
- Short, honest listings: no measurements in the text (they belong on the photos), flaws are named, unsure things go
  to the CHECK list instead of being guessed.
- Nothing is deleted or overwritten. Raw photos are only copied.
- AI try-on images are optional, always the last photo and always labelled as AI.

## Want the deals, not just the listings?

This skill is the free part of **DealDrop EU** – a Discord that posts underpriced Vinted finds (bootcut jeans,
Levi's, Diesel, winter jackets …) seconds after they go online, so you can buy cheap and resell with these listings.

- Discord: **[join DealDrop EU](DISCORD_INVITE_LINK)**
- TikTok: [@deal.drop.eu](https://www.tiktok.com/@deal.drop.eu) · Instagram: [@dealdrop.eu](https://www.instagram.com/dealdrop.eu)

---

### Deutsch (kurz)

Kostenlose KI-Skills für Vinted-Reseller. `vinted-listing` macht aus Handyfotos fertige Anzeigen (Titel, kurze
Beschreibung, Hashtags, Vinted-Felder, Preis, Prüfliste). Installation wie oben, dann z. B. sagen:
*„Mach mir Vinted-Anzeigen aus den Fotos in Bilder\neue-hosen“*. Der Skill schreibt die Anzeige in der Sprache deines
Vinted-Landes und postet nie selbst. Deals in Echtzeit: [DealDrop EU auf Discord](DISCORD_INVITE_LINK).

## License

MIT – use it, change it, share it. Not affiliated with Vinted.
