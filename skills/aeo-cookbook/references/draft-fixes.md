# Draft a fix someone can ship

Use this when the user asks for a draft, picks fixes from an audit or asks for a full audit. A full audit drafts the top 3 gaps. Otherwise draft only what the user chose, the top-ranked fix first. Never publish, send or merge anything.

## Open each draft with its evidence

Start every draft with a short card, so the reviewer can check it without the audit open.

| Field | What to write |
|---|---|
| Fix | One sentence |
| Evidence | Question IDs, run IDs and the quote or link that decided it |
| Reach | The answers and questions it touches, from the ranking |
| Where | The exact URL, file, profile or contact |
| Facts used | Each fact with the page that verifies it and the date you checked |
| Blanks | Facts only the owner can supply |
| How to check | What shows it's live, and the matched question to ask again |

Leave an unverified fact as a blank, such as `[monthly price for 10 staff]`. Never fill it with an estimate.

## Fit the draft to the gap

Use the [gap reason](measurement.md#why-an-answer-left-you-out) behind the fix.

| Gap | The usual draft |
|---|---|
| `wrong_fact` | A correction where the wrong fact lives, and the right one said plainly on the business's own page. See [wrong facts](wrong-facts.md). |
| `cited_not_chosen` | An edit to the cited page adding the missing reason to choose, such as who it's for, the price for a real case or a limit |
| `named_not_chosen` | An answer to the reason the assistant gave, on the page buyers already visit, if the business really meets it |
| `not_seen` | A short factual note to the outside pages the answers rely on. See [mentions](mentions.md). |
| `no_winner` | One clear answer to that exact question, including who should choose someone else. See [unknown brand](unknown-brand.md). |
| `cannot_serve` | No draft. Say which buyers the business does suit. |

Prefer editing a page that already exists over writing a new one. One page can answer several questions. Don't make a page for every phrasing or place name.

## What a good draft looks like

- **A page section** answers the question in its first two sentences, in the buyer's words. Then it gives the conditions, such as the price for a stated case, limits, the area served or how soon.
- **A comparison** uses the same criteria for every option, gives a dated source for each claim about a competitor and says where the other option is better. Never rank the business first in its own "best" list.
- **A correction or outreach message** stays under 100 words. It says what's wrong or missing, gives the verified fact and links the page that proves it. Check that the publisher is independent first. Warn the user that many won't reply and some will ask for payment, which then needs a label.
- **A forum reply** answers the question, says who the writer works for and is only drafted if the business really fits.
- **Profile text** uses the same name, one-line description, hours and services everywhere. List which profiles disagree today.
- **Markup** follows the [structured data guide](structured-data.md) and matches the visible page.

## Check before handing over

- Every fact traces to a verified source or to the owner.
- There are no invented numbers, reviews, customers or quotes.
- Competitors are described fairly, with sources.
- Prices and limits are text, not images.
- The draft matches what the business really offers. If it doesn't, drop it.

## Hand it over

Save the drafts in a `fixes/` folder next to the audit, one file per fix, numbered in ranked order. If the site's code is in the working folder and the user says yes, make the edit on a new branch and show the diff. Once something goes live, add the URL and date to the audit's `recheck.md`, so the next check compares like with like.
