# Install AEO Cookbook

Choose [Codex](README.md#codex), [ChatGPT](#chatgpt), [Claude web](#claude-web) or [Claude Code](README.md#claude-code). For the [terminal install](README.md#terminal-install-for-codex-cursor-github-copilot-and-other-agents), you'll need Git and Node.js 22.20 or newer.

Pick one way per agent. Installing the plugin and the `npx` version in Claude Code gives you the skill twice.

The skill is Markdown, four templates and two optional Python scripts. One reads public pages and one counts your run sheet. There's nothing to build and no API key to add.

## Install from a local copy

Use this if the install command can't read the repository. Sign in to GitHub with an account that has access, then clone it into a separate folder.

```sh
gh repo clone Bloomiro/aeo-cookbook
```

For Claude Code, run these with the path to that folder.

```sh
claude plugin marketplace add "/path/to/aeo-cookbook"
claude plugin install aeo-cookbook@bloomiro
```

For other agents, go back to the project where you want the skill.

```sh
npx skills add "/path/to/aeo-cookbook"
```

## Manual install without Node.js

Download the repository and copy the inner `skills/aeo-cookbook` folder into the right place for your agent.

| Agent | This project | All projects |
|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` |
| [Cursor](https://cursor.com/docs/context/skills) | `.cursor/skills/` | `~/.cursor/skills/` |

You should end up with a path like `.claude/skills/aeo-cookbook/SKILL.md`. On Windows, `~` is your user folder.

## Prepare the skill for upload

Download and extract the repository. Open `skills` and compress the inner `aeo-cookbook` folder. Check that the ZIP contains `aeo-cookbook/SKILL.md` alongside the references, templates and scripts. Review the files before uploading.

On macOS or Linux, you can also run this from a Git checkout. It includes only files from the latest local commit.

```sh
git archive --format=zip --output=aeo-cookbook.zip HEAD:skills aeo-cookbook
```

## ChatGPT

1. Open **Plugins** in the sidebar and select **Skills**.
2. Choose **Add > Upload from your computer**. Select the [skill package](#prepare-the-skill-for-upload) in the format your uploader accepts.
3. Wait for the scan to finish. Review any notices, then [test the skill](#check-the-installation).

[ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) are available to eligible Business, Enterprise, Healthcare and Edu users. Workspace settings can restrict uploads. If the option is missing, [choose a recipe](README.md#find-a-recipe) and paste its steps and final prompt into a chat.

## Claude web

1. Enable code execution and file creation in **Settings > Capabilities**. Your workspace may manage this setting.
2. Open **Plugins > Add > Upload plugin** and select the [skill ZIP](#prepare-the-skill-for-upload).
3. Look under **Your plugins**, then [test the skill](#check-the-installation).

If your sidebar shows **Customize**, open **Customize > Skills > + > Create skill > Upload a skill**. See [Claude's setup guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) for workspace permissions.

## Check the installation

Open a new chat and paste this.

> Use AEO Cookbook. An assistant cites our pricing page but recommends another booking tool because it has single sign-on. We offer it too, but only on the top plan. What would you check?

Your agent should treat the citation and the recommendation as two separate things, then ask what your pricing page says about single sign-on. If it doesn't know the skill, check the folder path and restart the app.

## Update or remove

For the Claude Code plugin, run the one you need and restart Claude Code.

```sh
claude plugin marketplace update bloomiro && claude plugin update aeo-cookbook@bloomiro
claude plugin uninstall aeo-cookbook@bloomiro
```

If you used `npx`, run one of these. Add `-g` if you installed it for all projects.

```sh
npx skills update aeo-cookbook
npx skills remove aeo-cookbook
```

If you copied the folder by hand, replace it or delete it. Keep your own run sheets outside the skill folder so an update can't overwrite them.

## Test the installed scripts

From the installed folder containing SKILL.md, run `python3 -I tests/test_scripts.py`. The tests use fictional answers and simulated page responses. They need no account or live website.

From the repository root, `python3 -m unittest discover -s tests` also checks the guides, links and recipe list.
