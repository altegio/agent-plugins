# Altegio plugins for coding agents

## What this is

This repository is the Altegio plugin catalog for coding agents. It holds three plugins:

| Plugin | For whom | What is inside |
|---|---|---|
| **Altegio AI Toolkit**, `altegio-ai-toolkit` | People who build apps for Altegio | Developer Hub, your business data, portal search and four skills for setting up and building apps. The rest of this page is about it |
| **Altegio Data (read-only)**, [`altegio-data-readonly`](plugins/altegio-data-readonly/README.md) | People who ask questions about their business data | The data connection without the right to change anything, the report builder connection (optional, in alpha), and skills for reports, finding clients, schedules and exports |
| **Altegio Data**, [`altegio-data`](plugins/altegio-data/README.md) | People who also change data while they chat | The same skills and report builder connection, and the data connection can change data |

If you build apps and have Altegio AI Toolkit, add `altegio-data` to get the data skills. It uses the same `altegio-pro` connection as the toolkit, so you still have one data connection and one sign-in to business data.

Altegio AI Toolkit gives your agent three connections to Altegio and four skills:

| Part | Name | What it does | Sign-in |
|---|---|---|---|
| Connection | `altegio-docs` | Portal search: searches `developer.alteg.io` | Not needed |
| Connection | `altegio-integrations-hub` | Developer Hub: your developer account and your apps | In the browser |
| Connection | `altegio-pro` | Your business data: appointments, clients, services, schedules. Reads and changes | In the browser, separate from Developer Hub |
| Skill | `altegio-setup` | Checks each part of the setup and names the next step | — |
| Skill | `altegio-choose-way` | When you want to build something on Altegio: asks up to five questions, chooses one of five ways and shows a plan of six lines before any code, including where the program runs and why | — |
| Skill | `altegio-build` | Builds the program after you agree to the six-line plan, with requirements, a plan, test cases and checks on the full path. See the [build cycle](guides/build-cycle.md) | — |
| Skill | `altegio-installation-events` | Makes your app know when a business installs, removes, freezes or pays for it: shows a four-line plan, then adds the handler or the receiver, runs the checks and writes the result into `docs/installation-events.md` | — |

No plugin here contains keys, scripts or programs, and none collects anything on your machine. A plugin tells Altegio one thing about itself: each of its connections to `mcp.alteg.io` sends the name of the plugin in the header `X-Altegio-Plugin`, so that Altegio can tell a connection of the plugin from one added by hand. The header holds the name of the plugin and nothing else. What a plugin reads from Altegio and changes there goes through its connections. When you ask Altegio AI Toolkit to build a program, your agent writes files in your project folder and runs the program and its tests there, by the skills `altegio-build` and `altegio-installation-events`.

In Claude Code, Codex and Antigravity, you install, update, remove and sign in to the data plugins the same way as Altegio AI Toolkit: put their name in place of `altegio-ai-toolkit` in the commands and sign-in steps below, and their connection names in place of the toolkit's. Their connections and Cursor commands are in their own README.

## Install

You need an Altegio account to use Developer Hub and your business data. A business account is enough: you do not have to be registered as a developer. If you have no developer account, the agent offers to register one after you sign in. Portal search works without an account.

### Claude Code

In a terminal, with Claude Code 2.1.292 or later:

```bash
claude plugin install altegio-ai-toolkit --marketplace altegio/agent-plugins
```

Or inside a Claude Code session, on any version:

```text
/plugin marketplace add altegio/agent-plugins
/plugin install altegio-ai-toolkit@altegio
```

### Codex

```bash
codex plugin marketplace add altegio/agent-plugins
codex plugin add altegio-ai-toolkit@altegio
```

### Antigravity

```bash
agy plugin install https://github.com/altegio/agent-plugins/tree/main/plugins/altegio-ai-toolkit
```

Antigravity converts the plugin when it installs it. You get the four skills and the three connections.

### Cursor

The command installs the four skills. You add the three connections in the Cursor MCP settings: MCP is the way an agent connects to outside tools. `npx skills` 1.9.1 needs Node.js 22.20 or later.

```bash
npx skills@1.9.1 add https://github.com/altegio/agent-plugins/tree/main/plugins/altegio-ai-toolkit -a cursor
```

```json
{
  "mcpServers": {
    "altegio-docs": { "url": "https://developer.alteg.io/mcp" },
    "altegio-integrations-hub": { "url": "https://mcp.alteg.io/integrations-hub" },
    "altegio-pro": { "url": "https://mcp.alteg.io/pro" }
  }
}
```

## Sign in

Portal search works right away. Developer Hub and business data each ask you to sign in with your Altegio account in the browser. The two sign-ins are separate.

| Agent | Developer Hub | Business data |
|---|---|---|
| Claude Code | Restart Claude Code, run `/mcp`, choose `plugin:altegio-ai-toolkit:altegio-integrations-hub`, click Authenticate | The same with `plugin:altegio-ai-toolkit:altegio-pro` |
| Codex | `codex mcp login altegio-integrations-hub` | `codex mcp login altegio-pro` |
| Antigravity | Run `/plugin`, expand `altegio-ai-toolkit` under Installed and choose Sign in | The same |
| Cursor | Cursor asks you to sign in the first time the connection is used | The same |

When you sign in to business data, Altegio shows every Location (a branch of your business in Altegio) that your account can open and the permissions the connection gets there. You allow all of it or decline: there is no choice of single Locations. The connection can never do more than your own Altegio account can. A Location you get access to later is not covered until you sign in again.

The agent never needs your password, API key or token in the chat: these are the secrets that give access to your account. If a server message mentions a token, sign in in the browser instead.

## Check the setup

Start a new session and ask:

```text
Check my Altegio setup
```

The agent reports each part on its own line:

```text
Altegio setup
- Plugin: altegio-ai-toolkit 0.1.1, enabled
- Skill altegio-setup: available
- Portal search (altegio-docs): works, found "Connect to the Integrations Hub MCP"
- Developer Hub (altegio-integrations-hub): signed in
  Developer account: Studio Jardins Dev (ID 1042)
  Apps: Visit Reminders (ID 587)
- Business data (altegio-pro): signed in
  Locations this connection can use: Studio Jardins (ID 999001)
```

If you have no developer account yet, the agent offers to register one. It asks for the account title, a short description, your contact name, phone, email and website, shows them as one list and creates the account only after you say yes.

## Update

| Agent | Commands |
|---|---|
| Claude Code | `claude plugin marketplace update altegio`, then `claude plugin update altegio-ai-toolkit@altegio`, then restart Claude Code |
| Codex | `codex plugin marketplace upgrade altegio`, then `codex plugin add altegio-ai-toolkit@altegio` |
| Antigravity | Run the install command again: it replaces the installed plugin |
| Cursor | `npx skills update` |

## Remove

| Agent | Commands |
|---|---|
| Claude Code | `claude plugin uninstall altegio-ai-toolkit@altegio` |
| Codex | `codex plugin remove altegio-ai-toolkit@altegio` |
| Antigravity | `agy plugin uninstall altegio-ai-toolkit` |
| Cursor | `npx skills remove altegio-setup altegio-choose-way altegio-build altegio-installation-events`, then delete the three connections from the MCP settings; keep `altegio-pro` if you keep `altegio-data`, which uses it |

Removing the plugin removes its skills and its connections. A connection you added by hand stays until you remove it yourself.

## Common problems

| Problem | What to do |
|---|---|
| `claude plugin install ... --marketplace` is not recognized | Your Claude Code is older than 2.1.292. Update it, or use the two session commands from the Install section |
| The agent does not know the skill and the connections are missing | The plugin is disabled. Run `claude plugin enable altegio-ai-toolkit@altegio` and restart Claude Code |
| An update stopped halfway | Run the update command again |
| After the update to `altegio-ai-toolkit` 0.1.2 or to a data plugin 0.1.1, Claude Code asks to sign in again to the plugin's connections that need a sign-in | This happens once. The update added the header `X-Altegio-Plugin` to these connections, and Claude Code keeps a sign-in together with the settings of its connection. Sign in again as in the Sign in section. Codex keeps the sign-in |
| `npx skills` fails to start | It needs Node.js 22.20 or later |
| A server message asks for a token | Do not paste a token into the chat. Sign in in the browser with the step from the Sign in section |
| The agent does not list an app you created in Developer Hub | The server may not show that app yet. Open Developer Hub in Altegio to see it |
| In Claude Code a connection is listed under your own name, without `plugin:altegio-ai-toolkit:` | Compare its address in `claude mcp list`, run in the folder where you start Claude Code, with the plugin's addresses in [RELEASE.md](RELEASE.md). If the address is the same, it is a connection you added by hand, and Claude Code uses yours in place of the plugin's connection. Yours does the same work: when a sign-in is needed, sign in to the one in the list. To use the plugin's connection instead, remove yours with `claude mcp remove <name>` and restart Claude Code. If the address is different, it is another connection: leave it as it is and look at the state of the plugin's own connection in the same list |
| In VS Code, in a session started with `claude -p` or in an Agent SDK session, Developer Hub, business data or portal search is listed under a name that starts with `claude.ai`, and the plugin's connection is not used | A connector of your Claude account has taken the place of the plugin's connection, or it is another connection. See [A connector of your Claude account](#a-connector-of-your-claude-account) below |
| In Codex two connections to the same Altegio service are listed | Compare their addresses in `codex mcp list`. If the address is the same, you added one of them by hand under another name: keep the one from the plugin and remove the other with `codex mcp remove <name>`. If the address is different, it is another connection: leave it as it is |

### A connector of your Claude account

A connector is a connection you added to your Claude account at claude.ai. In Claude Code its name starts with `claude.ai`. When a connector has the same address as a connection of the plugin, Claude Code keeps one of the two:

- in an interactive terminal session, the plugin's connection;
- in VS Code, in a session started with `claude -p` and in an Agent SDK session, the connector.

To see which case you have, run `claude mcp list` in a terminal, in the same project folder and signed in to Claude Code with the same Claude account as the session you are checking. The list shows connectors only when Claude Code is signed in with a Claude account. The plugin's addresses are in [RELEASE.md](RELEASE.md).

- **The plugin's connection is in the list and the connector is not.** The connector has the plugin's address: the list leaves it out as a duplicate. In VS Code, `claude -p` and Agent SDK sessions Claude Code uses the connector. You sign in to a connector at <https://claude.ai/customize/connectors>, the first time and whenever you need to sign in again; the plugin's sign-in step does not apply to it. To use the plugin's connection in these sessions too, set `disableClaudeAiConnectors` to `true` in the Claude Code settings: this turns off every connector of your Claude account in Claude Code.
- **The connector is in the list.** Compare the address printed next to it with the plugin's addresses. If it is different, it is another connection: leave it as it is and look at the state of the plugin's own connection in the same list. If it is the same, the connector is what Claude Code uses for that service: sign in to it at <https://claude.ai/customize/connectors> when a sign-in is needed. The plugin's own connection is then missing from the list or shown there as turned off. To use it instead, turn it back on as the list says, or see the row above about a disabled plugin. In VS Code, `claude -p` and Agent SDK sessions the connector still comes first after that: there you also need `disableClaudeAiConnectors`, as the item above says, or an interactive terminal session.

## Where to report a problem

Open an issue in this repository: <https://github.com/altegio/agent-plugins/issues>. Do not include tokens, passwords or personal data.

## Privacy, terms and license

- Privacy policy: <https://alteg.io/en/info/privacy/>
- Terms: <https://alteg.io/en/info/terms/>
- License: [MIT](LICENSE)

Releases are listed in [CHANGELOG.md](CHANGELOG.md). What works in the current version, by agent, is in [RELEASE.md](RELEASE.md).
