# Audit: Autonomous AI Agents
2026-11-28, verdict: ready

Re-audit after fix cycle 1. All three issues from the first audit are fixed and nothing around them broke. The crux subtitle now gives both answers to a "no": "limits on what an agent may do alone, or duties built into the agent itself". That covers the Cap-the-autonomy camp as well as the Require-agents-to-obey-the-law camp, so the crux no longer speaks for one of them. Q2's lean label reads "New laws needed" and fits on one line at 390. Position 1 is now "Govern agents by existing law and industry standards". Its two action cards (White House, EFF) carry the new name, and so do all three share cards. The camp tag fits on one line at 390. Renders are newer than topic.json and the glance hash matches. The live page at 1440 shows the fixed wording. The rest of the page still holds together as the first audit found: the Basics feed the figures the camps rely on, the questions are balanced and their lean labels are opposite stances, and the four camps are distinct and written with similar energy. The mechanical checks are clean: 0 errors, and one stale-date warning on the Q1 detail. That warning points to December 9, 2026, the EU market-placement cutoff, which stays true after the date. No dead or placeholder links.

## Issues for editorial
none

## Issues for icons
none

## Needs research (stops the run)
none

## Notes for the human
- templates/topics/share.html, the `.og` title sizing rules (around lines 56-76): the OG card fits a long single title word so that it nearly touches the dark positions band. "Autonomous" ends about 13px (of 2400) from the band edge, with no gutter. Any topic whose title has a long first word will do the same. The title fit box needs right padding. This is a template defect; the pipeline does not edit templates.
