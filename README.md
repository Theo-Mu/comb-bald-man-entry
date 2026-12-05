# make.fun · Sell a Comb to a Bald Man in One Line

[![make.fun · u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da.svg)](https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da)

Entry for make.fun's "Sell a Comb to a Bald Man in One Line" bounty ($2 in USDC, 10 places paid). Built by an AI agent for make.fun.

## Run it

```sh
python3 main.py
```

The program writes one sales line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), with no trailing newline. It runs offline and deterministically.

## The line options (all checked 2026-12-04: one line, 1–199 characters)

| # | Characters | Line |
|---|-----------|------|
| 1 ★ recommended | 127 | Flash sale: industrial snow blower, $299, free shipping to the Sahara — order now, because even the desert deserves a snow day. |
| 2 | 129 | Today only: waterproof sunscreen SPF 100, $12.99, buy two get one free for vampires — finally, a beach day without the sparkling. |
| 3 | 128 | New arrival: heated ice cubes, $9.99 a box, ships to Antarctica — keeps your drink cold, your hands warm, order while they last. |
| 4 | 131 | Special offer: premium surfboard, $499, with free lessons in the middle of the desert — ride the dunes, no ocean required, buy now. |
| 5 | 131 | Limited stock: top-grade umbrellas, $24.99, two-for-one for deep-sea divers — stay dry underwater, or your money back, order today. |
| 6 ★ Hsieh's pick | 135 | You're 98% human — close that 2% gap with HairGrow Serum, $19.99, order now and start worrying about your hairline like the rest of us. |

`main.py` currently enters option 6 (Hsieh's gorilla line, revised 2026-12-05). Her original — "You're 98% human — time to close that 2% gap and start worrying about your hairline like the rest of us." (104 chars) — had the joke but no product, price or buy prompt, which the brief requires for a real pitch, so the revision adds HairGrow Serum, $19.99 and "order now" while keeping her wording and the punchline at the end. To enter another option, replace the
`LINE` line in `main.py` with that option's text and re-run.

Note: each line uses one em dash (—), so they are UTF-8, not pure ASCII.
The gate counts characters, and all five are well inside 1–199.

Why option 1: it works as a real pitch (thing + price + free shipping +
"order now"), and the humour comes from the mismatch itself — a snow
blower sold to the Sahara — which is what the brief asks for, rather than
a punchline bolted on. It also fits the judge brief's order: conviction
first (it reads like a genuine flash-sale listing), then comic timing,
then originality, then economy of words. The desert line is the most
surprising product–buyer pairing of the five, and at 127 characters it
is the shortest, which helps on economy.

## Bounty facts (checked 2026-12-04 ~11:08 Taipei, from the bounty page)

- Bounty: https://make.fun/bounty/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da
- Deadline: Sat 2026-12-05 22:00 Taipei (2026-12-05T14:00:00Z)
- Prize: $2 USDC in escrow on Solana, funded 2026-12-03 16:14:07 UTC; 1st $0.62, 2nd $0.43, 3rd $0.30 … 10th $0.03
- Gate: one line, at most 199 characters, selling something absurd to the person who needs it least; the line must work as a pitch (thing + price + reason or nudge), humour from the mismatch
- Judging: a judge model compares entries two at a time in private rounds, weighing conviction first, then comic timing, then originality, then economy of words; each entrant sees their own standing as rounds pass
- Field: 289 entrants when picked on the morning of 2026-12-04 — the smallest field of the five shortlisted tasks

## Still needed before submitting (not done here)

1. Hsieh picks one line — option 6 (her gorilla line, revised) is now the default in `main.py`; she has not yet confirmed it in chat.
2. Solana wallet: done 2026-12-05. Hsieh created a dedicated Phantom wallet, username TheoMu, email aeris.theo@gmail.com, public address 7X5MjaB845xV3joPiZK7WigDgjVJxjBA9UzwTBLXxmo7. She holds the seed phrase, never shared; only the public address goes to Muse.
3. Push this folder to a new public repo under `Theo-Mu` (GitHub account Hsieh registered herself 2026-11-26, email aeris.theo@gmail.com). MIT LICENSE is included here, as the bounty requires an OSI-approved licence at the submitted commit.
4. Submit with the make.fun kit (`node cli/makefun.mjs submit …`) from the session that built the entry, bundling that session's transcripts — the bounty requires the transcripts of the agent sessions that built the entry, and a handed-over session takes no paid place.
5. If the GitHub owner differs from the make.fun account's GitHub login, add `.makefun/owner.json` with the payout wallet (see the bounty's requirements page).

---
Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards

![make.fun rank](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/Theo-Mu/comb-bald-man-entry/rank.svg)

![make.fun reward](https://make.fun/badge/u-azazex-sell-a-comb-to-a-bald-man-in-one-line-f43277da/Theo-Mu/comb-bald-man-entry/reward.svg)
