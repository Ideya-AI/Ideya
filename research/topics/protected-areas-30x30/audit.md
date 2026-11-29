# Audit: The 30x30 Target
2026-11-28. Verdict: ready.

This is a re-audit after fix cycle 1, and all six issues are fixed without new damage. The page tells one story: a global area target agreed in 2022 that is running behind, argued over on two axes. One is whether protected areas work. The other is on whose terms land is counted and governed. The crux follows from the questions. The four camps stay distinct and even.

The fixes:
- The new title, "The 30x30 Target", sets in two lines on the OG card, the portrait card and the poster, which now fits and is written.
- The three shortened camp names keep the reach-versus-drop distinction between the two land-rights camps. Every for_position matches them, and the action tags at 390 set on one line.
- The green camp's detail now says the target "recognizes" Indigenous and traditional territories, so it no longer contradicts question 3.
- The why-now is the event alone.
- The amber camp's proponent is Doug Burgum, the official its detail quotes.
- Stat 8's source label credits the ocean row to Campaign for Nature's COP17 statement. That statement is linked on the international-funding tile.

Both mechanical checks pass: 0 errors, plus three warnings about November 2026 data dates, and 0 dead or placeholder links. The renders are newer than topic.json and the glance hash matches. The page served at localhost:8641 carries the fixed text.

## Issues for editorial
none

## Issues for icons
none

## Needs research (stops the run)
none

## Notes for the human
- templates/topics/poster.html line 134 steps the poster title down only by character count, ignoring the art column beside it. A short title with a long first word can still wrap to three lines and overflow. The retitle worked around it for this topic.
