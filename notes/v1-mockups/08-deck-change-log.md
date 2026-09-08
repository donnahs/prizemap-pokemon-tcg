# 08 — Deck Change Log

**Purpose:** Track every deck change you make, why, and whether it worked.
**Fill time:** 2 min per change.
**Use case:** "I keep cutting and adding the same card. Was it ever the right call?"
**Frequency:** Every meaningful deck change.
**Page layout:** Table-style, multiple entries per page.

---

## ASCII MOCKUP (one page = ~8 entries)

```
┌────────────────────────────────────────────────────────────────────────┐
│  DECK CHANGE LOG — Deck: _________________________________              │
├────────────────────────────────────────────────────────────────────────┤
│                                                                        │
│ ┌──────┬─────────────┬─────────────┬────────────────┬──────────────┐ │
│ │ DATE │   ADDED     │   REMOVED   │  REASON FOR    │   VERDICT    │ │
│ │      │  (card +qty)│  (card +qty)│   CHANGE       │  AFTER TEST  │ │
│ ├──────┼─────────────┼─────────────┼────────────────┼──────────────┤ │
│ │      │             │             │                │ ☐ Keep       │ │
│ │      │             │             │                │ ☐ Revert     │ │
│ │      │             │             │                │ ☐ More tests │ │
│ │ //   │             │             │                │              │ │
│ │      │             │             │                │ Games: __    │ │
│ │      │             │             │                │ Win rate: __%│ │
│ ├──────┼─────────────┼─────────────┼────────────────┼──────────────┤ │
│ │      │             │             │                │ ☐ Keep       │ │
│ │      │             │             │                │ ☐ Revert     │ │
│ │      │             │             │                │ ☐ More tests │ │
│ ├──────┼─────────────┼─────────────┼────────────────┼──────────────┤ │
│ │      │             │             │                │              │ │
│ │      │             │             │                │              │ │
│ │      │             │             │                │              │ │
│ ├──────┼─────────────┼─────────────┼────────────────┼──────────────┤ │
│ │ ... ~5 more rows ...                                              │ │
│ └──────┴─────────────┴─────────────┴────────────────┴──────────────┘ │
│                                                                        │
│  ── CHANGE PATTERNS (page-end synthesis) ──                            │
│                                                                        │
│  Card I keep adding AND removing: ______________________________       │
│  → Likely a real decision point. Make it. Don't churn.                 │
│                                                                        │
│  Change I made on tilt I now regret: ___________________________       │
│  → Note for "don't change deck after a tilt loss".                    │
│                                                                        │
│  Best change this period: ______________________________________       │
│  Worst change this period: _____________________________________       │
│                                                                        │
│  Current list confidence (1-10): __                                    │
│                                                                        │
└────────────────────────────────────────────────────────────────────────┘
```

---

## Why this works

- **Reason for change** field forces you to articulate the *hypothesis* before testing it
- **Sample size minimum** built into verdict — can't decide "keep/revert" without games count
- **"Card I keep adding AND removing"** is the killer insight — flags decision-paralysis cards
- **"Change made on tilt"** zone catches one of the biggest competitive TCG anti-patterns

---

## Field count: 5 columns × ~8 rows + 5 synthesis fields
## Fill time: 2 min per change entry

---

## Page distribution in v1.0 PDF
2 pages = ~16 changes. Realistic for serious testers over 2-3 months.

---

## Open questions for Matt

1. **Should this be deck-specific or universal?** — if Matt plays 2 decks, do they share a log or have separate logs? Vote: one log per deck. Add a deck-name header.
2. **"Card I keep adding AND removing"** — could be replaced with a more general "indecision tracker" but the specific framing is more useful. Vote: keep specific.
3. **Sample size minimum** — should I enforce a "no verdict before 5 games" rule? Vote: yes, suggest 5+ in instructions but don't hard-block.
