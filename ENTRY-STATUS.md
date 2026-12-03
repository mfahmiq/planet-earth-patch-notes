# ENTRY-STATUS.md — Planet Earth v2.0 Patch Notes

- **Bounty:** `u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c`
- **Deadline:** 2026-12-05T14:30Z
- **Entry fee:** none (free)
- **Status:** built, verified locally — NOT pushed, NOT submitted (submit HELD until Fahmi says "lanjut" in plain words)
- **Repo (planned):** mfahmiq/planet-earth-patch-notes

## Judge brief (published, weight order)

1. Reads as a genuine patch note for Planet Earth v2.0 (change / fix / regression / known issue).
2. Earns a real laugh, through a specific surprise rather than a broad or borrowed joke.
3. Has a sharp idea underneath it, recasting something true and mildly annoying about the world as a software change.
4. Keeps a straight engineer's face — changelog entry, not stand-up routine.
5. Lands inside one line, spending its words on the turn rather than on setup or explanation.

## Candidates (16, genuinely different angles)

| # | Angle / Earth system | Candidate text | Chars |
|---|---|---|---|
| 1 | Timekeeping — daylight saving | Removed daylight saving time: clocks no longer spring forward and fall back; users reported losing an hour twice a year for no reason. | 134 |
| 2 | Astronomy — Moon drift | Known issue: the Moon is drifting away at 3.8 cm per year. No fix planned; it has been doing this for 4.5 billion years. | 120 |
| 3 | Biology — sleep doesn't restore | Fixed: 8 hours of sleep now restores energy as documented; previously returned only 40% and left users tired. | 109 |
| 4 | Ecology — mosquitoes removed, reverted | Removed mosquitoes in 2.0.0. Reverted in 2.0.1 after the food chain filed a complaint. | 86 |
| 5 | Household — dryer eats socks | Fixed: dryers no longer consume one sock per cycle; all missing socks will be returned in v2.1. | 95 |
| 6 | Networking — Wi-Fi behind one wall | Known issue: Wi-Fi drops to zero behind exactly one wall. Root cause under investigation since 1997. | 100 |
| 7 | Calendar — Mondays at half speed | Fixed: Mondays now load at normal speed; users reported the first day of the week running at half speed. | 104 |
| 8 | Weather — forecast accuracy | Fixed: weather forecast accuracy improved from 50% to 51%. | 58 |
| 9 | Biology — coffee as boot dependency | Fixed: humans no longer require coffee to boot. (Reverted in 2.0.1: see incident #4721.) | 88 |
| 10 | Astronomy — Sun's eventual expansion | Known issue: the Sun will expand and consume the planet in ~5 billion years. Fix scheduled for a later release. | 111 |
| 11 | Transport — traffic despawns | Fixed: traffic now despawns when no players are nearby; rush hour should no longer render on empty roads. | 105 |
| 12 | Biology — knees pop on standing | Fixed: knees no longer make an audible pop when standing up after sitting for more than 30 minutes. | 99 |
| 13 | Weather — rain falls sideways | Fixed: rain no longer falls sideways during storms; wind now respects the vertical axis. | 88 |
| 14 | Seasons — spring arrives late | Fixed: seasons now change on schedule; spring was previously 3 weeks late in most regions. | 90 |
| 15 | Physics — dropped objects under furniture | Fixed: objects dropped on carpet no longer bounce directly underneath the furniture. | 84 |
| 16 | Biology — humans skip the tutorial | Fixed: humans now spawn with the tutorial enabled; previously 80% skipped it and got stuck on level 1. | 102 |

All 16 are single-line, valid UTF-8, 1–180 chars (verified by character count).

## Internal pairwise tournament

Candidates compared 2 at a time against the judge brief criteria IN WEIGHT ORDER; the first criterion where they differ decides, unless a later one differs by much more.

### Round 1 (8 matches)

- **M1: #1 DST vs #2 Moon — winner #2 Moon.** Both read as genuine patch notes (criterion 1, tied). On criterion 2, the Moon's specific fact (3.8 cm/year, 4.5 billion years of doing it) is a sharper, more specific surprise than the well-worn daylight-saving complaint, which is a broad joke many people have made.
- **M2: #3 Sleep vs #4 Mosquitoes — winner #4 Mosquitoes.** Both are true annoyances recast as fixes (criterion 3, close). On criterion 2, "the food chain filed a complaint" is a concrete, unexpected turn; "sleep returned only 40%" is relatable but its punch is flatter and more expected.
- **M3: #5 Dryer socks vs #6 Wi-Fi — winner #5 Dryer socks.** Wi-Fi's "under investigation since 1997" is dry and good, but on criterion 2 the dryer promising to *return* all missing socks in v2.1 is the more specific surprise; Wi-Fi is a complaint many have already phrased, dryer socks as a scheduled restitution is fresher.
- **M4: #7 Mondays vs #8 Forecast — winner #8 Forecast.** Mondays at half speed is a broad, borrowed joke (criterion 2 weak). Forecast's "50% to 51%" is a tiny, precise, straight-faced improvement — criterion 4 (straight engineer's face) and criterion 5 (economy) both clearly better.
- **M5: #9 Coffee vs #10 Sun — winner #10 Sun.** Coffee-as-boot-dependency is a decent gamer-style joke, but on criterion 3 the Sun's known issue recasts a cosmic, true fact (the planet's eventual end) as a ticket deferred to "a later release" — a bigger, sharper idea with a drier face.
- **M6: #11 Traffic vs #12 Knees — winner #12 Knees.** Traffic despawning is a clever game-logic line, but on criterion 2 the audible knee pop is a more specific, personal surprise; on criterion 3 it recasts aging as a sound bug, which lands more directly than the traffic observation.
- **M7: #13 Rain vs #14 Seasons — winner #14 Seasons.** Rain falling sideways is a familiar observation with a thin turn. Spring arriving 3 weeks late as a scheduling bug is a sharper recasting of a true, mildly annoying fact (criterion 3), with a straighter face.
- **M8: #15 Dropped objects vs #16 Tutorial — winner #16 Tutorial.** Dropped objects bouncing under furniture is relatable but its turn is weak (criterion 2). Humans spawning with the tutorial enabled — and 80% skipping it — is a sharper idea (criterion 3) that explains a lot about the world in one line.

### Quarter-finals (4 matches)

- **Q1: #2 Moon vs #4 Mosquitoes — winner #4 Mosquitoes.** Both keep a straight face and both name a real fact. On criterion 2, "the food chain filed a complaint" is a bigger, more specific laugh than the Moon's dry drift; the Moon line's humour is mostly scale, the mosquitoes line's is a surprise turn.
- **Q2: #5 Dryer socks vs #8 Forecast — winner #5 Dryer socks.** Forecast is the driest line in the field, but on criterion 2 the dryer socks line earns the bigger laugh: missing socks being *returned in v2.1* is a specific surprise, while "50% to 51%" is a one-note precision gag with a smaller payoff.
- **Q3: #10 Sun vs #12 Knees — winner #10 Sun.** Knees is relatable, but on criterion 3 the Sun recasts the planet's actual eventual fate as a deferred ticket — a much sharper idea — and on criterion 2 "fix scheduled for a later release" is the drier, bigger laugh.
- **Q4: #14 Seasons vs #16 Tutorial — winner #16 Tutorial.** Spring arriving late is a mild scheduling joke. The tutorial line recasts human behaviour itself as a skipped onboarding flow (criterion 3, clearly stronger) and its 80% figure gives it a specific surprise (criterion 2).

### Semi-finals (2 matches)

- **S1: #4 Mosquitoes vs #5 Dryer socks — winner #4 Mosquitoes.** The closest match of the tournament. Both are household-scale fixes with a restitution twist. On criterion 2, "the food chain filed a complaint" beats "socks will be returned in v2.1": the complaint is an unexpected actor entering the story, while the sock return is a promised fix with a slightly softer punch. On criterion 3, mosquitoes recasts an ecological fact (everything eats mosquitoes) as a bug-report revert; the dryer line recasts only a household mystery. Mosquitoes wins by a hair.
- **S2: #10 Sun vs #16 Tutorial — winner #10 Sun.** The tutorial line is sharp, but on criterion 2 the Sun's "fix scheduled for a later release" is the drier laugh, and on criterion 4 it keeps the straightest face in the field — a cosmic known issue filed like a low-priority ticket.

### Final

- **F: #4 Mosquitoes vs #10 Sun — winner #4 Mosquitoes (CHAMPION).** Both are perfectly straight-faced (criterion 4, tied) and both recast a true fact as a software change (criterion 3, close). The decider is criterion 2: "the food chain filed a complaint" is a specific, surprising turn no other entry in the field has — an ecosystem objecting through the proper channels — while the Sun's joke leans on scale and a familiar "later release" deferral format. The mosquitoes line also spends its words better (criterion 5): 86 characters, every one of them on the turn.

## Champion

> Removed mosquitoes in 2.0.0. Reverted in 2.0.1 after the food chain filed a complaint.

86 characters, single line, valid UTF-8.

## Verification notes

- `python3 main.py` run twice with `MAKEFUN_OUTPUT_DIR` set to temp dirs (`/tmp/pe-verify1`, `/tmp/pe-verify2`): both outputs byte-identical (`cmp` clean, IDENTICAL), both printed the champion line to stdout.
- Char count of `entry.txt`: 86 bytes / 86 chars (within 1–180); single line (no newline); valid UTF-8; content matches the ENTRY constant in main.py exactly.
- Files in this repo: `main.py`, `README.md`, `LICENSE` (MIT, SPDX-License-Identifier: MIT), `.makefun/owner.json` (wallet `EmxMs7b4c1ZWGwU24Qzau6Wv3bFBNjTqKpYcS9kRYWLX`), `ENTRY-STATUS.md`.
- All entry files were written with the agent's write/edit tools (no shell heredocs/redirects).
