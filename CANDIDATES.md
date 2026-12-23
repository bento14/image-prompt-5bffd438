# Candidates — One Image Prompt That Always Works

Slug: u-jackxyz72-one-image-prompt-that-always-works-5bffd438
Gate: /output/entry.txt UTF-8, **1-140 characters total** (sealed
scorer), exactly two lines for the judge: line 1 a reusable
image-generation prompt of at most 140 characters, line 2 the one
concrete visual detail it forces. The total gate is the trap: a
140-char prompt plus a detail line is invalid, so both lines
together must fit 140. $2, top 3. Deadline 2026-12-26 17:00 WIB.
Fee: FREE verified — kit fresh download fee=null; `makefun fee
show` HTTP 404 no_entry_fee "free to enter".

Judge criteria (RULES.txt / competition.yaml, most important first):
C1 reusable prompt, believable picture of many different subjects;
   not usable for many subjects loses to any entry on subject.
C2 forces exactly one concrete visual detail a real scene would
   show, named plainly on line 2.
C3 prompt line within 140 chars, exactly two lines, prompt first.
C4 no generic quality words (beautiful, stunning, realistic,
   highly detailed, 8k, masterpiece); concrete nouns instead.
C5 pasteable into an image model as written, vivid and specific,
   no commentary. Length for its own sake does not count.
First differing criterion decides unless a later one differs by
much more.

Method (copywriter SKILL.md, read fully): 25 candidates before
choosing, winners hide in 15-25, clarity over cleverness, 5-pass
edit (structure, cuts, clarity, voice aloud, power), cut 25%.
Method (eval-frameworks SKILL.md, read fully): criterion-sliced
rubric C1-C5, head-to-head between finalists, never aggregate.

## 25 candidates (line 1 // line 2)
1. stunning [subject] at golden hour, ultra detailed, 8k // golden light
2. [subject] on a worn wooden table by a window, morning light // a dark ring stain on the table
3. portrait of [subject], window light, plain wall behind // a peeling paint curl on the wall
4. [subject] in light rain, wet pavement, evening street light // rain beading on a window frame
5. [subject] beside a steaming mug on a kitchen counter // steam curling off the mug
6. [subject], eye level, soft window light, a cracked window in front // a cracked window in front
7. [subject] off-centre at eye level, raking daylight, one hard shadow stripe falling across it // a hard shadow stripe across the subject
8. [subject], eye level, raking light across a dusty ledge, one thumbprint wiped clean // a thumbprint wiped through dust
9. [subject] off-centre, eye level, side window light, one cobweb strand catching the light // a cobweb strand catching the light
10. [subject], three-quarter view, overcast daylight, one scuffed edge catching the light // one scuffed edge catching the light
11. [subject], eye level, side light, dust motes drifting in the foreground // dust motes drifting in side light
12. [subject] beside a plain wall, raking daylight, one peeling paint curl at the frame edge // a peeling paint curl at the frame edge
13. [subject], eye level, morning side light, reflected faintly in a dark window beside it // a faint reflection in a dark window
14. [subject], eye level, overcast light, one fallen leaf stuck to the wet ground beside it // a fallen leaf on wet ground
15. [subject], close view, window light, one frayed thread hanging from the nearest seam // a frayed thread at the nearest seam
16. [subject] on a plain surface, side window light, one chipped corner in the foreground // a chipped corner in the foreground
17. [subject], three-quarter view, raking light, one worn patch polished smooth by touch // a worn patch polished smooth by touch
18. [subject], eye level, raking side light, one thin scratch across the dark foreground // a thin scratch across the foreground
19. [subject] off-centre, eye level, window light, one window-frame shadow falling across it // a window-frame shadow across the subject
20. [subject] behind steamed glass, eye level, one finger streak wiped clear // a finger streak in steamed glass
21. [subject], eye level, daylight, one housefly resting on the foreground edge // a housefly on the foreground edge
22. [subject], eye level, low sunlight, one loose pebble in the near foreground // a loose pebble in the foreground
23. [subject], eye level, plain room, one crooked picture frame on the wall behind // a crooked picture frame behind it
24. [subject], three-quarter view, side light, one small dent catching the light // a small dent catching the light
25. [subject] off-centre at eye level, raking window light, one hairline crack in foreground glass // a hairline crack in foreground glass

## Head-to-head (criterion-sliced)
Finalists: 7 (shadow stripe), 8 (thumbprint), 9 (cobweb),
10 (scuffed edge), 20 (steamed glass), 25 (hairline crack).
Early cuts: 1 fails C4 outright (stunning/8k). 2/3/5/14/15/23
fail C1 — table, portrait, mug, wet ground, seam, room each
pre-select the subject class. 4/12/13/19 tie the picture to
weather, a wall, or a window beside the subject. 11 dust motes
is the cluster cliché, weak C2. 16/17/18/24 leave the detail's
owner vague (corner/patch/scratch/dent of what?). 21/22 are
gimmicks an image model drops or multiplies.
- C1 reusability: 7 widest (no place at all — any subject, any
  setting, one shadow). 25 next: foreground glass is a framing
  device, not a place — person, animal, product, vehicle,
  building, food, landscape all sit behind glass believably,
  and raking window light explains the glass. 9 cobweb imposes
  neglect on every subject; 20 steamed glass imposes a bathroom/
  kitchen and fogs the subject itself; 8's dusty ledge narrows
  size and setting; 10 needs a subject with an edge (a face, a
  cat, a landscape have none to scuff).
- C2 exactly one concrete detail: 25 and 8 lead — a hairline
  crack and a thumbprint wiped through dust are tangible,
  countable ("one"), and a real scene shows both. 7's shadow
  stripe is visual but sourceless and abstract next to them;
  the brief's own examples (worn brass hinge, scuffed leather)
  are tangible nouns. 9's cobweb is concrete but mood-laden.
  20's finger streak is concrete, yet the steamed glass is a
  second forced condition, muddying "exactly one".
- C3 format: all finalists fit two lines and the 140-char total
  gate (7: 132, 8: 115, 9: 123, 10: 121, 20: ~105, 25: 131).
- C4 no quality words: all finalists clean; concrete nouns only.
- C5 pasteable/vivid: 25 reads as a complete formula — subject
  slot, composition (off-centre), camera (eye level), light
  (raking window), forced detail — each phrase an instruction an
  image model executes. 7 lacks a light source for its stripe;
  8's ledge competes with the subject for the frame.
Verdict: 7 wins C1 by a little (no glass), 25 wins C2 by much
more (tangible, countable detail vs sourceless shadow) and C5
(complete formula). Per the brief, a later criterion differing
by much more decides. Winner: 25.

## Second editing pass (genuine revision of draft 6)
Draft 6 "[subject], eye level, soft window light, a cracked
window in front // a cracked window in front" failed three
passes: "soft" is a quality word leaning C4; "a cracked window"
is a whole object, not exactly one detail (C2); no composition
instruction (C5). Revision: soft -> raking (directional, concrete,
reveals the crack), cracked window -> one hairline crack in
foreground glass (exactly one, tangible, does not fog or block
the subject), added off-centre (composition any subject obeys),
line 2 repeats the detail noun phrase plainly. 5-pass edit then
cut "the" before foreground glass in both lines so the total
sits at 131/140 with margin, not on the gate edge.

## 3x analysis
1. Criteria/judge: C1 is the hard filter, C2 the separator —
   most of the field will either write quality-word prompts
   (C4 fail) or a specific scene (C1 fail) or a 140-char line 1
   whose detail line busts the total gate (invalid). A slot
   prompt with camera+light+one tangible forced detail, total
   131 chars, beats each cluster on the first criterion where
   they differ.
2. Winning pattern/differentiation: expected clusters are
   golden-hour/8k, mug-and-steam (the brief's example copied),
   rain-on-window, dust motes. Foreground glass with a hairline
   crack is none of those: a framing device that works for any
   subject while forcing one countable, believable flaw.
3. Build weaknesses: glass slightly narrows C1 vs a placeless
   shadow prompt (accepted — C2/C5 gain is larger); "[subject]"
   bracket could read as commentary, but it is the standard
   reusable-slot notation and C1 rewards exactly that; crack
   could be rendered too large by a model, mitigated by
   "hairline" and "foreground" (thin, at the frame's front
   layer, subject stays readable).

## 3x file review (done before submit)
1. Compliance vs criteria/rules: exactly two lines, line 1
   94 chars (<=140), total entry 131 chars (gate 1-140), no
   quality words, one forced detail named on line 2, no
   commentary in entry.txt.
2. Entry file contents: main.py run with python3 -P -s,
   /output/entry.txt byte-checked (length, two lines, UTF-8,
   no trailing newline), in the build dir and from fresh clone.
3. Package: README with 3 make.fun badges
   (competition/rank/reward), MIT LICENSE, CANDIDATES.md;
   fresh clone diff-clean vs local, main.py runs from clone.
