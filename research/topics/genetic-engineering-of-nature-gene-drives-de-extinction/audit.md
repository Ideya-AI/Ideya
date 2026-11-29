# Audit: Gene Drives & De-Extinction
2026-11-28 (re-audit after fix cycle 1), verdict: ready. All five editorial issues from the first audit are fixed, and none of the fixes broke anything around it. (1) The bucardo is now "the best-known earlier attempt to revive an extinct animal", so the page no longer calls the dire wolves births of an extinct animal. Whether they are is left to Question 7. (2) The waiting question's second lean label is now "Delay costs as much", the direct opposite answer. (3) The restraint side of the past-damage question now cites the cane toad (Queensland Government), a concrete case, and ties the Indigenous point to what restraint asks now. It runs about even with the repair side. (4) The Mugoya and Coalition for Monitoring Biotechnology Activities remarks now cite News-Medical, November 2026, and Shapiro's two remarks cite Scientific American, August 2025. (5) "Gene edits in Colossal's 'dire wolves'" is now the 7th Basics tile, so the glance carries a de-extinction fact, with the cage tile following as 8th. The page still tells one story. Irreversible release and who may consent run from the summary through Questions 1 to 3 into the crux, and the de-extinction dispute sits beside them. The five camps are steelmanned evenly, the proponents are advocates, and the art argues for neither side. Mechanical checks: check_topic_text found 0 errors and 2 warnings. Both warnings fall on "(News-Medical, November 2026)" citation dates, not on claims that will go stale. check_links found 0 dead, 0 placeholder, 2 blocked and 8 redirects. The glance hash matches the renders. The live page at 1440 shows the fixed text and order, and the 390 renders and three share cards are clean.

## Issues for editorial
none

## Issues for icons
none

## Needs research (stops the run)
none

## Notes for the human
- Doubled year on stat source lines, project-wide. templates/topics/components/_stat_tile.html appends " · {{ stat.source_published }}" even when source_label already ends in that year. Here readers see "Scientific American, 2025 · 2025" and "NBC News, 17 October 2025 · 2025". This misleads no one. Two possible fixes: keep dates out of source_label in edit-topic or the checker, or have the template skip the suffix when the label already ends in that year.
