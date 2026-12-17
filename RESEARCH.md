# Research behind the recipes

Before trusting a screenshot of an AI recommendation, look for the question. Was the company's name in it? Did the answer link to a source? What happened the next time someone asked?

This is what the recipes rely on, with the limits. We link to official documentation and our own data. Points without a link are general patterns from published tests, so check them against your own answers. Last checked in December 2026.

## One answer doesn't tell you much

Ask an assistant the same question twice and you'll rarely get the same list of brands. How often a brand appears across 60 to 100 answers tells you more than any single list.

Local results move too. A business named once may be missing the next time you ask.

[Compare results before and after a change](skills/aeo-cookbook/references/recheck.md)

## What ChatGPT searches for

[OpenAI explains](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt) that ChatGPT can rewrite one question into several searches. It doesn't search for every answer, and some searches look at only one website. What you see can vary with the plan, the model and whether you're logged in.

The place to find them keeps moving. We checked two saved chats on 16 December 2026, using one account and one model, and the searches were there under the field `queries`. The older names `search_model_queries` and `search_queries` only appeared in the live response.

[See the searches yourself](skills/aeo-cookbook/references/fan-out.md)

## Other websites matter

Brands that are mentioned often across the web, including on YouTube, tend to show up more in AI answers. The link looks stronger than it does for backlinks or the number of pages on a site. Well-known brands may simply get more of everything, so this doesn't show that one more mention causes a recommendation.

Writing your own "best" list is a weaker bet. Google's AI Overviews can cite a list like that and still recommend the competitors named in it.

[Get named on the sites AI already cites](skills/aeo-cookbook/references/mentions.md)

## You can be cited without ranking on page one

Bloomiro matched [2,161 Google AI Overview citations](https://bloomiro.com/blog/google-ai-overview-citations-organic-rankings-study) to organic results for the same searches.

| Where the page appeared | Citations | Share |
|---|---:|---:|
| Positions 1–10 | 954 | 44.1% |
| Positions 11–100 | 412 | 19.1% |
| Outside the first 100 | 795 | 36.8% |

The sample mixes local businesses and software companies. The write-up doesn't give the number of searches or the collection dates, and pages that were never cited aren't in it. It describes this sample. It can't tell you your odds of being cited.

[Repeat the check for one search](skills/aeo-cookbook/references/google.md)

## What Google says

[Google's guide to its AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) says normal SEO still applies. You don't need `llms.txt`, special schema or text written for AI. Your page has to be indexed, allowed to show a snippet and [included in Search generative AI features](https://support.google.com/webmasters/answer/16908024) in Search Console.

The guide also warns against making a page for every variation of a search. Google treats that as scaled content abuse when the goal is to manipulate results.

## What AI crawlers can read

[OpenAI](https://developers.openai.com/api/docs/bots), [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) and [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) each list separate crawlers for search, training or live visits.

Google can run JavaScript. Many AI crawlers can't, or rarely do, including bots that open a page while someone waits for an answer. Test your own pages.

[Check whether AI search can read your page](skills/aeo-cookbook/references/access.md)

## How we built the skill

[Anthropic's skill guide](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) recommends ready-made scripts for repeated checks, templates with examples, and test prompts. That's why the skill has a page check, a script that counts answers, a report template and [test prompts](evals/evals.json).

This supports how the skill is built. It doesn't show that it gets a business recommended more often. We haven't published results for the full set of test prompts yet.

In December 2026 we compared versions 1.2.1 and 1.3.0 on one invented company. It had 48 saved answers, a small mistake on its own blog that touched 4 of them, and 10 outside lists that left it out. Each answered 8 times with one Claude model. Version 1.2.1 led with the blog mistake all 8 times. A draft of 1.3.0 led with the outside lists all 8 times and still reported the mistake. After we shortened its answers, it did so again in 4 more. That's one case we built to test this rule, so it doesn't show how often the skill is right elsewhere.
