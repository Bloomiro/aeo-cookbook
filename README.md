# AEO Cookbook

17 practical recipes for getting your business mentioned, cited and recommended by AI.

Built by [Bloomiro](https://bloomiro.com/) and available as a free agent skill for your AI agent.

AEO stands for answer engine optimization. Find out which businesses AI assistants recommend, which sources they cite and what they get wrong about yours. Made for SaaS, online shops and local services.

Run a [full audit](skills/aeo-cookbook/references/full-audit.md) or [see what ChatGPT searched for](skills/aeo-cookbook/references/fan-out.md) before it answered a specific question.

[Install the skill](#install-the-skill) · [Browse all 17 recipes](#find-a-recipe) · [Check the research](RESEARCH.md)

## Install the skill

### Codex

Paste this into Codex to install the skill across your projects.

> Use $skill-installer to install skills/aeo-cookbook from the GitHub repository Bloomiro/aeo-cookbook.

In your next message, try “Use $aeo-cookbook to audit example.com.” If the skill doesn't appear, restart Codex. See [Codex skills](https://developers.openai.com/codex/skills/) for other install locations.

### ChatGPT and Claude on the web

[Prepare the skill for upload](INSTALL.md#prepare-the-skill-for-upload), then pick your app.

- **ChatGPT** · Open **Plugins > Skills > Add > Upload from your computer**. [Check workspace access](INSTALL.md#chatgpt).
- **Claude** · Open **Plugins > Add > Upload plugin** and choose the skill ZIP. [See the older Claude menu](INSTALL.md#claude-web).

If uploads are unavailable, [pick a recipe](#find-a-recipe) and paste its steps and closing prompt into a chat.

### Claude Code

Run these two commands inside Claude Code.

```
/plugin marketplace add Bloomiro/aeo-cookbook
/plugin install aeo-cookbook@bloomiro
```

Then ask "run an AEO audit for example.com", or type `/aeo-cookbook:aeo-cookbook`.

Prefer your terminal? Run these instead.

```sh
claude plugin marketplace add Bloomiro/aeo-cookbook
claude plugin install aeo-cookbook@bloomiro
```

### Terminal install for Codex, Cursor, GitHub Copilot and other agents

Open a terminal in your project and run this with Node.js and Git installed. Choose your agent when prompted.

```sh
npx skills add Bloomiro/aeo-cookbook
```

Add `-g` to use it across all your projects. If Git can’t access the repo, [install from a local copy](INSTALL.md#install-from-a-local-copy).

<details>
<summary><strong>Install directly for Codex, Cursor, GitHub Copilot, Gemini CLI, OpenCode or Windsurf</strong></summary>

| Agent | Run in your project |
|---|---|
| Codex | `npx skills add Bloomiro/aeo-cookbook -a codex` |
| Cursor | `npx skills add Bloomiro/aeo-cookbook -a cursor` |
| GitHub Copilot | `npx skills add Bloomiro/aeo-cookbook -a github-copilot` |
| Gemini CLI | `npx skills add Bloomiro/aeo-cookbook -a gemini-cli` |
| OpenCode | `npx skills add Bloomiro/aeo-cookbook -a opencode` |
| Windsurf | `npx skills add Bloomiro/aeo-cookbook -a windsurf` |

</details>

[Install without Node.js](INSTALL.md#manual-install-without-nodejs) · [Full setup guide](INSTALL.md) · [Check your install](INSTALL.md#check-the-installation) · [Update or remove](INSTALL.md#update-or-remove)

## What to ask your agent

> Where does [business] stand in AI answers, and what should I do next? Start with the numbers, then show me the biggest opportunity, any quick fix and how I'll know each one is done.

A pasted answer or public website is enough to start. If your agent has the [Bloomiro MCP tools](skills/aeo-cookbook/references/bloomiro.md), it can check saved answers and sources for a recurring problem.

To track a fix with your team, ask for it explicitly.

> Save the directory correction we agreed on in Bloomiro Action Center for [domain]. Update the existing task if there is one. Don't send the correction.

The agent checks the shared board first. Without write access, you get a task draft to copy. You can use every recipe without Bloomiro.

These prompts work in any AI agent with the skill installed. Open a new chat in your project. Give it your website and a question your customers actually ask.

> Use AEO Cookbook to audit [website]. Suggest five questions someone in Manchester might ask an AI assistant like ChatGPT before hiring a heat pump installer.

If you already have an answer, paste it with the source links and try this.

> An AI assistant linked to the sizing guide on [website] but recommended another shop. Compare both product pages. Which details support that recommendation?

Or go straight to the problem.

> Gemini says [business] charges per user. The pricing page says per booking. Check the cited sources for the old pricing and draft a correction.

The skill picks a recipe based on what you ask. If your agent can’t access a particular assistant, it gives you the exact question to run there and tells you what to bring back.

## Find a recipe

Each recipe includes the steps, a worked example and a prompt you can copy.

### Start here

- 01 · [Run your first AEO audit](skills/aeo-cookbook/references/first-check.md)
- 02 · [Audit a website before you have any AI answers](skills/aeo-cookbook/references/website-audit.md)
- 03 · [Turn customer enquiries into questions to test](skills/aeo-cookbook/references/buyer-questions.md)
- 04 · [Find buying questions in Google Search Console](skills/aeo-cookbook/references/search-console.md)
- 05 · [Ask in your customers' words, not your industry's](skills/aeo-cookbook/references/everyday-words.md)

### Searches and citations

- 06 · [See what ChatGPT searched for](skills/aeo-cookbook/references/fan-out.md)
- 07 · [Check what a citation actually proves](skills/aeo-cookbook/references/citations.md)
- 08 · [Get named on the sites AI already cites](skills/aeo-cookbook/references/mentions.md)
- 09 · [Get cited when nobody knows your brand yet](skills/aeo-cookbook/references/unknown-brand.md)

### Recommendations

- 10 · [Find out why a competitor got recommended](skills/aeo-cookbook/references/recommendations.md)
- 11 · [Check who gets recommended in your area](skills/aeo-cookbook/references/local.md)
- 12 · [Correct a wrong price, opening time or feature](skills/aeo-cookbook/references/wrong-facts.md)

### Your website and results

- 13 · [Compare Google AI Overview citations with organic rankings](skills/aeo-cookbook/references/google.md)
- 14 · [Check whether AI search can read your page](skills/aeo-cookbook/references/access.md)
- 15 · [Turn your own data into a study worth citing](skills/aeo-cookbook/references/study.md)
- 16 · [Count the visits and customers AI sends you](skills/aeo-cookbook/references/ai-referrals.md)
- 17 · [Repeat the same checks after a change](skills/aeo-cookbook/references/recheck.md)

## What your agent can check for you

Give it a website and it can run a small [page check](skills/aeo-cookbook/scripts/check_site.py). It reports which AI search crawlers `robots.txt` allows, whether the page blocks indexing, which prices can be read without JavaScript and the words around each price. Add `--sitemap 20` to check pages from the sitemap too, one a second. It needs Python 3.8 or newer, only reads public pages and changes nothing. Without Python, your agent can follow the manual steps.

For a [structured data check](skills/aeo-cookbook/references/structured-data.md), try this with a public page or paste the markup. No Bloomiro account is needed.

> Check the JSON-LD on [page]. Does it describe the same product and offer a buyer sees? Show me any conflict and draft the smallest correction you can verify. Leave the page unchanged.

It can also [count your run sheet](skills/aeo-cookbook/scripts/scorecard.py). You get the results for each assistant, the brands named most, the questions and outside pages behind the answers that leave you out, and why each answer left you out. If you tested matched pairs, it compares trade wording with everyday wording too.

## Run a full audit

> Run a full AEO audit for [website] for [buyer] in [market]. Use the answers I have, show which questions are still open and give me the first change to make and how to verify it.

The [full audit](skills/aeo-cookbook/references/full-audit.md) follows buyers from discovery to a decision. It checks why a competitor was suggested, verifies key claims and separates missing evidence from missed recommendations. For a developer product, it also [checks the path from the docs to a working example](skills/aeo-cookbook/references/developer-tools.md).

Start with the [one-page report](skills/aeo-cookbook/assets/report.md). Keep the questions, answer records and supporting evidence for a repeat check. With only a website, you get a page review and questions to test. Scores require observed answers.

## Measure the results

An answer can cite your website and recommend a competitor. Track each outcome separately.

- **Mention** · Did the answer name your business?
- **Citation** · Did it link to your site as a source?
- **Recommendation** · Did it suggest choosing your business?

Also note whether the answer was correct and who got recommended instead of you. When you weren't recommended, note [why](skills/aeo-cookbook/references/measurement.md#why-an-answer-left-you-out), because a wrong fact, a missing mention and a page that's cited but not chosen each need a different fix. Keep it all in the [CSV template](skills/aeo-cookbook/assets/runs.csv) and ask your agent to count the results.

A few answers can reveal an error. For a change over time, [compare like-for-like answers](skills/aeo-cookbook/references/measurement.md) across several days. A change in the counts alone cannot establish what caused it.

To see whether any of it turns into customers, [count the visits and enquiries AI sends you](skills/aeo-cookbook/references/ai-referrals.md) before you change anything. When you're ready to act, your agent can [draft the fix](skills/aeo-cookbook/references/draft-fixes.md) with its evidence attached, for you to review.

[How the numbers work](skills/aeo-cookbook/references/measurement.md) · [Research behind the recipes](RESEARCH.md) · [MIT License](LICENSE)
