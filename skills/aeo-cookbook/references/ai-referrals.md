# Count the visits and customers AI sends you

20 min · Your analytics or booking records · A baseline to compare after a change

Being mentioned more only matters if people then book, buy or sign up. Start counting before you change anything, so the [recheck](recheck.md) has something to compare.

## Try it

1. In your analytics, look for visits referred by an assistant's site, such as chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com and claude.ai. ChatGPT often adds `utm_source=chatgpt.com` to its links, so check the source field as well as the referrer. Use the values that actually appear in your data.
2. Put them in one "AI assistants" channel or saved report. In Google Analytics 4, a custom channel group does this. Menus move, so follow the tool's current help pages.
3. Connect that channel to what counts as a customer for you, such as a booking, order, trial or form. Count those as well as visits.
4. Add "An AI assistant like ChatGPT" to "How did you hear about us?" on your forms, with a box for which one. Ask callers the same question. Many AI visits arrive without a referrer, and a phone call never shows up in analytics.
5. Clicks from Google's AI Overviews and AI Mode look like normal Google search in analytics. Use the [Generative AI performance report](google.md#check-that-youre-included) in Search Console for those.
6. Write down the last 30 days as your baseline, with the dates and what you counted.

## See which pages assistants open

If you can read your server or CDN logs, count visits from `ChatGPT-User`, `Claude-User` and `Perplexity-User`. These open a page while someone waits for an answer, so they show which pages assistants are using now. Anyone can fake a user agent, so where a company publishes its IP ranges, check against them before trusting the totals. Start from the [crawler table](access.md#check-the-crawlers). [Bing Webmaster Tools](platforms.md) can also show which of your pages Microsoft's AI cited.

## What the numbers can't tell you

Referral counts are a minimum, not a total. A rise after a change doesn't prove the change caused it. Compare it with a question you didn't work on. Keep customers' names and messages out of shared sheets.

## Example

This example is made up. A mobile dog groomer takes most bookings by phone. Analytics shows four visits from chatgpt.com last month and no online bookings. After they start asking every new caller how they heard about the business, 2 of the next 30 say ChatGPT. That's a small number, but the next recheck now has a baseline.

## Ask your agent

> Help me count the visits and customers we get from AI assistants. We use [analytics tool] and customers reach us by [form, phone, checkout]. Give me the steps for our tool, the question to ask callers and a baseline table to fill in. Tell me which steps you couldn't check against the current version of the tool. Don't change any settings.

Next recipe · [Repeat the same checks after a change](recheck.md)
