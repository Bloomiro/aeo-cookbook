# Get named on the sites AI already cites

30 min · Five answers with links · A short list of pages worth contacting

Your own website is only part of what an assistant reads. If every answer leans on the same three comparison articles and you're in none of them, another blog post won't change that.

## Try it

1. Ask five buying questions without your name in them. Repeat each one and save every link under `all_sources` in the [run sheet](../assets/runs.csv). Keep the assistants separate, because they use different sources.
2. Leave out your own site and your competitors' sites. Count how many answers cite each remaining page. The [scorecard](measurement.md#the-scorecard) does this from a run sheet.
3. Open the most cited ones. Are you on the page? Who is, and why? Check who runs the site and who wrote the page, because some "independent" lists belong to a competitor or its founder. Read the About page and the author's bio. Do this for every page you suggest contacting, backups included. Leave rival ties off the contact list. If the page, owner or author can't be checked, mark it unknown and skip it. To check up to ten at once, run this from the skill's folder.

   ```sh
   python3 scripts/check_site.py https://example.com/best-tools https://example.com/compare --find "Your Business"
   ```

   Then write the gap as a count, such as "missing from 10 of the 12 pages we could read". Add the number of answers those pages sit behind. Together they're one gap.
4. Sort them by what you can do.

| Page | A fair next step |
|---|---|
| Review site or directory | Claim the profile and complete it. Ask all your customers for honest reviews, not only the happy ones. |
| Comparison or "best" article | Send the author a short, accurate entry with one fact they can check. |
| Page with old details about you | Ask for a correction and link to the right information. |
| Forum thread | Answer the question under your own name and say where you work. |
| Video | Offer a demo or sample, or film the one thing buyers can't judge from text. |

5. Contact the pages cited in the most answers first. Move a wrong fact about you to the front if it would cost a buyer money or time. If no page warrants contact, stop. Ask for a factual addition. Paid placements need a clear label, and nobody can promise what an assistant will do with them.
6. Keep the date you contacted them and the date the page changed. Then [repeat the questions](recheck.md).

Don't post fake reviews, plant comments or pay for mentions that aren't labelled. They mislead buyers, and [Google says](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) seeking inauthentic mentions isn't as helpful as it might seem.

## Example

A company sells staff rota software for cafés. Across ten answers, the same two articles appear six times. One lists four competitors and covers shift swaps in detail. The company handles shift swaps too, so it sends the author a two-line entry, the price for a 12-person café and a link to the help page. It also finds that its review site profile still shows last year's price.

## Ask your agent

> Here are my buying questions, the answers and every link [paste]. Count the outside pages cited more than once for each assistant. Open them and tell me who's named, whether we are and what's out of date. Choose the most cited page where contact is justified and draft a factual message using only verified details. If none qualifies, say why. Don't send anything.

Next recipe · [Get cited when nobody knows your brand yet](unknown-brand.md)
