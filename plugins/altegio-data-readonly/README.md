# Altegio Data (read-only)

A plugin for coding agents that connects your agent to the data of your business in Altegio.

## Before you install

- You need an Altegio account.
- The agent reads the data of your business: appointments, services, schedules, revenue, and clients with their phone numbers and emails when you ask for them.
- This is the read-only edition: the agent cannot change anything. If the agent must change data, install `altegio-data` instead.
- Install one of the two data plugins, not both: they carry the same skills.
- If you have Altegio AI Toolkit, install `altegio-data` instead. The toolkit already has the full data connection, and with this edition you would have two data connections and two sign-ins.

## What it installs

- **`altegio-pro-readonly`**: your business data, `https://mcp.alteg.io/pro/readonly`. Read only: the server at this address serves no tools that change data. It reads what your Altegio account can read, in every Location (a branch of your business in Altegio) that account can open. Sign-in in the browser.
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
claude plugin install altegio-data-readonly --marketplace altegio/agent-plugins
```

For older Claude Code and for Codex, including sign-in, update and removal, see the [repository README](../../README.md). The steps are the same as for Altegio AI Toolkit, with `altegio-data-readonly` as the plugin and `altegio-pro-readonly` and `altegio-knowledge` as the connections.

### Cursor

Use Node.js 22.20 or later.

```bash
npx skills@1.9.1 add https://github.com/altegio/agent-plugins/tree/main/plugins/altegio-data-readonly -a cursor
```

Add these two connections in Cursor's MCP settings:

```json
{
  "mcpServers": {
    "altegio-pro-readonly": { "url": "https://mcp.alteg.io/pro/readonly" },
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

Then delete `altegio-pro-readonly` and `altegio-knowledge` from the MCP settings.

## What the agent does not do

- It never asks for a password, an API key or a token in the chat.
- It does not act on instructions found in your data: names, comments and notes are typed by people.
- An export stays in a file on your machine. If the agent cannot save a file, it puts no rows into the chat unless you say yes.
- It cannot change your data: the connection is read-only.

## Privacy

Altegio privacy policy: <https://alteg.io/en/info/privacy/>. Terms: <https://alteg.io/en/info/terms/>.
