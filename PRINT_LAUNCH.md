# Prize Map — Print Launch Plan (Lulu + Amazon KDP + Gumroad)

**Source-of-truth for the triple-channel launch.**
Read after `LAUNCH_CHECKLIST.md`. This file is the print extension.

---

## 🎯 The Triple-Channel Strategy

Three platforms, three different jobs:

| Channel | Format | Price | Job |
|---|---|---|---|
| **Gumroad** | Digital PDF | $9 (launch) → $12 | Fast, low-friction, owns your audience emails |
| **Lulu Direct** | Print paperback | $24-28 | Highest royalty per book, best print quality |
| **Amazon KDP** | Print paperback | $19-22 | Biggest discovery engine, lowest royalty |

Buyers self-select. Some want the PDF to fill on tablet. Some want a real bound book on the desk at locals. Some Amazon-shoppers will never leave Amazon. Each channel catches a slice you'd otherwise miss.

---

## ⚠️ THE ISBN DECISION (do this FIRST)

This is the fork in the road. Pick one path before doing anything else.

### Option A — Free platform ISBNs (slow + cheap path)

- **Amazon KDP** gives you a free ISBN — but **it's exclusive to KDP**. You can NOT use that ISBN on Lulu.
- **Lulu** gives you a free ISBN — but **it's exclusive to Lulu**. You can NOT use that ISBN on Amazon.
- Result: same book listed twice, with **two different ISBNs**, on two different stores. Looks slightly amateur but works.
- **Cost:** $0.
- **Tradeoff:** Bookstores/libraries can only stock the Lulu-ISBN version (KDP ISBNs aren't bookshop-distributable).

### Option B — Buy your own ISBN (pro path)

- **Australia:** Buy from **Thorpe-Bowker MyIdentifiers** at [myidentifiers.com.au](https://www.myidentifiers.com.au)
  - Single ISBN: **AUD $44**
  - 10-pack: **AUD $88** ← buy this if you plan more products (BenchVault book? Logbook v2?)
- Use the same ISBN on Lulu, Amazon KDP, and any future channel
- **You** are listed as the publisher (your name or a publisher name you invent)
- **Cost:** AUD $44-88.
- **Best for:** anyone planning more than one book ever.

### NOVA's recommendation

**Buy the 10-pack from Thorpe-Bowker for AUD $88.**

Why:
- Prize Map v1 uses 1 ISBN
- Prize Map v1.1 (post-rotation meta update) uses ISBN #2
- BenchVault docs (if you ever publish them) = ISBN #3
- Hydroponics build guide (someday) = ISBN #4
- You'd hit the 10-pack break-even at ISBN #3

At ~AUD $8.80 per ISBN you remove the "two listings, two ISBNs" awkwardness forever.

**If you want to launch fast and stay frugal: free platform ISBNs are fine.** You'll just have two slightly different listings.

---

## 📐 File Spec Differences (CRITICAL — get this wrong, reprint costs you)

Each platform wants slightly different files. Your **interior PDF** can be ONE file if you set the page size correctly at Canva time. Your **cover PDF** needs to be redone per-platform because each has different spine/bleed math.

### Universal interior spec (works on all three)

- **Trim size:** **6" × 9"** (152 × 229 mm) — industry standard, looks like a real book, A4 too wide
  - OR: **A5** (148 × 210 mm) — works for Lulu, KDP also accepts A5 in newer plans
  - **Avoid A4** for print — it's too big, looks cheap, and makes shipping expensive
- **Margins:** 0.75" outer / 1.0" inner (for binding gutter)
- **Bleed:** 0.125" (3mm) on all edges
- **Page count:** 52 pages → consider padding to 60 or 64 (some printers prefer multiples of 4)
- **DPI:** 300dpi minimum
- **Colour mode:** Greyscale or CMYK (NOT RGB)
- **Embed all fonts** in PDF export
- **No bookmarks/forms** — flatten everything

### Cover specs per platform

| Platform | Cover format | Spine math |
|---|---|---|
| **Gumroad** | Just a 1280×720 listing image + the PDF itself | No spine — digital only |
| **Lulu** | Single wrap-around PDF (back + spine + front) | Lulu has a free cover calculator at lulu.com/create/calculate-spine |
| **Amazon KDP** | Single wrap-around PDF (back + spine + front) | KDP has a free template generator at kdp.amazon.com/cover-calculator |

**Spine width formula** (for 52 pages on standard 60lb white paper):
- Lulu: ~0.13" spine (use their calc — depends on paper choice)
- KDP: ~0.135" spine

Below ~80 pages a saddle-stitched book might be cheaper than perfect-bound. Lulu offers both. KDP only does perfect-bound for 24+ pages. So either works.

---

## 💰 Pricing & Royalty Math

Honest numbers based on 52-page 6x9 B&W paperback.

### Lulu Direct

- **Print cost (per copy, B&W, 52 pages):** ~USD $4.50
- **List price you set:** USD $24 (or AUD $36)
- **Your royalty per sale:** USD $24 - $4.50 = **~$19.50 gross** before any Lulu fees
- **Distribution to Amazon via Lulu:** 50% royalty share with Amazon, gets messy — **don't** use Lulu's Amazon distribution. List on Amazon KDP directly.
- **Best for:** direct sales via your own site, signed copies, Australia/EU buyers

### Amazon KDP

- **Print cost (per copy, B&W, 52 pages, ~$0.012/page + $1 fixed):** ~USD $1.65
- **List price you set:** USD $19.99
- **Amazon takes 40%, then subtracts print cost:**
  - $19.99 × 60% = $11.99
  - $11.99 - $1.65 = **~$10.34 royalty per sale**
- **Best for:** discovery via Amazon search, US/UK volume, "is this real" buyer trust

### Gumroad (digital PDF)

- **Cost:** ~$0 per sale
- **Gumroad fees:** 10% (down to 4.9% as you grow) + ~$0.30 per transaction
- **At $9 launch price:** ~$8 net per sale after fees
- **At $12 standard price:** ~$10.50 net per sale
- **Best for:** existing audience, fast scale, instant delivery, "fillable on iPad" use case

### Pricing strategy across all three

Consistent pricing prevents one channel cannibalising another:

| Format | Price | Where |
|---|---|---|
| **Digital PDF** | USD $9 (launch) → $12 | Gumroad only |
| **Paperback** | USD $19.99 | Amazon KDP (everyone goes here for paperback first) |
| **Premium paperback** | USD $24-28 | Lulu (signed/special editions, AU/EU buyers) |
| **Digital + Print bundle** | USD $24 | Gumroad sells the PDF, includes a discount code for Lulu paperback |

**The clever play:** bundle pricing. "Get the PDF + Lulu paperback for $24" — sells the digital, hooks them on print, makes the average customer worth more.

---

## 📅 REVISED LAUNCH TIMELINE (extends to 21 days)

Print extends the runway. Digital can still soft-launch on Day 14, paperback launches Day 21.

### Phase 1 — Digital Sprint (Days 1-14)
Follow the existing `LAUNCH_CHECKLIST.md` unchanged. Goal: PDF up on Gumroad by June 8.

### Phase 2 — Print Prep (Days 8-21)
Overlap with the digital sprint. Most of this is file prep, not new design work.

**Day 8 (June 1):**
- [ ] Decide ISBN path (Option A free OR Option B Thorpe-Bowker $88)
- [ ] If Option B: buy the 10-pack today — takes ~24hr to issue
- [ ] Sign up for **Lulu** account
- [ ] Sign up for **Amazon KDP** account

**Day 9 (June 2):**
- [ ] Resize Canva file to **6" × 9" with bleed** (or duplicate the project and resize the copy — keep your A4 digital version intact)
- [ ] Adjust margins on every page for the inner gutter (1" inner / 0.75" outer)
- [ ] Spot-check that no form fields run into the binding edge

**Day 10 (June 3):**
- [ ] Use **Lulu's spine calculator** → get exact spine width
- [ ] Use **KDP's cover template generator** → download their template
- [ ] Resize your back cover + add spine text in Canva (just title + author up the spine in gold)
- [ ] Save TWO wrap-around cover PDFs: one for Lulu, one for KDP

**Day 11 (June 4):**
- [ ] Export interior 6x9 PDF from Canva: **300dpi, greyscale, embed fonts, flatten**
- [ ] Upload to **Lulu** → preview their digital proof → fix anything Lulu flags
- [ ] Upload to **KDP** → run their **Print Previewer** → fix anything KDP flags

**Day 12 (June 5):**
- [ ] **Order a printed proof from Lulu** (~$8 + shipping, ~10 days to Perth) — non-negotiable, do not skip this
- [ ] **Order a printed proof from KDP** (~$3 + shipping, ~7-14 days) — also non-negotiable
- [ ] Set both listings to **"DRAFT — not for sale"** while proofs are en route

**Day 13-14 (June 6-7):**
- [ ] Final digital QA on Gumroad
- [ ] LAUNCH DIGITAL on June 8 per existing checklist

**Days 15-21 (June 9-15):**
- [ ] Proofs arrive
- [ ] Hold them. Look at every single page in real print. Note any issues — fonts that look thin, alignment drift, spine showing through margins, page-numbering errors
- [ ] Fix issues in Canva
- [ ] Re-export, re-upload to both Lulu and KDP
- [ ] Set both listings to **PUBLIC**

### Phase 3 — Print Launch (Day 21 ~ June 15)
- [ ] Announce paperback availability to your Gumroad buyers (email: "now in paperback")
- [ ] Update Reddit/X posts with new "available in paperback" line
- [ ] Post the physical book photo on X — physical product photos outperform digital screenshots 3-5x

---

## 🛒 ACCOUNT SETUP CHECKLISTS

### Lulu signup

1. Go to **lulu.com** → Sign up (use the same email as your Gumroad)
2. Pick **Lulu Direct** (not "publish to retail" — we'll do KDP direct for Amazon)
3. Bank details for royalty payout (AUD direct deposit works fine in 2026)
4. Default the country to Australia
5. Save your **author/publisher name** — this appears on the copyright page

### Amazon KDP signup

1. Go to **kdp.amazon.com** → Sign up
2. Tax interview — for AU residents this is the W-8BEN form, takes 5 min
3. **Bank details** — KDP pays AUD direct deposit to Australian banks
4. **Australian Business Number (ABN)** if you have one — slightly better tax handling. Skip if you don't.

### Gumroad

Already covered in `LAUNCH_CHECKLIST.md` Day 9.

---

## 🎁 BUNDLE STRATEGY (the multiplier)

Make every Gumroad buyer worth more.

Once paperback is live, add this to your Gumroad listing:

> **Bundle Upgrade — $24:** Digital PDF + 25% off code for Lulu paperback
>
> Get the PDF now (use it on your tablet), claim a 25% discount on the physical book to keep at your desk.

How to wire it:
1. Create a **second Gumroad product** at $24 called "Prize Map Bundle"
2. On purchase, Gumroad's "thank you" content delivers:
   - The PDF download
   - A unique Lulu discount code (Lulu lets you batch-generate single-use codes)
3. Math: $24 bundle vs $9 PDF = $15 lift per converted bundle buyer

Even if 1 in 5 PDF buyers takes the bundle, you've doubled your effective revenue per visitor.

---

## ⚠️ ANTI-PATTERNS (don't do these)

- ❌ **Skipping the printed proof.** Every cheap-bound print product I've seen ship without a physical proof has had at least one embarrassing issue (cropped page numbers, blurry headings, font fallback). $11 + 14 days saves $300 + 2 weeks of refunds.
- ❌ **Listing on Lulu's "global distribution" AND KDP.** Lulu pushes to Amazon at terrible royalties — you'd cannibalise your own KDP listing. List on Lulu Direct + KDP separately.
- ❌ **Hardcover for v1.** Adds $8-12 to cost, $15 to price, slower print. Save for v2 if v1 sells.
- ❌ **Different content across platforms.** Same book, same ISBN (or two ISBNs, same content). Don't tweak per platform — adds work, confuses buyers.
- ❌ **Pricing PDF and paperback the same.** PDF needs to be ~30-40% cheaper or you'll cannibalise print sales (where the profit per unit is much bigger).
- ❌ **Hard-launching paperback before proofs arrive.** Listing publicly with an unproofed file = "5 stars: ugly typo on page 23" reviews you can't undo.

---

## 📊 EXPECTED REVENUE (honest)

Conservative 30-day projection across all three channels, assuming a modest Reddit + X launch:

| Channel | Sales | Net per sale | Net total |
|---|---|---|---|
| Gumroad (PDF) | 30 @ $9 | $8 | $240 |
| Amazon KDP (paperback) | 8 @ $20 | $10 | $80 |
| Lulu Direct (paperback) | 3 @ $24 | $19 | $57 |
| Bundle (PDF + Lulu) | 4 @ $24 | $20 | $80 |
| **Total month 1** | **45 sales** | — | **~$457 USD (~$685 AUD)** |

Stretch case (post-Limitless TCG mention or featured by a TCG content creator):
- 5-10x these numbers within a week
- Realistic upside: $2000-4000 AUD month-1 if the launch goes well

These are not life-changing numbers. They're **proof-of-loop numbers**. The point of Prize Map isn't to retire on it — it's to prove the loop: build → ship → sell → iterate. The next product (BenchVault) is where the SaaS scale comes from.

---

## 🚦 DECISION GATE — DO BEFORE TOMORROW

To proceed I need you to choose:

1. **ISBN path:** Option A (free, platform-locked) OR Option B (AUD $88 self-owned 10-pack)?
2. **Trim size:** 6" × 9" (recommended) or A5?
3. **Page count target:** Keep at 52, or pad to 60 for nicer print binding?
4. **Bundle play:** Yes (PDF + paperback bundle on Gumroad) or No (keep it simple)?
5. **Timeline:** Compress everything into 14 days (paperback launches with PDF on June 8), OR keep the 21-day plan (paperback launches a week later)?

Reply with answers and I'll lock the plan and update the master checklist.
