# Run a full AEO audit

Start with the decision the buyer needs to make. Finish with the change most likely to help that buyer and a way to check it. Use this guide for an explicit full audit. For a single question, use the [first check](first-check.md).

## Agree on the scope

Identify the business, its official domains, the buyer, market, language and outcome (such as a booking or a successful integration). Use what the user already supplied. State assumptions and ask only when the answer would change the investigation. Separate markets with different offers.

Inventory supplied answers, current public pages and any permitted [saved scans](bloomiro.md). Record the period, assistants and settings actually available. A full audit request alone gives no permission to buy runs, start new chats, publish, contact anyone or edit a site.

### Check who else has the name

Search the business name on its own, then with its category and its town or market. List any other company, product, place or person with the same or a similar name, with its website and what it does. If you find one, check every answer for mix-ups, and say near the top of the report which one is bigger in search results. An answer that gives the other company's facts as this business's is a `wrong_fact`. An answer plainly about the other company isn't a mention. Write `same name: [other company]` in its note. Suggest one plain description of the business that the site, profiles and directories can all use word for word, such as "Lumen, the booking app for UK dog groomers", so assistants can tell the two apart. If nothing turns up, say that you checked.

## Cover the buying decision

Start with [real enquiries](buyer-questions.md) or [Search Console queries](search-console.md). Here is a fictional example for a print shop.

| What the buyer needs | Question | What would settle it |
|---|---|---|
| Discover options | Where can I print a poster in Leeds today? | Location and turnaround |
| Meet a constraint | Who can print one A1 poster before noon? | Minimum order and cutoff |
| Choose | Which Leeds printer can check my file before I pay? | Proofing terms and cost |
| Verify a claim | Does Elm Print check files for free? | Current terms for that service |

A full audit needs **15 to 25 discovery questions** that don't name the business, plus **3 to 5 questions that do**, such as its price, a key feature and how it compares with a rival. Keep those in a separate accuracy check. Use fewer discovery questions only when the business really has fewer distinct buying requirements, and say why. Mix [everyday words and trade words](everyday-words.md), with a matched pair for each main requirement where the two differ. Narrow requests don't need any of this.

Add budget, alternatives, local or technical questions when they could change the shortlist. Stop when each distinct buying requirement is covered or marked missing. Never pad the set with paraphrases to reach a number.

## Account for each question

Use the [coverage sheet](../assets/questions.csv) for planned and observed checks. Give each exact question a stable ID. Repeat the row for each observation with its own run ID. Leave the run ID blank for missing or excluded checks. For each question and assistant, mark **observed**, **missing** or **out of scope**. Reuse matching answers first. If a decisive answer is missing, give the exact prompt and follow the [collection rules](collect-answers.md). Ask the questions closest to a decision three times. Keep repeats separate and label conflicting results. Never simulate a buyer's answer yourself.

Record observed answers in the [run sheet](../assets/runs.csv). Follow [measurement](measurement.md) for counts and [platform differences](platforms.md) for matching. Distinguish a mention, a link to the business and an actual recommendation. If the answer names three options but picks none, record no winner. Give every answer that doesn't recommend the business a [gap reason](measurement.md#why-an-answer-left-you-out). Keep unavailable links unknown. Never enter a missing run as a negative result.

With no answers, complete the [website review](website-audit.md), show proposed questions and identify the first answer worth collecting. Omit scores and claims about who wins. With partial coverage, report the observed subset and show the gaps alongside it.

## Follow the deciding claim

For each distinct reason a buyer might choose differently, trace one example from the answer to the underlying fact. Group repeats by the change that would resolve them.

1. Quote the deciding sentence and record the answer ID. Check the [cited passage](citations.md) for the same market, date, product and plan. Separate what the assistant said from what the source supports.
2. Check [unexpected competitors](recommendations.md) against the identical requirement. Record who qualifies, who fails and what remains unknown. If the business genuinely cannot serve this buyer, exclude that gap from opportunities. A missing mention alone cannot explain a choice.
3. For [incorrect details](wrong-facts.md), compare the current authoritative source with the cited one. For [outside lists](mentions.md), verify eligibility and publisher independence before suggesting contact. Never infer causation from a shared phrase or link.
4. Check whether a buyer can find the proof on the relevant page. Verify [access](access.md) for that exact URL and compare [structured data](structured-data.md) if present. Follow [local checks](local.md) for service areas or [developer checks](developer-tools.md) for integrations.

For example, Elm Print accepts orders before noon but promises pickup at 5 pm. An assistant recommending it for noon pickup has confused two deadlines. If the page already distinguishes them, check the quoted listing before proposing a rewrite.

## Decide and hand over

Use the [ranking rules](../SKILL.md#pick-the-biggest-win). Put buyer harm first, then count unique eligible answers and questions affected by each fix. The gap reasons show which kind of fix each group needs. Show the evidence behind the top choice. When the evidence is weak, recommend a verification step. Leave out speculative work.

Use the [one-page report](../assets/report.md). Add supporting detail only where it changes a decision. For each additional finding give the affected question, evidence, uncertainty, owner, exact change and completion check. If two fixes compete, explain why the second can wait. If nothing warrants a change, say what evidence would reopen the question. For a full audit, draft one ready-to-use fix for each of the top 3 gaps, following the [drafting guide](draft-fixes.md), or fewer if fewer gaps are verified. Drafts stay in the audit folder for review. If there's no count of AI referrals yet, suggest [starting one](ai-referrals.md) before anything ships.

For a reusable audit, save the relevant files below in a new private folder in the user's working directory, unless they requested chat only. Keep the folder outside public repositories. Keep earlier runs intact.

| File | Contents |
|---|---|
| report.md | Decision, scope, coverage, scorecard when supported and limitations |
| questions.csv | question_id, exact question, requirement, assistant, market, language, status, run_id |
| runs.csv | Existing run sheet, one row per observed answer |
| evidence.md | Run IDs, dated links, short supporting quotes and conflicting facts |
| improvements.md | Ranked actions and acceptance checks, if any |
| fixes/ | One draft for each of the top 3 gaps, or the ones the user picked, in ranked order |
| recheck.md | Exact prompts, settings, baseline, referral baseline, shipped fixes with dates, review trigger and what would count as improvement |

Before finishing, reconcile the report with the run IDs. Can someone tell what was never checked, reproduce each count and repeat the [same test](recheck.md)? Verify the edit separately from any later change in recommendations.
