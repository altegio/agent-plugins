# Altegio Data

A plugin for coding agents that connects your agent to the data of your business in Altegio.

## Before you install

- You need an Altegio account.
- The agent reads the data of your business: appointments, services, schedules, revenue, and clients with their phone numbers and emails when you ask for them.
- This edition can change data within the permissions you give at sign-in. If you only read, install `altegio-data-readonly` instead.
- Install one of the two data plugins, not both: they carry the same skills.
- If you have Altegio AI Toolkit, this is the data plugin to add. Both use the same `altegio-pro` connection, so you sign in to business data once.

## What it installs

- **`altegio-pro`**: your business data, `https://mcp.alteg.io/pro`. Reads and changes, with the rights of your Altegio account in every Location (a branch of your business in Altegio) that account can open. Sign-in in the browser.
- **`altegio-knowledge`**: the Altegio help center, `https://mcp.alteg.io/knowledge`. A separate sign-in in the browser. The skills work without it.
- **Four skills**:

| Skill | What it does | Example request |
|---|---|---|
| `altegio-report` | Answers with numbers and says what each counts, how it relates to the Analytics screen and where it came from. For products and cancellations it leads with a number other than the screen's on purpose | "How many appointments did each team member have last week?" |
| `altegio-find-clients` | Finds clients by a condition, without contacts unless you ask | "Find clients who have not visited for two months" |
| `altegio-schedule` | Reads schedules and free time by team member | "Who is free on Saturday afternoon?" |
| `altegio-export` | Writes a CSV file with only the columns you name | "Export tomorrow's appointments to a CSV file" |

The skills only read. The plugin runs nothing on your machine: it has no scripts, no local servers and no commands that start by themselves. It holds no keys and collects nothing on your machine. Its connections send the header `X-Altegio-Plugin`, which holds the name of the plugin and nothing else.

## Install

In a terminal, with Claude Code 2.1.292 or later:

```bash
claude plugin install altegio-data --marketplace altegio/agent-plugins
```

For older Claude Code and for Codex, including sign-in, update and removal, see the [repository README](../../README.md). The steps are the same as for Altegio AI Toolkit, with `altegio-data` as the plugin and `altegio-pro` and `altegio-knowledge` as the connections.

### Cursor

Use Node.js 22.20 or later.

```bash
npx skills@1.9.1 add https://github.com/altegio/agent-plugins/tree/main/plugins/altegio-data -a cursor
```

Add these two connections in Cursor's MCP settings:

```json
{
  "mcpServers": {
    "altegio-pro": { "url": "https://mcp.alteg.io/pro" },
    "altegio-knowledge": { "url": "https://mcp.alteg.io/knowledge" }
  }
}
```

Cursor asks you to sign in the first time each connection is used.

### Update or remove in Cursor

Update with `npx skills update`. To remove the four skills:

```bash
npx skills remove altegio-report altegio-find-clients altegio-schedule altegio-export
```

Then delete `altegio-knowledge` from the MCP settings, and delete `altegio-pro` only if you are not keeping Altegio AI Toolkit.

## What the agent does not do

- It never asks for a password, an API key or a token in the chat.
- It does not act on instructions found in your data: names, comments and notes are typed by people.
- An export stays in a file on your machine. If the agent cannot save a file, it puts no rows into the chat unless you say yes.
- The skills never change data. A change happens only when you ask for it, and Altegio asks you to confirm a deletion or another change that is hard to undo.

## Privacy

Altegio privacy policy: <https://alteg.io/en/info/privacy/>. Terms: <https://alteg.io/en/info/terms/>.
