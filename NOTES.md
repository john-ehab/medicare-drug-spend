# Notes on the drug spend project

## Decisions

**Brand and generic are grouped together.** CMS publishes one row per brand name, and the same molecule appears under several. Grouping by brand alone would split Eliquis across a dozen rows and make the concentration curve look flatter than it is. Grouping by generic alone would merge genuinely different products. The pair is the honest unit, and it is the one in the table.

**Price and volume are both expressed as multiples of the median.** Absolute dollars per fill and absolute fills are unreadable on one chart: the range runs from cents to thousands. Multiples put every drug in the same frame and make the quadrant boundaries mean something specific, which is "more expensive than the typical drug" and "dispensed more often than the typical drug".

**Suppressed rows stay in.** CMS nulls the beneficiary count on 196 of the 3,607 national rows. Dropping them would be tidier and would understate spend. I kept them and the beneficiary-based measures carry a small downward bias, which I would rather state than hide.

## Three questions I expect

**"Isn't this just a list of expensive drugs?"**
The list is the least interesting part, and it is the part everyone already knows. The analysis is the split: 82% of spend is in drugs that are expensive per fill and dispensed often, and the 705 drugs in the cheap and rare corner are 0.02% of spend. That tells you where a payer's negotiating leverage actually sits, and it is not where a naive reading of "drug prices are rising" would put it.

**"Where are the rebates?"**
Not in this file, and that is the biggest limitation. Gross drug cost is what plans and patients paid before any manufacturer rebate, and rebates are concentrated exactly in the drugs at the top of this table. A net-price analysis would reorder the top ten and I would not guess at how. Saying that out loud is more useful than presenting gross spend as if it were net.

**"Why does DC spend 35% more per beneficiary than the national rate?"**
I do not know from this data, and I would not speculate. The plausible drivers are an older or sicker population, plan mix, and the fact that DC is a small denominator where one large plan's formulary moves the average. Risk adjustment and plan-level data would be needed to separate those, and neither is in this file. What the number is good for is telling you where to look, not why.

## If I had another day

I would join this to the Part D prescriber-level file and check whether the state differences survive once specialty mix is accounted for, and I would split brand from generic properly using a maintained crosswalk rather than the brand-equals-generic test, which is a crude proxy and I know it.
