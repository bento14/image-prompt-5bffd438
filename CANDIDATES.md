# Candidates v2 — One Image Prompt That Always Works

Slug: u-jackxyz72-one-image-prompt-that-always-works-5bffd438
v1: 01a2a2fa-2919-77f0-8cae-71674ffd0383, r1 rank 99 score
632105 -> r2 rank 621/2047 score 481059. Paid 3, final
2026-12-26 17:00 WIB. Gate (from v1 kit, fresh kit pending
finisher re-verify): /output/entry.txt UTF-8 1-140 chars total,
exactly two lines; line 1 reusable prompt <=140 chars, line 2 the
one forced concrete visual detail. Fee was FREE at v1 (kit
fee=null, fee show 404 no_entry_fee); finisher must re-verify
fresh before submit.

Judge criteria (most important first):
C1 reusable prompt, believable picture of many different subjects.
C2 forces exactly one concrete visual detail a real scene would
   show, named plainly on line 2.
C3 prompt line within 140 chars, exactly two lines, prompt first.
C4 no generic quality words (beautiful, stunning, realistic,
   highly detailed, 8k, masterpiece); concrete nouns instead.
C5 pasteable into an image model as written, vivid and specific,
   no commentary. Length for its own sake does not count.
First differing criterion decides unless a later one differs by
much more.

Skills read fully + security-checked (methodology only, no
scripts run): ai-image-prompting (5-layer prompt anatomy:
subject+context+style+composition/lighting+technical; specificity
beats adjectives; adjective soup is the pitfall; reusable
templates lock the style block verbatim), copywriter (25
candidates, winners hide in 15-25, clarity over cleverness,
5-pass edit, cut 25%), eval-frameworks (criterion-sliced rubric,
head-to-head, never aggregate-only, regression vs v1 baseline).

## Why v1 fell (diagnosis)
v1: "[subject] off-centre at eye level, raking window light, one
hairline crack in foreground glass" / "a hairline crack in
foreground glass" (94+36, total 131). Weaknesses vs the field:
foreground glass + window light double-impose an interior/window
setting (C1 narrows: landscape, food, vehicle, building behind
cracked glass is strained); the crack lives in a foreground layer
a model can omit, magnify into damage, or read as the subject
being broken (C2 forced-ness is weaker than it looks); "raking"
is jargon a judge may not credit. Fix direction: keep the formula
skeleton (slot + composition + camera + light + one detail) but
move the forced detail onto the subject itself and remove every
place-imposing noun. Light/shadow is the only detail class that
exists at every subject scale and setting.

## 25 candidates v2 (line 1 // line 2)
1. [subject] behind rain-streaked glass, eye level, street light // rain streaks on the glass
2. [subject] on a chipped enamel plate, window light // a chip in the enamel plate
3. [subject] at golden hour, long shadows, warm haze // a long shadow on the ground
4. [subject] beside a brick wall, raking sun, one mortar crack // a crack in the mortar
5. [subject] in fog, eye level, one streetlamp halo behind it // a streetlamp halo in fog
6. [subject] off-centre, eye level, side light, one hard shadow across it // one hard shadow across the subject
7. [subject] reflected in a puddle at its feet, overcast light // its reflection in a puddle
8. [subject] with one fallen leaf resting on it, daylight // a fallen leaf resting on it
9. [subject] off-centre, eye level, daylight, one blurred leaf in the near foreground corner // one blurred leaf in the near foreground corner
10. [subject] under a tree, dappled shade, one bright leaf-shaped light patch on it // a leaf-shaped patch of light on it
11. [subject] at eye level, low sun, one lens-flare streak across the frame // a lens-flare streak
12. [subject] in profile, window light, one dust trail in the light beam // dust drifting in a light beam
13. [subject] off-centre, eye level, sun through blinds, one bright stripe across it // one bright stripe of blind-light across the subject
14. [subject] with a single raindrop trail running down it, grey light // a raindrop trail down the subject
15. [subject] off-centre, eye level, late sun, one long shadow toward the camera // one long shadow toward the camera
16. [subject] against a plain wall, one crooked shadow of a frame behind it // a crooked frame shadow on the wall
17. [subject] at eye level, morning light, one cobweb strand from its top edge // a cobweb strand from its top edge
18. [subject] half in shade, half in sun, eye level, a straight shadow edge across it // a straight shadow edge across the subject
19. [subject] off-centre, eye level, light through a doorway, one bright wedge across it // a bright wedge of doorway light across the subject
20. [subject] with one scuffed corner catching the light, side light // one scuffed corner catching the light
21. [subject] at eye level, overcast, one small puddle reflecting it below // a small puddle reflecting the subject
22. [subject] off-centre, eye level, sun through branches, one bright stripe across it // one bright stripe of sunlight across the subject
23. [subject] in a shaft of light in a dark room, dust in the beam // dust in a shaft of light
24. [subject] off-centre, eye level, sun through a narrow gap, one stripe across it // one stripe of sunlight across the subject
25. [subject] off-centre, eye level, sun through a narrow gap, one diagonal stripe across it // one diagonal sunlight stripe across the subject

## Head-to-head (criterion-sliced, eval-frameworks)
Early cuts: 1/2/4/16/23 impose glass/plate/wall/room (C1 fail,
same trap as v1). 3 "golden hour/warm haze" leans C4 and the
shadow is background, not forced on the subject. 5/7/21 need
fog/puddle/ground (C1: sky, food, portrait subjects fail).
8/14/17/20 need a surface the detail can rest/run/hang/scuff on
(a face, a landscape, a building have none at that scale).
11 lens flare is a camera artifact, not a detail a real scene
shows (C2). 12/23 dust beam is the cluster cliché. 10 dappled
tree shade imposes outdoors-under-tree and the patch shape is
fussy for a model. 13 blinds impose interior. 19 doorway imposes
interior. 15 long shadow needs ground in frame and can be
cropped out (C2 forced-ness weak). 18 half-shade is strong C1
but "a straight shadow edge" is abstract and the prompt spends
its words on a state, not a countable detail. 6 hard shadow
across it: sourceless (why is it there?), same flaw v1's
candidate 7 had. 9 blurred foreground leaf: concrete and
framing-device-like, but a leaf implies outdoors/plants for
every subject and bokeh leaves are a stock-photo cliché.
22 branches impose outdoors. 24 vs 25: identical except
"diagonal" — diagonal fixes the stripe's orientation, making it
one specific forced detail instead of any stripe (C2/C5), for
9 chars the budget affords (total 136/140).
- C1 reusability: 25 widest in the set and wider than v1 — no
  place noun at all (no glass, window, wall, room, ground,
  tree). Sun through a narrow gap exists between buildings,
  branches, curtains, rocks, doorways; the stripe lands on a
  person, cat, product, car, building, plate of food or
  mountainside believably at any scale.
- C2 exactly one concrete detail: one diagonal sunlight stripe
  across the subject — countable ("one"), oriented
  ("diagonal"), located on the subject itself so it cannot be
  cropped or omitted without disobeying the prompt, and a real
  scene shows it constantly. Named plainly on line 2.
- C3 format: line 1 88 chars (<=140), total 136/140, two lines.
- C4 no quality words: sun, gap, diagonal, stripe — concrete
  nouns and one orientation word; no stunning/beautiful/
  realistic/8k.
- C5 pasteable/vivid: slot + composition (off-centre) + camera
  (eye level) + light source with cause (sun through a narrow
  gap explains the stripe) + forced detail. Every phrase is an
  instruction a model executes; the cause-effect pair (gap ->
  stripe) is what makes the detail forced rather than wished.
Winner: 25.

## v2 vs v1 gate (must win per-slice before submit)
- C1: v2 wins large. v1 imposes foreground glass + window
  (interior framing); v2 imposes nothing but sunlight and a
  gap, present in every setting and scale.
- C2: v2 wins. v1's crack sits in a foreground layer a model
  can drop or enlarge into breakage; v2's stripe is on the
  subject, countable, oriented, and caused by the stated light.
- C3: tie (both two lines, totals 131 vs 136, both <=140).
- C4: tie (both clean of generic quality words; v2 also drops
  the jargon "raking").
- C5: v2 wins. Same complete formula, plus a cause for the
  detail; v1's glass+window-light pair is redundant setting.
Gate result: PASS — v2 beats v1 on C1 (first differing
criterion, by a lot) and also C2/C5, ties C3/C4. No slice lost.

## Second editing pass (genuine revision)
Draft: "[subject] off-centre, eye level, side light, one hard
shadow across it" (candidate 6). Passes: structure ok; cuts —
nothing to cut, but "side light" is vague and the shadow is
sourceless, so a model may skip it; clarity — "hard" is a
quality-ish word doing no visual work; voice — reads flat;
power — replace the sourceless shadow with a caused bright
stripe: "sun through a narrow gap, one diagonal stripe across
it". Bright stripe reads at thumbnail size where a shadow
stripe can vanish into a dark subject; diagonal pins the
orientation. Line 2 then names it self-contained: "one diagonal
sunlight stripe across the subject".

## 3x analysis
1. Criteria/judge: C1 is the hard filter and first differing
   criterion; v1 lost ground exactly there (glass/window).
   v2 removes every place noun while keeping C2 forced via a
   caused, on-subject, countable stripe.
2. Winning pattern/differentiation: expected clusters are
   golden-hour/8k (C4 fail), mug/rain-window examples copied
   from the brief, dust motes, cracked/steamed glass (v1's own
   cluster). A diagonal sunlight stripe from a narrow gap is
   none of those and is the only detail class that is universal
   across subject scale.
3. Build weaknesses: a stripe is light, less tangible than a
   chipped mug (accepted — tangibility that narrows C1 loses
   on the first criterion; the stripe is still concrete,
   countable and visible); "[subject]" bracket could read as
   commentary but is standard reusable-slot notation and C1
   rewards it; total 136/140 is inside the gate with margin.

## 3x file review (local, before finisher submit)
1. Compliance: exactly two lines, line 1 88 chars, total 136,
   no generic quality words, one forced detail on line 2.
2. Entry contents: main.py asserts the gate and writes exactly
   the two lines; byte-checked locally by the builder.
3. Package: README with 3 make.fun badges (competition/rank/
   reward), MIT LICENSE, this CANDIDATES.md. Fresh-clone diff,
   push, bundle, check and submit are finisher steps (see log).
