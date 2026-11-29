# Audit: Russia, Ukraine & European Security
2026-11-28 (re-audit after fix cycle 1), ready.

Both cycle-1 issues are fixed, and neither fix broke anything around it. The summary now reads "Russia has waged full-scale war on Ukraine since February 2022. The terms of peace are the central argument; aid, sanctions and deterrence follow." It shows in full on the square, portrait and OG cards and on the page at both widths. The undated "finalized in April 2026" is gone from the frozen-assets detail, which still reads cleanly: the December 2025 decision, the dropped reparations loan, the €90 billion EU loan. Rereading the whole page, it still tells one story. The why-now is the Abu Dhabi talks and the Donbas question. The Basics run from the war's costs and the stalled front to Ukrainian and Russian opinion, money and deterrence. The eight questions lead into a crux (would a peace that leaves Russia holding land end the war or only pause it) that comes straight from questions one to three and the split between the first two camps. The page's own voice stays neutral. Lean labels are fair opposites. Highlighted rows are the rows each note is about, and the four camps are even in length and energy, each closing on its internal divisions. Mechanical checks are clean: 0 errors, with warnings only for US-spelling flags inside proper nouns and dates that will go stale, and 0 dead or placeholder links. The renders are current (glance hash ff16f15440a3233c matches and the renders are newer than topic.json). On the live page at desktop width, with every Go deeper, tile, question, position and the crux open, the page matches the renders and has no layout defects.

## Issues for editorial
none

## Issues for icons
none

## Needs research (stops the run)
none

## Notes for the human
- Display-title comma gap (template): the OG, square and portrait cards and the poster title set "Russia , Ukraine" with a visible space before the comma, and the poster's question text shows it too ("front line hold ,"). Commit fb3b2db closed this gap only for the crux lead, using lead_hl's `<span class="pk">` pull-in in topics/templatetags/ideya_extras.py and ideya.css. The same treatment is needed for titles in templates/topics/share.html and templates/topics/poster.html. It affects every title that has a comma.
- Poster, "Civilians killed in Ukraine, by year": `series_glance` (topics/models.py, about lines 612–644) keeps four of five rows by priority, so it drops 2023 from the middle of a chronological series. Every row keeps its label, so no figure is misread. A series labeled by year should trim from the ends or show every row.
- Stat source line repeats the year (templates/topics/components/_stat_tile.html, line 49): it appends " · {{ stat.source_published }}" even when source_label already ends in that year, giving "January 2, 2026 · 2026" and "July 2026 · 2026". It could skip the suffix when the label already ends in that year.
