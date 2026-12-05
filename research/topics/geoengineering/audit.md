# Audit: Solar Geoengineering
2026-11-29, verdict: ready

This is a targeted re-audit after the reader-review fix. The review raised one fix, and it is in. Before, the Basics tile "Land where stratospheric aerosols would worsen water availability" showed only the 1.3 percent half-offset figure at a glance and on the poster. Its note now names the study as one model run coauthored by David Keith, gives the 9.1 percent full-offset figure, and says the IPCC finds regional effects, especially on monsoons, far less certain. The "new regional harms" side of the first question and the crux now has its counterweight at a glance. The highlighted row is still the row the note is about. The fix broke nothing around it. The tile lays out cleanly at 1440 and 390, collapsed and expanded. The poster still fits and carries the full note. Camp order still matches the share cards. Every action's for_position still names a live camp. The fix touched no glance text but this note (the glance hash matches the renders, and they are newer than topic.json). The rest of the page reads as it did at the 2026-11-27 ready audit. It tells one coherent story from the physics, cost and money in Basics, through eight questions, to five evenly argued camps and a regional-harm crux that follows from the first question. Its own voice stays neutral. The checker's warnings are not defects: the note runs long against its target but reads cleanly; "rumor" is US spelling; and "as of November 2026" and the November 2026 citations are dated claims that stay true.

## Issues for editorial
none

## Issues for icons
none

## Needs research (stops the run)
none

## Notes for the human
- Template gap, already logged: "Geoengineering" clips on the OG card (templates/topics/share.html, `t-word` size) and on the poster (templates/topics/poster.html sizes the title by total length only and has no longest-word bucket).
