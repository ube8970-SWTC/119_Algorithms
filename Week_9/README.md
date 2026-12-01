# Algorithms_Paired_Dylan_Parker
# AL09: Explainable Resource Ranking and Integrity

Name: [Dylan]
Partner(s): [Parker]
My contribution: [Did majority of Monday work, all of Tuesday because Parker wasn't in class]

## Run

```powershell
py -3.14 main.py
py -3.14 test_assignment.py
```

The final app runs stage 3, taught Monday, November 30. This one README covers
the full assignment across Weeks 7-8.

## Work Notes

- Representation: Tags and the profile capture the resource’s stated topics and intended audience; they omit details not entered in the profile.
- Scoring/ranking: I hand-checked one ranked score and compared the cutoff tie against the weighted totals; changing the weights moved lower-ranked resources onto or off the shortlist.
- Limits/integrity: Missing tags weakened matching; a title-only edit changed the visible label but preserved the underlying resource data; the digest confirms only recorded text, not unseen or later changes.
- Learning/debugging: Verifying score calculations and tie handling early caught ambiguity and made the ranking behavior easier to explain.
- Collaboration: I asked what evidence should be shown for a ranking decision, then helped implement and test the agreed result; I completed the assigned work for the noted absences.

Keep these brief in your own words. Detailed evidence stays in your app and tests.

## Assistance

[Identify supplied helpers and other help. For AI, justify its task/tool and what
you checked, changed, or rejected. No AI use is required.]

## Instructor Comments

[Reserved for instructor feedback.]