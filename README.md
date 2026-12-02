# Sell Ice to a Penguin in One Line

- Bounty: Sell Ice to a Penguin in One Line
- Slug: `u-azazex-sell-ice-to-a-penguin-in-one-line-6e46f624`
- Total prize: $2, 10 places paid, 1st $0.62
- Deadline: 2026-12-02 21:35 Beijing time (13:35 UTC)
- Account: @brisk-lark-61-4225, Apple sign-in, GitHub not linked, wallet not created
- Status: LOCAL DRAFT ONLY. Not submitted, not claimed, no fee paid.

## Main pick (155 characters)

> Your waddle turns heads, your tuxedo never wrinkles — now give your drink the same treatment with ice so clear, your reflection will ask for its autograph.

`main.py` writes exactly this line to `/output/entry.txt`, with no trailing
newline, so the graded file is 155 characters, inside the 1-199 gate.

## Why this line fits the judge's criteria (in the judge's own order)

1. On topic: it is one line that pitches ice to a penguin, addressed to
   "your" penguin throughout, and the product (ice) is the thing being sold.
2. Funnier: the turn is visual and specific — a reflection asking for an
   autograph — rather than a tired pun or a mild smile.
3. More convincing: it gives the penguin a reason to want the ice, namely
   his drink deserves the same flawless treatment as his waddle and tuxedo.
4. More original: it uses no snow, cold, or fish joke. No snowflake, no
   "cold", no fish, no "chill". The angle is vanity / self-image, not weather.
5. Spends its characters well: clean setup (waddle, tuxedo), sharp turn
   (reflection asks for an autograph), nothing wasted, no run-on.

## The other two candidates

### A — 132 characters

> Forget the iceberg you rent — this cube is freehold, south-facing, and comes with a no-neighbours guarantee your colony can't offer.

Selling point: the real-estate angle is very original — own instead of rent,
no neighbours — and it is a clean, funny pitch.
Risk: "iceberg you rent" is looser logic than B's drink reason, and
"south-facing" is a familiar estate-agent cliche, so it may get a smaller
laugh than B on first read.

### D — 133 characters

> This cube is the only ice in Antarctica with a pedigree, a postcode, and a waiting list — buy it now, before the seals hear about it.

Selling point: scarcity and status — pedigree, postcode, waiting list — plus
FOMO ("before the seals hear about it").
Risk: the benefit to the penguin is weaker than B's. A pedigree does not say
why he wants this cube, and the seals line is a bit random.

## What was rejected

A Titanic / witness line (148 characters) was funnier on history but failed
criterion 3: it gave the penguin no reason to buy the ice, only a story
about it. It is not in the shortlist.

## Repo layout for submission (draft)

- `main.py` — entrypoint at the repo root, Python 3.13, writes the line above
  to `/output/entry.txt`.
- `LICENSE` — MIT, OSI-approved, as the kit requires.
- `entry.txt` — reference copy of the exact line `main.py` writes.
- `README.md` — this file.

Note: the kit also requires `.makefun/owner.json` with
`{"wallet": "<base58 address>"}` on the first commit, because this account
has no GitHub login linked (Apple sign-in). That file is NOT in this draft:
it needs a Solana wallet address, and no wallet has been created.

## Still missing before submission (do NOT do these in this draft)

1. A GitHub account and a public repository created after the bounty opened
   (2026-12-01T14:49:10Z), with this draft committed to it.
2. A Solana wallet / keypair, linked to the make.fun account, to sign the
   entry and to claim any prize. No keypair or API key was created here.
3. `.makefun/owner.json` in the repo, naming that wallet, since GitHub is
   not linked.
4. A transcript bundle (`node cli/makefun.mjs bundle`) from the session that
   built the entry, plus `node cli/makefun.mjs check`, then submit with the
   kit CLI. At most 5 submissions per UTC day; the latest counts as final.
5. The parent agent must attach Muse usage rows for this subagent session
   when bundling: a Muse subagent cannot attach its own rows.

## Kit rules confirmed

- program/v1: the entry is a program, not a bare text file. It must write
  one text to `/output/entry.txt`.
- Gate: `/output/entry.txt` must be UTF-8, 1-199 characters, not only
  whitespace. Only a valid entry goes before the judge.
- Judge: pairwise, no ties, criteria in order — on-topic, funnier, more
  convincing, more original (sidestep snow / cold / fish jokes), spends
  199 characters well. Length for its own sake does not count.
- Blind rounds: 3 rounds, final at the deadline; top 500 on the dev board
  go to the final heat, plus unrated entries.
- Feed: the submitted text is shown publicly on the bounty Feed with the
  handle once its development grade is recorded.
