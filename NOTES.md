# NOTES — One-Line Recipe for the Perfect Bowl of Ramen

Slug: u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636
Deadline: 2026-12-28T15:50Z · Reward $2, ten places · entry_fee: none in kit/req
Gate: /output/entry.txt UTF-8, 1–200 characters, not only whitespace.
Deliverable: main.py (repo root) writes the one line to /output/entry.txt.

## Scoring map (judge brief, most important first)

- C1 Completeness: broth + noodles + tare/seasoning + toppings + one memorable
  trick, all named. A line that is not such a recipe loses to any that is.
- C2 Cookable as written tonight: how broth is built, noodle cook time, what
  seasons it — concrete quantities/times beat adjectives.
- C3 One memorable trick: specific and surprising, the detail worth remembering.
- C4 Single sentence, one line, no title/list/explanation after it.
- C5 No vague slogans, generic praise, or padded phrasing (rank last).
- "A short line can beat a long one. Length for its own sake does not count."
  So: density of concrete detail, not filler to reach 200 chars.

Weights for the tournament (mirroring brief order): C1×3, C2×3, C3×2, C4×1,
C5×1 → max 50. Each criterion scored 0–5 in writing below.

## Tournament — 12 candidates

1. "Simmer chicken wings, ginger and scallion 45 min, season 400ml broth with
   2 tbsp soy-mirin tare, boil fresh noodles 90 sec, top with 6.5-min egg,
   chashu and scallion, finish with charred black-garlic mayu oil." (209 ch)
   C1=5 C2=5 C3=4 C4=5 C5=5 → 15+15+8+5+5=48. Complete and concrete, but
   OVER the 200-char gate as written; mayu named yet not explained, so the
   trick reads as jargon to a non-specialist judge. Needs compression.
2. "Whisk egg yolk and mayo into hot instant-noodle broth for instant
   tonkotsu creaminess, add noodles 2 min, chili crisp, scallions and a
   soft egg." (144 ch)
   C1=3 C2=3 C3=5 C4=5 C5=4 → 9+9+10+5+4=37. Trick is genuinely surprising
   and tonight-cookable, but "instant-noodle broth" + no tare quantities
   weakens C1/C2; "perfect bowl" framing suffers from the instant shortcut.
3. "Boil pork broth with miso, garlic and sesame, cook noodles 3 minutes,
   top with corn, butter, chashu and nori for the perfect cozy bowl." (135 ch)
   C1=3 C2=2 C3=1 C4=5 C5=1 → 9+6+2+5+1=23. KILLED: generic, no trick,
   "perfect cozy" is exactly the padded praise C5 ranks last.
4. "Simmer pork bones 8 hours, season with shoyu tare, boil thin noodles
   45 seconds, top with chashu, ajitama and scallions, finish with mayu."
   (138 ch) C1=5 C2=3 C3=3 C4=5 C5=5 → 15+9+6+5+5=40. Authentic, but
   8 hours contradicts "cook tonight" (C2), and bare "mayu" is unexplained.
5. "Make dashi, whisk in white miso and tahini, boil curly noodles 2 min,
   top with sweetcorn, spring onion and chili oil, grate frozen butter
   over it." (146 ch) C1=5 C2=4 C3=4 C4=5 C5=5 → 15+12+8+5+5=45.
   Frozen-butter grating is visual and specific; dashi build is thin (C2)
   and no egg/protein topping.
6. "Char scallions and ginger, simmer in chicken stock 20 min with soy and
   mirin, noodles 90 sec, top egg and greens, trick: splash of black
   vinegar." (145 ch) C1=4 C2=4 C3=3 C4=5 C5=4 → 12+12+6+5+4=39.
   "trick:" label is meta, not cooking; vinegar splash is mild as a trick.
7. "Simmer chicken stock with ginger 15 min, season miso-sesame tare, boil
   noodles 2 min, top with 6.5-min egg, corn and scallion, drizzle chili
   crisp." (147 ch) C1=5 C2=4 C3=2 C4=5 C5=5 → 15+12+4+5+5=41.
   Solid and complete, but chili-crisp drizzle is the most common finish
   imaginable — no memorable trick (C3).
8. "Use leftover roast-chicken bones simmered 40 min, tare of soy, mirin
   and sugar, fresh noodles 90 sec, chashu, egg, nori, and toasted sesame
   crushed by hand." (156 ch) C1=5 C2=4 C3=3 C4=5 C5=5 → 15+12+6+5+5=43.
   Leftover-bones angle is homey; hand-crushed sesame is a small trick.
9. "Boil noodles in dashi-miso broth, add tofu, wakame and scallions,
   finish with yuzu zest and sesame oil for a bright, clean bowl." (128 ch)
   C1=4 C2=2 C3=3 C4=5 C5=2 → 12+6+6+5+2=31. KILLED: no times/quantities,
   "bright, clean" is slogan padding.
10. "Simmer beef shank with star anise and soy 2 hours, boil wheat noodles
    2 min, top with bok choy and chili oil, trick: charred onion halves in
    the broth." (151 ch) C1=4 C2=4 C3=3 C4=5 C5=4 → 12+12+6+5+4=39.
    Reads as beef noodle soup more than ramen; 2 hours strains "tonight".
11. "Whisk peanut butter, soy, chili crisp and hot noodle water into a
    sauce, toss noodles 2 min, top cucumber, peanuts and egg, squeeze of
    lime." (140 ch) C1=3 C2=4 C3=3 C4=5 C5=5 → 9+12+6+5+5=37.
    No broth at all — fails C1's broth requirement; more dan-dan than ramen.
12. "Fry garlic in chicken fat until nearly black, simmer stock with ginger
    20 min, soy tare, noodles 90 sec, egg, chashu, scallion, spoon that
    mayu over." (149 ch) C1=5 C2=3 C3=5 C4=5 C5=5 → 15+9+10+5+5=44.
    The mayu trick explained in plain words ("until nearly black") is the
    strongest C3 in the field; broth build ("stock", no time/quantity for
    tare) is the weak leg.

Top 3 by score: #1 (48, but over gate), #5 (45), #12 (44). #2's trick is
kept as the alternate direction for rewrites because C3=5.

## Top-3 rewrites, round 1

- #1 → merge with #12's explained mayu, drop "400ml" and "charred … oil":
  "Simmer chicken wings, ginger and scallion 45 min, season with 2 tbsp
  soy-mirin tare, boil fresh noodles 90 sec, top with 6.5-min egg, chashu
  and scallion, spoon over garlic fried in chicken fat until nearly black."
  (218 ch — still over; every clause earns its place, so cut typography,
  not content.)
- #5 → add egg + time on dashi: "Simmer dashi and ginger 10 min, whisk in
  miso, tahini and soy tare, boil curly noodles 2 min, top with corn,
  6½-min egg and scallion, grate frozen butter over it to melt in ribbons."
  (181 ch) C1=5 C2=4 C3=4 C4=5 C5=5 → 45.
- #2 → give it a real broth, tare and toppings: "Whisk raw yolk, 1 tbsp
  mayo and soy-mirin tare in the bowl, pour in 400ml simmering
  chicken-ginger broth, add fresh noodles boiled 90 sec, top with chashu
  and scallion for instant tonkotsu silk." (194 ch)
  C1=5 C2=5 C3=5 C4=5 C5=4 → 15+15+10+5+4=49 on paper — BUT "instant
  tonkotsu silk" is a slogan-ish closer (C5 risk) and raw yolk+mayo reads
  as a hack, not "the perfect bowl"; a purist-leaning judge pairing it
  against an authentic mayu line may mark C1/C2 down for shortcut broth
  ("chicken-ginger broth" with no build time). Discounted to ~46 in a
  head-to-head. Kept as runner-up.

## Top-3 rewrites, round 2

- #1/#12 merge → compact units, ½ glyph, drop repeated scallion topping
  (scallion already in broth; egg+chashu are the classic toppings), keep
  "thin" because the brief asks which noodles:
  "Simmer chicken wings, ginger and scallion 45min, season with 2tbsp
  soy-mirin tare, boil thin noodles 90sec, top with 6½-min egg and chashu,
  spoon over garlic fried in chicken fat until nearly black." (198 ch)
  C1=5 (broth build, thin noodles, tare, toppings, trick) C2=5 (45min
  broth, 2tbsp tare, 90sec noodles, 6½-min egg — all tonight-doable)
  C3=5 (garlic fried until nearly black: specific, surprising, explained
  in plain words, no jargon) C4=5 (one sentence) C5=5 (zero adjectives
  of praise) → 50/50.
- #5 → tried adding nori + chili: pushes past 195 ch and dilutes the
  single frozen-butter trick with a second finish. Stays 45.
- #2 → tried removing "instant tonkotsu silk" for "until it turns silky":
  loses the memorable payoff phrase; keeping it keeps the C5 risk.
  Stays runner-up at ~46–49 depending on judge taste.

## Winner

"Simmer chicken wings, ginger and scallion 45min, season with 2tbsp
soy-mirin tare, boil thin noodles 90sec, top with 6½-min egg and chashu,
spoon over garlic fried in chicken fat until nearly black."

198 characters, one sentence. It is the only candidate scoring 5 on every
criterion: complete (C1), every step timed/measured and cookable tonight
(C2), a trick that is both authentic mayu technique and startling in plain
words (C3), single sentence (C4), no vague praise anywhere (C5).
Runner-up is the yolk-mayo line (194 ch): equal trick surprise, but its
broth is unbuilt and its closer flirts with slogan, so it loses C2/C5 in
the head-to-head the brief prescribes (first criterion where they differ).
