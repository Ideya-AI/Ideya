# Audit: Russia, Ukraine & European Security
2026-11-29 (re-audit after the reader-review fix), ready.

This re-audit follows the reader-review fix, and both review items are fixed. In the "Russian soldiers killed in the war" tile, Ukraine's disputed toll now appears at the glance: Zelensky's 55,000 from February 2026 and CSIS's up to 140,000 by the end of 2025. A reader no longer sees only one army's losses. The detail still reads cleanly after the move: "Zelensky added…" follows the note, and CSIS's Russian figure of up to 325,000 keeps its date and coverage. In the territorial-gain tile, the editor took the review's second option. The Putin claim of about 6,500 square kilometers stays in the note, and the detail now gives it its own source (UNITED24 Media, October 2026), as the page does for its other reported claims. ISW's January to September net of 144.5 square kilometers and the October loss of 27 square kilometers come to the 117 shown, so the figures agree. Nothing around the fix broke. Camp order and names match the OG, square and portrait cards. Action `for_position` tags still match the four camp names. The 490,000 figure appears only in the tile and in camp one's detail. The longer soldiers note (317 characters) fits its tile at 390 and at 1440, collapsed and expanded. Views reports the poster fits. Rereading the whole page, it still tells one story. The why-now is the Abu Dhabi talks and the Donbas question. The Basics cover costs, front, opinion, money and deterrence. Eight questions lead into a crux that comes from questions one to three, and four camps are evenly argued. Mechanical checks are clean: 0 errors (warnings only: a long note, spelling flags inside proper nouns and dates that will go stale) and 0 dead or placeholder links. The renders are current: glance hash 9a093288fd6a55e1 matches, and every render is newer than topic.json. The blank strip in desktop-1440-expanded/04-positions-1.png is the known render-tool artifact; the full-page capture is clean.

## Issues for editorial
none

## Issues for icons
none

## Needs research (stops the run)
none

## Notes for the human
- Display-title comma gap (template): the OG, square and portrait cards still set "Russia , Ukraine" with a space before the comma. The crux lead's `lead_hl` pull-in fix (fb3b2db) still needs to be applied to titles in templates/topics/share.html and templates/topics/poster.html. It affects every title with a comma.
