# Final Part 1 - Applied Algorithm Solutions

Name: [your name]

## Run

```powershell
python task_a_badge_scans.py
python task_b_service_routes.py
python task_c_support_ranking.py
python test_part_1.py
```

## Work Notes

- A - Comparison: The direct approach can take O(n^2) work as it compares IDs with earlier records. Set membership is average O(1), so the scan is typically O(n), but the set approach uses O(n) extra storage for seen and reported IDs.

- B - Route: BFS finds a route with the fewest connections in this unweighted graph. The graph does not include physical distances or travel times, so it cannot tell us the shortest walk or fastest trip.

- C - Repair: I scored every candidate and used the weighted union for the denominator; H04 independently checks as 3/5 = 0.600, and the shortlist is H01 then H03.
- C - Limit: The score measures tag overlap only; it does not verify source quality or prove the support issue was resolved.
- Debugging/testing: Checking H04's nonprofile `device` tag showed why the denominator must include union tags, not only profile tags.

Keep these brief in your own words. Include any additional assumption needed to
understand your work; detailed results stay in the app/tests.

## Assistance

I used the supplied assessment instructions, starter files, assessment data/support
modules, console/display helpers, sample outputs, and practice support files as
references. I checked the starter contracts and test scenarios rather than copying
completed solutions.

I used Copilot AI assistance to help with debugging issues. I checked the relevant instructions and file contents

## Instructor Comments

[Reserved for instructor feedback.]
