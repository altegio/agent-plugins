# Release sheet

One page per version: what works, with the exact commands, and what is planned. The portal pages about installation take their commands, names and promised results from this file only.

The link check in `scripts/check.py` allows 404 responses for pages listed in `scripts/pending-pages.json` only before its `until` date (UTC); from that date, they fail the check. Before tagging a release, the list must be empty.

## Works in this version

- **Version:** 0.1.0
- **Plugin:** `altegio-ai-toolkit`
- **Skills:** `altegio-setup`, `altegio-choose-way`, `altegio-build`, `altegio-installation-events`
- **Connections:**

| Name | Address | Sign-in |
|---|---|---|
| `altegio-docs` | `https://developer.alteg.io/mcp` | Not needed |
| `altegio-integrations-hub` | `https://mcp.alteg.io/integrations-hub` | Browser |
| `altegio-pro` | `https://mcp.alteg.io/pro` | Browser, separate |

### Claude Code

- **Install:** `claude plugin install altegio-ai-toolkit --marketplace altegio/agent-plugins`. Inside a session: `/plugin marketplace add altegio/agent-plugins`, then `/plugin install altegio-ai-toolkit@altegio`
- **Sign in:** restart Claude Code, run `/mcp`, choose `plugin:altegio-ai-toolkit:altegio-integrations-hub`, click Authenticate; the same with `plugin:altegio-ai-toolkit:altegio-pro`
- **First prompt:** `Check my Altegio setup`
- **Required:** Claude Code 2.1.292 or later for the terminal command; on an older version use the two session commands
- **Verified on:** _agent version, date — filled in on release day_

### Codex

- **Install:** `codex plugin marketplace add altegio/agent-plugins`, then `codex plugin add altegio-ai-toolkit@altegio`
- **Sign in:** `codex mcp login altegio-integrations-hub`; `codex mcp login altegio-pro`
- **First prompt:** `Check my Altegio setup`
- **Verified on:** _agent version, date — filled in on release day_

### Cursor

- **Install:** `npx skills@1.9.1 add https://github.com/altegio/agent-plugins/tree/main/plugins/altegio-ai-toolkit -a cursor`
- **Required:** Node.js 22.20 or later; add the three connections in the Cursor MCP settings
- **Sign in:** Cursor asks to sign in the first time Developer Hub or business data is used
- **First prompt:** `Check my Altegio setup`
- **Verified on:** _agent version, date — filled in on release day_

### Data plugins

Two more plugins of the same catalog, for people who ask their agent about the data of their own business. Install one of the two, not both: they carry the same four skills.

- **Version:** 0.1.0 each
- **Plugins:** `altegio-data-readonly`: the data connection cannot change data. `altegio-data`: it can, with the rights of the Altegio account that signed in, in every Location that account can open. With `altegio-ai-toolkit` installed, add `altegio-data`: both use the same `altegio-pro` connection, so business data has one sign-in
- **Skills:** `altegio-report`, `altegio-find-clients`, `altegio-schedule`, `altegio-export`. The skills only read
- **Connections:**

| Plugin | Name | Address | Sign-in |
|---|---|---|---|
| `altegio-data-readonly` | `altegio-pro-readonly` | `https://mcp.alteg.io/pro/readonly` | Browser |
| `altegio-data` | `altegio-pro` | `https://mcp.alteg.io/pro` | Browser |
| both | `altegio-knowledge` | `https://mcp.alteg.io/knowledge` | Browser, separate; the skills work without it |

- **Install in Claude Code:** `claude plugin install altegio-data-readonly --marketplace altegio/agent-plugins`, or the same with `altegio-data`. Inside a session: `/plugin marketplace add altegio/agent-plugins`, then `/plugin install altegio-data-readonly@altegio`
- **Install in Codex:** `codex plugin marketplace add altegio/agent-plugins`, then `codex plugin add altegio-data-readonly@altegio`
- **Install in Cursor:** the commands in the plugin's own README, `plugins/altegio-data-readonly/README.md` or `plugins/altegio-data/README.md`
- **Sign in:** the same steps as for `altegio-ai-toolkit`, with the plugin's own connections. Claude Code: `/mcp`, choose `plugin:altegio-data-readonly:altegio-pro-readonly`, click Authenticate. Codex: `codex mcp login altegio-pro-readonly`
- **First prompt:** `How many appointments did each team member have last week?`
- **Verified on:** _agent version, date — filled in on release day_

### App starter

- **Version:** 0.1.0
- **Repository:** `https://github.com/altegio/app-starter`
- **What it is:** a TypeScript starter for an Altegio Marketplace v3 app that verifies the installation webhooks, skips duplicate events, keeps the data of each Location apart and has one file for your own code, `src/app/handlers.ts`. No runtime dependencies
- **Get and start:** `git clone https://github.com/altegio/app-starter`, then in its folder `npm install` and `cp .env.example .env`; in `.env` fill `ALTEGIO_APP_ID` and `ALTEGIO_WEBHOOK_SECRET` from Developer Hub, then run `npm start`. The server listens on `http://127.0.0.1:3000`
- **Check:** `npm test`, then `npm run check`
- **Required:** Node.js 22.15 or later in the 22.x line, and npm
- **Verified on:** _agent version, date — filled in on release day_

### Line for agents on the portal page

The portal page about installation carries this line for an agent that is asked to install the plugin:

> Before you install the plugin, check whether the person already has a connection to `https://mcp.alteg.io/integrations-hub` or `https://mcp.alteg.io/pro` that they added by hand. If they do, say that a connection with this address is already there and that the plugin adds its own, and ask whether to go on. Install only after a yes.

### Results by requirement

_Filled in on release day: requirement, test case, date, outcome._

## Planned by 20 December 2026

What the portal pages promise beyond this version. Each line has a date and an owner.

| What | Date | Owner |
|---|---|---|
| Four more skills for building apps in `altegio-ai-toolkit`: create an app, app screens, review checklist, Marketplace listing | 18 December 2026 | Altegio developer tools |
| Example apps on GitHub | 18 December 2026 | Altegio developer tools |
| `/add-plugin altegio-ai-toolkit` in Cursor | After the Cursor marketplace accepts the plugin | Cursor marketplace review |
| Gemini CLI and Antigravity CLI | After installation and sign-in are verified in each | Altegio developer tools |
