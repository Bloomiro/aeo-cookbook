# Check whether AI search can read your page

15 min · One public page you manage · A page and crawler check

Open the page you want AI assistants to cite. Can you find the answer without logging in, picking a location or downloading a price list?

If your agent can run Python, this covers most of the steps below. It only reads public pages.

```sh
python3 scripts/check_site.py https://example.com/pricing --find "single sign-on"
```

Run it from this skill's folder. Prefer Python 3.11 or newer for HTTP 308 redirects. If the checker stops at a redirect, verify the public destination manually. Check navigation for decision pages the script missed. Raw HTML matches can include hidden text. Verify what a buyer can see. The `json_ld` summary counts script blocks separately. Use [the detailed check](structured-data.md) for conflicting facts or parsing errors. It can't see your firewall, and it can't tell you whether a page is indexed.

## Check the page

1. Follow a public link to it, the way a customer would. Note any redirect, error, login or location picker.
2. Find the deciding detail in the text. A price in a photo or a PDF is harder to use than a sentence.
3. Check whether the detail is in the page before any JavaScript runs. Open **View Page Source** and search for it. Google can run JavaScript. Many AI crawlers can't, or rarely do.
4. Check that the page isn't set to `noindex` or `nosnippet` and that its canonical URL is right. For Google, use URL Inspection in Search Console.

## Check the crawlers

Open `yourdomain.com/robots.txt` and look for the search crawlers. Blocking a training crawler is a separate choice, and you can do that without leaving search.

| Assistant | Used for search | Opens a page for a user | Used for training |
|---|---|---|---|
| [ChatGPT](https://developers.openai.com/api/docs/bots) | `OAI-SearchBot` | `ChatGPT-User` | `GPTBot` |
| [Claude](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) | `Claude-SearchBot` | `Claude-User` | `ClaudeBot` |
| [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) | `PerplexityBot` | `Perplexity-User` | None listed |

For Google, allow `Googlebot` and check the [Search generative AI setting](google.md#check-that-youre-included).

Then check your firewall or CDN. It can block a crawler that `robots.txt` allows. Look in its security settings for rules about bots or AI crawlers. A rule that blocks training may also block crawlers used for both search and training.

List what's confirmed and what you couldn't test. Ask the site owner before changing any access rule. Being readable makes a citation possible, but it doesn't guarantee one.

## What you don't need for Google

[Google says](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) its AI features don't need any of these.

- **An `llms.txt` file.** Google Search ignores it. Keep one if another service you use reads it.
- **Special schema.** There's none to add for AI. Normal structured data can still earn rich results.
- **Pages cut into small chunks.** Write for the person reading.

That's Google's position. It doesn't settle what other assistants do, so never list a missing `llms.txt` as an urgent problem.

## Example

A booking tool shows prices only after you move a slider for the number of staff. The page source has the slider but no prices. Add a plain line under it. "Up to 5 staff costs £29 a month. Up to 20 costs £79." People can compare faster, and crawlers can read it.

## Ask your agent

> Check [public page] for this answer [fact]. Is it in the HTML before JavaScript runs? Check robots.txt for the search crawlers too. Tell me what you could read, where a customer might get stuck and what you couldn't test. Don't change anything.

Next recipe · [Check what a citation actually proves](citations.md)
