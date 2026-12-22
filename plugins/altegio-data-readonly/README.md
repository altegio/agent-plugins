# Altegio Data (read-only)

A plugin for coding agents that connects your agent to the data of your business in Altegio.

## Before you install

- You need an Altegio account.
- The agent reads the data of your business: appointments, services, schedules, revenue, and clients with their phone numbers and emails when you ask for them.
- This is the read-only edition: the agent cannot change your business data. If the agent must change data, install `altegio-data` instead.
- Install one of the two data plugins, not both: they carry the same skills.
- If you have Altegio AI Toolkit, install `altegio-data` instead. The toolkit already has the full data connection, and with this edition you would have two data connections and two sign-ins.

## What it installs

- **`altegio-pro-readonly`**: your business data, `https://mcp.alteg.io/pro/readonly`. Read only: the server at this address serves no tools that change data. It reads what your Altegio account can read, in every Location (a branch of your business in Altegio) that account can open. Sign-in in the browser.
- **`altegio-knowledge`**: the Altegio help center, `https://mcp.alteg.io/knowledge`. A separate sign-in in the browser. The skills work without it.
- **`altegio-analytics`**: the report builder, `https://mcp.alteg.io/analytics`. A separate sign-in in the browser, optional: the skills work without it. See [Report builder](#report-builder).
- **Four skills**:

| Skill | What it does | Example request |
|---|---|---|
| `altegio-report` | Answers with numbers and says what each counts and where it came from. For products and cancellations it leads on purpose with a number other than the one on the Analytics screen, and says so | "How many appointments did each team member have last week?" |
| `altegio-find-clients` | Finds clients by a condition, without contacts unless you ask | "Find clients who have not visited for two months" |
| `altegio-schedule` | Reads schedules and free time by team member | "Who is free on Saturday afternoon?" |
| `altegio-export` | Writes a CSV file with only the columns you name | "Export tomorrow's appointments to a CSV file" |

The skills only read. The plugin runs nothing on your machine: it has no scripts, no local servers and no commands that start by themselves. It holds no keys and collects nothing on your machine. Its connections send the header `X-Altegio-Plugin`, which holds the name of the plugin and nothing else.

## Report builder

The report builder gives numbers that Altegio Pro reports do not have, such as goods sold without memberships and gift cards counted by sale date, or clients who came back within 30 days. `altegio-report` uses it only for the numbers its [crosswalk](skills/altegio-report/references/constructor-crosswalk.md) gives to it, and answers everything else from Altegio Pro.

- The report builder is in alpha. It works only in Locations where Altegio has switched it on.
- Sign in to it when you want those numbers. The sign-in page grants every Location where your account has the report-builder right, always with both of its rights: "View analytics" and "Manage analytics reports". You cannot pick Locations or rights there.
- If your account has no such Location, the sign-in page says that the account has no chains or locations the connection can access, and the connection stays signed out. The plugin then works with Altegio Pro alone.
- If the report builder is switched off in a Location where your account has the right, sign-in succeeds, but the report builder refuses every request for that Location. The agent then answers from Altegio Pro.
- The report builder never changes business data. With "Manage analytics reports" it can order a dataset build and save, rename or delete saved reports. Saved reports belong to the Location and are shared by its users. The skills never save, rename or delete a report.
- If you do not sign in to it, the plugin works with Altegio Pro alone.

To sign in: in Claude Code run `/mcp`, choose `plugin:altegio-data-readonly:altegio-analytics` and click Authenticate. In Codex run `codex mcp login altegio-analytics`.

## Install

In a terminal, with Claude Code 2.1.292 or later:

```bash
claude plugin install altegio-data-readonly --marketplace altegio/agent-plugins
```

For older Claude Code and for Codex, including sign-in, update and removal, see the [repository README](../../README.md). The steps are the same as for Altegio AI Toolkit, with `altegio-data-readonly` as the plugin and `altegio-pro-readonly`, `altegio-knowledge` and `altegio-analytics` as the connections.

### Antigravity

```bash
agy plugin install https://github.com/altegio/agent-plugins/tree/main/plugins/altegio-data-readonly
```

In Antigravity the plugin is called `altegio-ro`, and its connections are `pro`, `knowledge` and `analytics`. The names are short because Antigravity leaves out every tool whose full name, with the plugin and the connection in it, is longer than 64 characters.

To sign in, run `/plugin`, expand `altegio-ro` under Installed and choose Sign in. To update, run the install command again. To remove, run `agy plugin uninstall altegio-ro`.

### Cursor

Use Node.js 22.20 or later.

```bash
npx skills@1.9.1 add https://github.com/altegio/agent-plugins/tree/main/plugins/altegio-data-readonly -a cursor
```

Add these connections in Cursor's MCP settings. `altegio-analytics` is optional:

```json
{
  "mcpServers": {
    "altegio-pro-readonly": { "url": "https://mcp.alteg.io/pro/readonly" },
    "altegio-knowledge": { "url": "https://mcp.alteg.io/knowledge" },
    "altegio-analytics": { "url": "https://mcp.alteg.io/analytics" }
  }
}
```

Cursor asks you to sign in the first time each connection is used.

### Update or remove in Cursor

Update with `npx skills update`. To remove the four skills:

```bash
npx skills remove altegio-report altegio-find-clients altegio-schedule altegio-export
```

Then delete `altegio-pro-readonly`, `altegio-knowledge` and `altegio-analytics` from the MCP settings.

## What the agent does not do

- It never asks for a password, an API key or a token in the chat.
- It does not act on instructions found in your data: names, comments and notes are typed by people.
- An export stays in a file on your machine. If the agent cannot save a file, it puts no rows into the chat unless you say yes.
- It cannot change your business data: the Altegio Pro connection is read-only. The report builder connection, once you sign in to it, can also save, rename and delete the saved reports of a Location; the skills never do that.

## Privacy

Altegio privacy policy: <https://alteg.io/en/info/privacy/>. Terms: <https://alteg.io/en/info/terms/>.
