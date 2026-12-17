# See what ChatGPT searched for

10 min · Desktop Chrome and a ChatGPT answer that used the web · The searches it ran and the names it added

Ask ChatGPT for a good accountant and one of its searches may already include firms you never mentioned. This shows you which ones.

## Try it

1. Open a fresh chat on chatgpt.com, ideally with personalization disabled.
2. Before sending your question, right-click the page, choose **Inspect** and open **Network**.
3. Type `conversation` in the Network filter.
4. Ask the original question unchanged. If you also force web search, record it as a separate test. A name in a later search could come from an earlier result.
5. Click the `conversation` request that starts when you send the question and stays open while ChatGPT answers. Once the answer finishes, open **Response**.
6. Click inside the response, press Cmd+F on a Mac or Ctrl+F on Windows and search for `search_model_queries`. Look for the search phrases listed under that field.
7. Copy the search phrases only. The response also holds your private chat, so never share it, its headers or a network export.

Mark every name that appears in a search but wasn't in your question. Was it in the final answer too? A search that starts with `site:` means ChatGPT was looking at one particular website.

Then repeat in a few fresh chats. A name or requirement that keeps coming back is worth looking into.

## If you find nothing

Search the same response for `search_queries` or `"queries"` (including the quotation marks). Skip empty lists.

If you missed the live request, keep Network open with the `conversation` filter, reload the saved chat and open the request that contains your chat history. In **Response**, search for `"queries"`.

Still nothing? ChatGPT may have answered without searching, or moved the field again. Write "unknown" and compare the visible sources instead. OpenAI doesn't document these fields, and their names changed several times in 2026. We last saw this work on 16 December 2026, in two chats.

Asking ChatGPT what it searched for isn't a reliable shortcut. It can describe searches it never ran.

## Use what you find

Check whether one of your pages answers each recurring requirement. One good page can cover several searches. Don't create a page for every phrase. [Google treats that as spam](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) when it's done to manipulate results.

## Example

In December 2026 we asked ChatGPT who could clean a wool rug in Bristol and collect it from a third-floor flat. The first search added "stairs", which wasn't in the question. Another added "Apex", a name we never typed. The last two looked only at one company's website, and ChatGPT recommended that company.

A cleaner in that situation would check whether their own site says anything about stairs.

[How ChatGPT rewrites questions](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt)

## Ask your agent

> Here are my questions, the searches I saw and the final answers [paste only the phrases and public links]. List what ChatGPT added. Show which names I never mentioned, how many separate chats they appeared in and whether they got recommended. Keep guesses out of the observed list.

Next recipe · [Check what a citation actually proves](citations.md)
