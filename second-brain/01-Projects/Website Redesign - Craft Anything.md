---
created: 2026-12-14
status: active
tags: [project, website, craft-anything]
---

# Website Redesign - Craft Anything

## Goal
> A website for my business in the **style** of woundkit.com (layout, colours, fonts, spacing), with **my own** name, wording, photos and logo, built with Craft Anything on my desktop.

## Why This Matters
A clean, modern site for the wound care / DME business, without paying a designer.

## Tasks — desktop setup (tomorrow, ~20 min)
- [ ] **1. Install Claude Code** (Craft Anything uses it to do the building)
  - Windows (PowerShell): `irm https://claude.ai/install.ps1 | iex`
  - Mac (Terminal): `curl -fsSL https://claude.ai/install.sh | bash`
  - Then run `claude` once and sign in with my Claude account
- [ ] **2. Download Craft Anything v0.7.0** from https://github.com/storytold/craft-anything/releases/latest
  - Windows PC: `craft-anything-0.7.0-windows-x64.msi` (ARM / Snapdragon laptop: the `-arm64.msi`)
  - Mac: `craft-anything-0.7.0-macos-universal.dmg` → drag to Applications
- [ ] **3. Install it**, open it, let it check setup (Settings, or `craft-anything-cli doctor` in a terminal) — it should find Claude Code
- [ ] **4. Start the project**
  - Pick **Website**
  - Address: `https://woundkit.com`
  - Leave mode on **Clean room** (the default — copies only the look, never their code)
  - What I want (paste this, fill in the blanks):
    > Recreate this site's layout and visual style for my own business, ________ (business name), a ________ (what we do) in ________ (city). Use my own wording below. Do not use their logo, photos, text or product names; use plain placeholder blocks for images.
    > Services: ________
    > Phone / email: ________
  - Press **Start**
- [ ] **5. Approve or answer** the cards it shows (it asks before running commands — approve `npm` for this project)
- [ ] **6. Review the "Doesn't match yet" list** after each round; ask for changes in the box at the bottom
- [ ] **7. Swap in my real photos and logo** once the layout looks right

## Have ready before starting
- Business name + one line about what we do
- List of services / products (prices optional)
- Phone, email, address, hours
- Logo file and a few of my own photos (optional)

## Notes
- Craft Anything = open source (MIT/Apache), early alpha. Repo: https://github.com/storytold/craft-anything
- Projects save to `Documents/Craft Anything/<project>/`, the site itself is in `app/`
- woundkit is likely a competitor: copy the **look**, never their text, logo, photos or product names
- Backup plan if the app misbehaves: ask Claude to use the WeInc "Copy Any Design" connector — it builds a draft site in woundkit's style with my own content, nothing published until I approve

## Resources
- Downloads: https://github.com/storytold/craft-anything/releases/latest
- Docs: https://github.com/storytold/craft-anything#get-started
- Discord help: https://discord.gg/artcraft

## Decisions Log
| Date | Decision | Reason |
|---|---|---|
| 2026-12-14 | Install on desktop, not in the cloud session | Cloud session can't reach woundkit.com and the app needs a desktop + signed-in Claude Code |

## Status Updates
- **2026-12-14** — Project created; setup checklist ready for tomorrow
