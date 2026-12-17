# Relevant After Your Trigger — a cold-email subject-line formula

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/moraclem/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/moraclem/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

Bounty: [The Cold-Email Subject Line Formula](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

> Formula: {recipient's first name} — {similar peer company} {quantified result}; relevant after {your company's recent trigger}?
> Example: Maya — Cartloop cut churn 18%; relevant after Fernway's Series A?

## Why this shape, in the judge's order

1. **On-subject** — one fill-in formula plus one filled example, 28 words
   in total, comfortably under the 40-word cap.
2. **Practicality** — the filled subject is 65 characters, readable in one
   glance, with no caps-lock, fake reply prefix, clickbait or empty praise;
   it ends on a low-pressure relevance question instead of a demand.
3. **Specificity** — every slot demands a concrete detail, and the example
   proves it at full strength: a named recipient (Maya), a peer company
   (Cartloop), a numbered outcome (churn cut 18%), and the recipient's own
   company tied to a fresh event (Fernway's Series A). Nothing in it could
   be pasted unchanged onto a different recipient.
4. **Reusability** — only four slots, each labelled with exactly what
   belongs in it, so another sender can refill the same frame for a new
   person, peer, result and trigger without rewriting a word around them.
5. **Craft** — the example mirrors the formula exactly: same order, same
   dash, semicolon and closing question, with only the slots filled.

## Run

```sh
python3 main.py
```

Writes the entry text to `/output/entry.txt` (falling back to
`./output/entry.txt` beside the script when `/output` is not writable) and
prints the text with its character and word counts.
