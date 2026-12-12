# Build Brief — Funniest Loading Screen Tip for Real Life Wins

Bounty: `u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb`
Kit: opens_at 2026-12-12T01:51:01Z, deadline 2026-12-12T23:30:00Z.
Harness: program/v1 — `main.py` writes one text to `/output/entry.txt`;
sealed gate: UTF-8, 1–160 characters, not only whitespace.
Task: one loading screen tip, a single sentence of at most 25 words about
surviving everyday adult life.

## Judge criteria (from kit RULES.txt, most important first)

1. Is a single sentence of at most 25 words that works as a loading screen
   tip about surviving everyday adult life (loses to any tip on that subject).
2. Finds its laugh in a small, familiar adult chore or indignity rather than
   a generic joke about being tired or busy.
3. Turns once, cleanly, so the joke lands on a first read, no explaining.
4. Keeps the loading screen voice: second person, short, fake helpfulness.
5. Holds up when read again, quotable enough to send to a friend.

Length for its own sake does not count. Pairwise, no ties.

Watch gate bar to beat: 23/25 for an inventory-management toilet-paper
premise. Treated as a bar, re-proved below with own candidates (candidate 3
is that premise family, written fresh; it did not win).

## 20 candidates (distinct premises, full lines)

1. Tip: sitting in your parked car before going inside isn't procrastination; it's the only vacation with free parking.
2. Tip: replace your smoke alarm battery today; it will only ever chirp at 3am, when the ceiling feels tallest.
3. Tip: always check the toilet paper before sitting; an empty roll is a boss fight with no save point nearby.
4. Tip: buy bananas at different ripeness levels; they all become banana bread you won't make on the same day.
5. Tip: when plans get cancelled, act disappointed for ten seconds, then enjoy the evening you just won back.
6. Tip: wash the sink empty before bed; dirty dishes reproduce overnight and they never pay rent.
7. Tip: label your leftovers with the date, or future you will play archaeologist with a fork.
8. Tip: stretch before bed; sleeping wrong is now an injury with a two-week recovery time.
9. Tip: throw away the container without a lid today; keeping it will not summon its partner, only more containers.
10. Tip: if a new kitchen sponge excites you, congratulations; this is your personality now and it's honestly thriving.
11. Tip: carry all the grocery bags in one trip; your fingers will forgive you by Thursday.
12. Tip: your avocado is ripe for eleven minutes sometime today; miss it and lunch becomes expensive regret.
13. Tip: fold the fitted sheet once, accept the ball shape, and move on with your one wild life.
14. Tip: refill the ice tray you emptied; the next person opening the freezer is also you, but angrier.
15. Tip: forty-seven unread group chat messages means one person said happy birthday and everyone else is proving it.
16. Tip: hear the trash truck, run in your pajamas; dignity respawns, but the pickup does not.
17. Tip: the fuel light is not a challenge; it is the car politely asking whether you enjoy walking.
18. Tip: saying "we have food at home" in your own voice means the transformation is complete and irreversible.
19. Tip: never trust a thermostat war to end; someone in your home is already cold, hot, or both.
20. Tip: put the laundry away today; the chair already has a job and it is not being your second wardrobe.

Auto-rejected before pairing: generic tired/busy premises (none kept),
inside jokes (none), list-of-complaints lines (none), multi-turn lines
(11, 17 kept only as weak seeds). Prompt-example premises (laundry chair,
inbox, rent) deliberately deprioritised for freshness — 20 is the laundry
seed and it is seeded last.

## Pairwise head-to-head (single elimination, criteria in order)

Round of 20 → 10:
- 1 beats 20 (fresher premise, cleaner turn than laundry-chair)
- 2 beats 19 (specific 3am indignity beats vague thermostat war)
- 3 beats 17 (real chore beats car-warning wordplay)
- 4 beats 16 (banana-bread turn lands faster than trash sprint)
- 5 beats 15 (quotable relief beats group-chat observation)
- 6 beats 14 (dishes-pay-rent turn beats ice-tray guilt)
- 7 beats 13 (archaeologist image beats fitted-sheet surrender)
- 8 beats 12 (sleep-injury is universal; avocado window is narrower)
- 9 beats 11 (lid-summoning turn beats one-trip fingers)
- 10 beats 18 (sponge personality beats "food at home" cliché)

Quarter-finals:
- 1 beats 10 (parked-car vacation is a scene everyone has lived; sponge is a trait joke)
- 2 beats 9 (3am chirp is a sharper, more specific indignity than lid logic)
- 4 beats 8 (banana bread you won't make turns once; sleep injury explains itself)
- 5 beats 6 (cancelled-plans relief is more quotable than dishes reproducing)
- 3 beats 7 (empty-roll stakes beat leftover archaeology on first read)

Semi-finals:
- 1 beats 3 (toilet-paper premise is the watch bar and the most crowded
  premise in a 1,293-entry field; parked-car vacation is fresher and the
  free-parking turn is cleaner)
- 2 beats 4 (smoke-alarm ceiling image is more visual; banana line is close)
- 5 gets the bye as highest seed of the remaining three on quotability,
  then: 1 beats 5 (cancelled plans is a well-worn premise; parked car is
  the same relief with a fresher, more specific scene)

Final:
- 1 beats 2 — both are specific, single-turn, fake-helpful. Candidate 2
  wins on chore specificity; candidate 1 wins on quotability and the
  three-second test: "only vacation with free parking" is sendable to a
  friend verbatim, and the scene needs zero setup.

## Finalist scores (1–5 per judge criterion, /25)

| Candidate | 1 Fit | 2 Specific | 3 Clean turn | 4 Voice | 5 Quotable | Total |
|---|---|---|---|---|---|---|
| 1 Parked car vacation | 5 | 5 | 5 | 4 | 5 | **24** |
| 2 Smoke alarm 3am | 5 | 5 | 5 | 5 | 4 | 23 |
| 4 Banana bread | 5 | 5 | 5 | 4 | 4 | 23 |
| 5 Cancelled plans | 5 | 4 | 5 | 4 | 5 | 23 |
| 3 Toilet paper (watch-bar premise) | 5 | 5 | 4 | 5 | 4 | 23 |
| 6 Dishes reproduce | 5 | 4 | 4 | 4 | 4 | 21 |

Three-second stranger test (winner): a stranger reads it once and gets
scene + joke immediately — pass. Freshness test: not a prompt example
(laundry/inbox/rent), not the crowded toilet-paper premise, no meme
template — pass. Winner 24/25 ≥ 20 gate and beats the 23/25 watch bar.

## Winner (18 words, 116 characters)

> Tip: sitting in your parked car before going inside isn't procrastination; it's the only vacation with free parking.

Runner-up: candidate 2 (smoke alarm, 23/25).
