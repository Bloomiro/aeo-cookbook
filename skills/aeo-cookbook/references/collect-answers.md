# Collect answers you can trust

Use this when new answers are needed and the user has agreed to collect them. A request for a full audit isn't permission to start chats, run agents or spend credits.

## Keep each answer clean

An answer is only evidence of what a buyer sees if nothing else steered it.

- Use a fresh chat for every question. Use the assistant's temporary or no-history mode, or log out where that's allowed, and write down which.
- Leave the business and its competitors out unless the question is meant to name them. Save the first answer before asking anything else.
- In the [run sheet](../assets/runs.csv), record the assistant, the model if shown, the date, the market, the language and whether it searched the web. Put the chat mode in `settings`.
- Save the whole answer with its links. The app's copy button usually keeps them. If a screenshot cuts the links off, `cited` is unknown.

Memory, personalization and location can change the answer. If any were on, record that in `settings` instead of throwing the answer away.

## When an agent asks for you

Some assistants can be asked from a terminal. For example, Claude Code can run `claude -p "<question>"` from an empty folder. Ask the user first, because each run uses their account. Mark these answers as agent runs in `settings`. They can differ from what a buyer sees in the app.

An empty folder keeps project instructions out, but user-level instructions and memory can still load. Check them for the business or competitor names first. If you can't check, mark the run as possibly influenced. A subagent that shares your conversation already knows the business, so its answer never counts. Never write an answer yourself in place of an assistant's.

For assistants you can't reach, fill in the [collection sheet](../assets/collection-sheet.md) and give it to the user. It lists each question once, the settings to use and what to bring back.

## How many times to ask

The same question can get a different answer a few minutes later. Decide how many times to ask before you start.

- **To catch an error,** one answer is enough.
- **For questions closest to a decision,** such as a hard requirement, a comparison, price or alternatives, ask three times in separate fresh chats. Report "named in 2 of 3", not yes or no.
- **To compare two periods or two wordings,** read [how many answers you need](measurement.md#how-many-answers-you-need) first.

Give each repeat its own row and run_id, such as `rug-chatgpt-01a`, `01b` and `01c`. The [scorecard](measurement.md#the-scorecard) lists questions whose repeats disagree. Treat a one-answer difference between two businesses as noise.

## Keep surfaces apart

App answers, API or agent runs, Google AI Overviews, AI Mode and each country get their own rows and settings. Compare each only with its own kind. If buyers come from several countries, ask a few questions from a second market and report them separately.
