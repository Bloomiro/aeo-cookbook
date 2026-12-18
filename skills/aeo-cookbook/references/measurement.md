# How the numbers work

Copy the [run sheet](../assets/runs.csv) into your own folder. One row is one answer, about one business. Keep the full answers somewhere private.

| Column | What to enter |
|---|---|
| run_id | A short name for this answer, such as `rug-chatgpt-01` |
| date | YYYY-MM-DD |
| business, question | The business you're checking and the exact question |
| assistant, model | Such as ChatGPT, Claude, Gemini or Perplexity, plus the model name if it's shown |
| market, language | Where you tested from and the language you used |
| settings | Such as fresh chat, logged out, search forced on or API |
| mentioned | yes if the answer names the business |
| cited | yes if the answer links to the business's own website |
| recommended | yes if it suggests this business for this buyer |
| recommended_instead | Who it suggested if it wasn't you, or `none` if it suggested nobody |
| brands_named | Every business the answer names, including yours, or `none` if it names none |
| correct | no if any fact about the business is wrong |
| source | The link behind the deciding detail |
| all_sources | Every link in the answer |
| searches | The [searches you saw](fan-out.md), or unknown |
| note | Anything worth remembering. Start with `same name:` if the answer describes another company with your name |
| wording | `trade` or `everyday`, if the question is one of a [matched pair](everyday-words.md) |
| pair | The same short name on both versions of that pair |
| gap | Why the answer didn't recommend the business, from [the list below](#why-an-answer-left-you-out) |

If you check two businesses in the same answer, give both rows the same `run_id`. Put ` ; ` between items in a list, with a space on each side. Older run sheets still work. Treat the missing columns as unknown.

Use yes, no or unknown. If a screenshot cuts off the links, `cited` is unknown. If the answer says nothing about the business, `correct` is unknown too. A finished answer with no brands in it still counts as a row. A failed request doesn't.

Match the right domain, branch or product before counting a name. Exclude sponsored placements from organic results. A negative mention can still be a mention. For Google, count Overviews displayed per completed search separately from citations per displayed Overview with known links. A search without an Overview has no answer to classify.

## Why an answer left you out

Every answer to a question without the business name that doesn't recommend the business gets one `gap`. Use the first one that applies. Each points to a different fix.

| Gap | What the answer shows | Start with |
|---|---|---|
| `wrong_fact` | Gets something about the business wrong | [Correct the source](wrong-facts.md) |
| `cannot_serve` | Picks someone else, and the business really can't meet this requirement | Nothing. It isn't an opportunity |
| `no_winner` | Recommends nobody | [Publish the clearest answer](unknown-brand.md) |
| `cited_not_chosen` | Links to the business's site but recommends someone else | [Compare the reasons](recommendations.md) |
| `named_not_chosen` | Names the business but recommends someone else | [Compare the reasons](recommendations.md) |
| `not_seen` | Neither names nor links to the business, and recommends someone else | [Check the outside pages](mentions.md) |
| `unknown` | Too little of the answer was saved to tell | Collect it again if it could change the decision |

Use `cannot_serve` only after checking the business's own terms. Never use it to explain away a gap you haven't verified. If the `gap` column is empty, the scorecard works the label out from the other columns where it can and says how many it worked out. It never works out `cannot_serve`. It reads `none` in `recommended_instead` as `no_winner`, and marks a blank as "not worked out" rather than guessing. Answers marked `cannot_serve` stay out of the outside-pages count.

## Count them

Divide yes by yes plus no. Show unknowns separately. Two citations in three answers, with one set of links missing, is "2 of 2 known, 1 unknown".

Deduplicate by run_id and business. Report duplicate rows removed. Flag conflicting duplicates and reconcile before counting. For recommendations, missing or truncated evidence is unknown unless the visible text resolves the decision. A mention flag alone cannot establish a recommendation. Only combine rows with the same business, question, assistant, model, market, language and settings. Always show the count with the percentage.

For share of voice, use `brands_named`. Count each `run_id` once and each brand once per answer, then divide your count by the total for all brands. Keep the same list of brands each time. Skip rows where the names weren't saved.

## Verify the headline

Before reporting a key number, compare it with the records behind it. Use what you already have.

1. Match the business, dates, assistant, question set and filters. Check for missing pages of results, duplicates and unknowns.
2. Recount from the matching rows. For example, if a dashboard says 8 of 10 answers named you, check whether two of those mentions came from questions naming you. If so, and those were the only branded questions, the unbranded count is 6 of 8.
3. For a claim about what an answer says, check the text or links that support it. A citation count can't tell you how many answers recommended you.

If the counts disagree, check the scope and definitions first. Use a corrected figure only when the evidence explains the difference. Otherwise flag the conflict and leave the rate out of the advice. With partial records, give the scope you checked. Label any summary-only total as reported by its source and unverified.

## The scorecard

Use this for an overall audit of saved answers. For one question, give the relevant finding directly.

```sh
python3 scripts/scorecard.py runs.csv --business "Acme" --site acme.example --rival-site rival.example
```

Run it from this skill's folder with the full path to your run sheet. It counts each assistant, sets aside questions that contain the business name, removes repeated rows and lists the questions and outside pages behind the answers that leave you out. Once you've opened those pages, run it again with `--rival-site` for each site that already lists you or belongs to a competitor. The running total then shows how many answers the rest sit behind together. It also counts the [gap reasons](#why-an-answer-left-you-out), compares trade and everyday wording within matched pairs only, and lists questions whose repeats disagree. No Python? Count the same things by hand. If a tool already reports the totals, use those and don't rebuild the sheet.

| Show | Why |
|---|---|
| Period and number of answers | A rate means nothing without them |
| Named, own site cited and recommended, for each assistant | They're different results |
| Questions with the business name, on their own row | They nearly always name you |
| The brands named most | Shows how far behind you are |
| Questions that never name you | This is where the biggest gap usually is |
| Why answers left you out | Each reason needs a different fix |
| Trade and everyday wording, if you tested pairs | Buyers who describe the problem may get a different shortlist |

Write "unknown" for anything the data doesn't record. A tool that only tracks mentions can't give you a recommendation count. Add Search Console clicks and impressions only if they're available and relevant.

## How many answers you need

A single answer can reveal a factual error. Three clean answers cannot establish that the error is gone. Report the observed counts.

For a large change, 20 per period is an example budget. Smaller shifts may need much more evidence. Similar answers collected together can be correlated. Spread checks across days and flag model or collection changes. Preselect the main question and use an unchanged comparison question if possible. Before and after counts alone cannot show what caused a change.

The same goes for wording. Compare trade and everyday versions only within matched pairs, and only when each side has repeats. A gap seen in one pair is a lead, not a finding.

## Ask your agent

> Count this run sheet [attach]. Group rows only when the business, question, assistant, model, market, language and settings match. Show yes, no and unknown for each result, the most recommended competitors and every incorrect answer with its source. Tell me when there are too few answers to compare.
