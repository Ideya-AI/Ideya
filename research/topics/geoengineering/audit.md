# Audit: Solar Geoengineering
2026-11-27, verdict: ready

Re-audit after the second editorial fix cycle. The one remaining issue, the title, is fixed: the page is now "Solar Geoengineering" (slug kept), which matches its scope, its own usage and the sibling Carbon Dioxide Removal page. The title sits cleanly on the page at 1440 (one line) and 390 (two lines), and on the square and portrait share cards. The retitle touched nothing else; the glance hash matches the renders. The page still tells one coherent story. It runs from the physics, cost and money in Basics through eight questions to five evenly argued camps, and the regional-harm crux follows from the first question. The why-now (the EU Council's April 2026 call for a deployment moratorium) belongs to the topic. Summary, why-now, question whys, lean labels, crux and highlighted rows read neutrally. The checker's warnings are not defects. "rumor" is US spelling, and the "November 2026" phrasing in two items is accurate today.

## Issues for editorial
none

## Issues for icons
none

## Needs research (stops the run)
none

## Notes for the human
- Template gap: long single-word titles clip. The new title fits the page and the square and portrait cards, but "Geoengineering" still clips in two places. On the OG card (static/img/social/geoengineering.png) its final "g" runs into the dark positions band. On the poster (static/posters/geoengineering.pdf) the word overruns its column, and the art tile hides its last letter. The views packet marked the poster "pass", but the rasterized PDF shows the clip. The cause is in the templates. templates/topics/poster.html sizes the title by total length only and has no longest-word bucket. The OG card's `t-word` size (templates/topics/share.html) is still too large for a 14-letter word. The fix is a longest-word bucket on the poster and a smaller `t-word` step on the OG card.
