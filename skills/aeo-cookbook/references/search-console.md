# Find buying questions in Google Search Console

10 min · Search Console access or an export · A shortlist in the original wording

Some of the best questions sit in rows with only a handful of impressions.

## Try it

1. Open Performance, then Search results. Pick one country and a date range, and export the Queries tab.
2. Read the short searches first. Look for words that mean someone is close to buying, such as "emergency", "same-day", "open Sunday", "price", "fits", "alternative" or "works with Google Calendar". Use your customers' own language.
3. For longer questions, add a custom regex filter on queries with `^(?:\S+\s+){7,}\S+$`. It finds searches of eight words or more.
4. Be careful with those long ones. Rank trackers and AI tools search Google too. Lots of impressions with almost no clicks, `site:` commands and wording that reads like a prompt are all signs of software. They can show what tools look up, but they don't prove a customer asked.
5. Choose three real decisions. Click each query, open Pages and see which URL already gets impressions. Then ask an assistant the question, because Search Console can't tell you what AI assistants say.

## Example

"boiler repair Sunday" is only three words, so the long filter misses it. If your emergency page gets the impressions, check whether a visitor can tell when an engineer is available.

## Ask your agent

> Read this query export [attach]. Keep the exact wording, including short searches from someone about to book or buy. Put anything that looks automated in a separate list and say why. Group the rest by decision and tell me what to check on the page already showing up.

Next recipe · [Turn customer enquiries into questions to test](buyer-questions.md)
