# Audit: Drug Pricing
2026-12-04 (re-audit after the honesty-check fix), verdict: ready

This is a re-audit after the honesty-check fix, and both fixes are in. The Medicare negotiation tile no longer treats a deadline that has passed as still pending. Its detail now reports what CMS published on November 23, 2026: third-round prices for 13 drugs (not 15), taking effect January 1, 2028, with an estimated 45 percent cut ($9.2 billion), or about 33 percent counting Part D manufacturer discounts. It also says why Xeljanz and Xolair got no price and that a court order held out Botox. The recommended "Round 3, 13 drugs" row is added and highlighted. The note covers all three rounds, and the source label and base years now include the 2028 fact sheet. The tile renders cleanly at 1440 and at 390, and the newest round leading is the right highlight. The source URL still points to the 2027 fact sheet. The label names all three sheets and any single link leaves two rounds off the page, so a reader is not misled. The honesty check also allowed it. The MFN tile now credits the "nearly 80 percent" estimate to researchers led by Thomas Hwang of Mass General Brigham, not to STAT, and says "estimated" rather than "found". Nothing around the fixes broke. The diff touches only these two stat tiles. Positions, camp order, share cards, crux and actions are unchanged, and the action for_position tags still match the camp names. The negotiation camp's detail still cites the second round's 44 percent, which remains true; the newer round does not contradict it. Neither fix puts a figure in a third place. views.md reports the poster fits. The renders are current: they are newer than topic.json and the glance hash matches. check_topic_text reports no errors (two length and date warnings, both fine). check_links reports no dead or placeholder links. The page still tells one story, from the price gap and who pays, through how research responds to revenue, to the crux.

## Issues for editorial
none

## Issues for icons
none

## Needs research (stops the run)
none

## Notes for the human
none
