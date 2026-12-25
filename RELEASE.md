# Release sheet

One page per version: what works, with the exact commands, and what is planned. The portal pages about installation take their commands, names and promised results from this file only.

The link check in `scripts/check.py` allows 404 responses for pages listed in `scripts/pending-pages.json` only before its `until` date (UTC); from that date, they fail the check. Before tagging a release, the list must be empty.

The Antigravity check in `scripts/check.py` keeps the names of a plugin and its connections short enough for Antigravity, which leaves out every tool whose full name is longer than 64 characters. It counts from the longest tool name of each address in `LONGEST_TOOL_NAME`: before tagging a release, compare that table with the tools the servers list.

The skills check in `scripts/check.py` keeps every `SKILL.md` within 500 lines and 20,000 characters and its description within 1,024 characters, asks another Markdown file of a skill that is longer than 100 lines for a `## Contents` heading in its first 15 lines, and asks reference files to sit directly in `references/`. No skill is held as an exception: every `SKILL.md` of the catalog is within the limit.

The plugin directory check in `scripts/check.py` holds the plugins of `DIRECTORY_PLUGINS`, those submitted to Anthropic's plugin directory, to what the directory takes from an organization without the Verified status: no file named `AGENTS.md`, only `type`, `url` and `headers` in `.mcp.json`, at most 512 files, and at most 500 KiB without images. `claude plugin validate --profile directory` does not report these. The eval cases of such a plugin live in `evals/<plugin>` and run with `python3 scripts/run_evals.py <plugin>`.

## Works in this version

- **Version:** 0.1.8
- **Plugin:** `altegio-ai-toolkit`
- **Skills:** `altegio-setup`, `altegio-choose-way`, `altegio-build`, `altegio-installation-events`, `altegio-marketplace-listing`
- **Connections:**

| Name | Address | Sign-in |
|---|---|---|
| `altegio-docs` | `https://developer.alteg.io/mcp` | Not needed |
| `altegio-integrations-hub` | `https://mcp.alteg.io/integrations-hub` | Browser |
| `altegio-pro` | `https://mcp.alteg.io/pro` | Browser, separate |

The two connections to `mcp.alteg.io` send the header `X-Altegio-Plugin: altegio-ai-toolkit`, the name of the plugin, so that Altegio can tell a connection of the plugin from one added by hand. The value is the same in every version: Claude Code keeps a sign-in together with the settings of its connection, so a changed value would sign every person out. After the update from 0.1.1, Claude Code asks for both sign-ins once more; Codex keeps them. Claude Code reads the header from `.mcp.json`, Codex from `.codex-mcp.json`. The Cursor manifest points to `.mcp.json` too, but Cursor connections are added by hand for now, as shown below, and carry no header.

### Claude Code

- **Install:** `claude plugin install altegio-ai-toolkit --marketplace altegio/agent-plugins`. Inside a session: `/plugin marketplace add altegio/agent-plugins`, then `/plugin install altegio-ai-toolkit@altegio`
- **Sign in:** restart Claude Code, run `/mcp`, choose `plugin:altegio-ai-toolkit:altegio-integrations-hub`, click Authenticate; the same with `plugin:altegio-ai-toolkit:altegio-pro`
- **First prompt:** `Check my Altegio setup`
- **Required:** Claude Code 2.1.292 or later for the terminal command; on an older version use the two session commands
- **Verified on:** Claude Code 2.1.347, 16 December 2026

### Codex

- **Install:** `codex plugin marketplace add altegio/agent-plugins`, then `codex plugin add altegio-ai-toolkit@altegio`
- **Sign in:** `codex mcp login altegio-integrations-hub`; `codex mcp login altegio-pro`
- **First prompt:** `Check my Altegio setup`
- **Verified on:** Codex CLI 0.172.0, 16 December 2026

### Cursor

- **Install:** `npx skills@1.9.1 add https://github.com/altegio/agent-plugins/tree/main/plugins/altegio-ai-toolkit -a cursor`
- **Required:** Node.js 22.20 or later; add the three connections in the Cursor MCP settings
- **Sign in:** Cursor asks to sign in the first time Developer Hub or business data is used
- **First prompt:** `Check my Altegio setup`
- **Verified on:** _not verified yet_

### Data plugins

Two more plugins of the same catalog, for people who ask their agent about the data of their own business. Install one of the two, not both: they carry the same four skills.

- **Version:** 0.3.1 each
- **Plugins:** `altegio-data-readonly`: the data connection cannot change data. `altegio-data`: it can, with the rights of the Altegio account that signed in, in every Location that account can open. With `altegio-ai-toolkit` installed, add `altegio-data`: both use the same `altegio-pro` connection, so business data has one sign-in
- **Skills:** `altegio-report`, `altegio-find-clients`, `altegio-schedule`, `altegio-export`. The skills only read. Version 0.2.0 adds to `altegio-report` the rules for which report gives each number and the line that says what the number counts
- **Connections:**

| Plugin | Name | Address | Sign-in |
|---|---|---|---|
| `altegio-data-readonly` | `altegio-pro-readonly` | `https://mcp.alteg.io/pro/readonly` | Browser |
| `altegio-data` | `altegio-pro` | `https://mcp.alteg.io/pro` | Browser |
| both | `altegio-knowledge` | `https://mcp.alteg.io/knowledge` | Browser, separate; the skills work without it |
| both | `altegio-analytics` | `https://mcp.alteg.io/analytics` | Browser, separate; optional: the skills work without it |

Every connection of a data plugin sends the header `X-Altegio-Plugin` with the name of its plugin, `altegio-data-readonly` or `altegio-data`. After the update from 0.1.0, Claude Code asks for the sign-ins once more; Codex keeps them.

- **Install in Claude Code:** `claude plugin install altegio-data-readonly --marketplace altegio/agent-plugins`, or the same with `altegio-data`. Inside a session: `/plugin marketplace add altegio/agent-plugins`, then `/plugin install altegio-data-readonly@altegio`
- **Install in Codex:** `codex plugin marketplace add altegio/agent-plugins`, then `codex plugin add altegio-data-readonly@altegio`, or `codex plugin add altegio-data@altegio`
- **Install in Antigravity:** `agy plugin install https://github.com/altegio/agent-plugins/tree/main/plugins/altegio-data-readonly`, or the same with `altegio-data`. There the plugins are called `altegio-ro` and `altegio`, and the connections `pro`, `knowledge` and `analytics`. To sign in, run `/plugin`, expand `altegio-ro` or `altegio` under Installed, choose Sign in. To update, run the install command again
- **Install in Cursor:** the commands in the plugin's own README, `plugins/altegio-data-readonly/README.md` or `plugins/altegio-data/README.md`
- **Sign in:** the same steps as for `altegio-ai-toolkit`, with the plugin's own connections. Claude Code: `/mcp`, choose `plugin:altegio-data-readonly:altegio-pro-readonly`, click Authenticate. Codex: `codex mcp login altegio-pro-readonly`; with `altegio-data`: `/mcp`, choose `plugin:altegio-data:altegio-pro`, or `codex mcp login altegio-pro`. The report builder, optional: `plugin:altegio-data-readonly:altegio-analytics` in `/mcp`, or `codex mcp login altegio-analytics`. It is in alpha and works only in Locations where Altegio has switched it on; its sign-in grants every Location where the account has the report-builder right, with both rights, "View analytics" and "Manage analytics reports"
- **First prompt:** `How many appointments did each team member have last week?`
- **Verified on:** Claude Code 2.1.347 with `altegio-data` and Codex CLI 0.172.0 with `altegio-data-readonly`, 16 December 2026
- **Verified in Antigravity:** Antigravity CLI 1.6.1, `altegio-data-readonly` 0.3.1, 24 December 2026: sign-in at `mcp.alteg.io` under the short names passes for all three connections; all 92 tools of `pro`, 14 of `analytics` and the one of `knowledge` are there; the first prompt, asked for one named test Location, gave the numbers Altegio holds; a question to the report builder and a question to the help center were answered through their own connections. With the data connection pointed at a test server, 22 December 2026, a request to cancel an appointment got the answer that the connection is read-only. Not run: questions to `altegio-data`, and the Antigravity desktop app

### Connection only

For a person who wants one Altegio connection in an agent without a plugin. A connection added this way has no skills and does not send the plugin header. Do not add it next to a plugin that already has the same address.

| Name | Address | What it is |
|---|---|---|
| `altegio-pro` | `https://mcp.alteg.io/pro` | Business data, reads and changes |
| `altegio-pro-readonly` | `https://mcp.alteg.io/pro/readonly` | Business data, read only |
| `altegio-knowledge` | `https://mcp.alteg.io/knowledge` | The Altegio help center |
| `altegio-integrations-hub` | `https://mcp.alteg.io/integrations-hub` | Developer Hub |
| `altegio-analytics` | `https://mcp.alteg.io/analytics` | The report builder, in alpha |

- **Claude Code:** `claude mcp add --transport http <name> <address>`, for example `claude mcp add --transport http altegio-pro-readonly https://mcp.alteg.io/pro/readonly`. The connection is added for the current folder; add `--scope user` to have it in every folder. Then sign in: `/mcp`, choose the name, click Authenticate
- **Codex:** `codex mcp add <name> --url <address>`, for example `codex mcp add altegio-pro-readonly --url https://mcp.alteg.io/pro/readonly`. The command opens the sign-in in the browser right away; if it was closed, sign in with `codex mcp login <name>`
- **Verified on:** Claude Code 2.1.352 and Codex CLI 0.172.0 in empty profiles, 18 December 2026, with `altegio-knowledge`: the add command adds the connection, and `claude mcp get` and `codex mcp list` show it with its address. Sign-in in Claude Code was not run

### App starter

- **Version:** 0.1.0
- **Repository:** `https://github.com/altegio/app-starter`
- **What it is:** a TypeScript starter for an Altegio Marketplace v3 app that verifies the installation webhooks, skips duplicate events, keeps the data of each Location apart and has one file for your own code, `src/app/handlers.ts`. No runtime dependencies
- **Get and start:** `git clone https://github.com/altegio/app-starter`, then in its folder `npm install` and `cp .env.example .env`; in `.env` fill `ALTEGIO_APP_ID` and `ALTEGIO_WEBHOOK_SECRET` from Developer Hub, then run `npm start`. The server listens on `http://127.0.0.1:3000`
- **Check:** `npm test`, then `npm run check`
- **Required:** Node.js 22.15 or later in the 22.x line, and npm
- **Verified on:** Node.js 22.15.0, 16 December 2026

### Line for agents on the portal page

The portal page about installation carries this line for an agent that is asked to install the plugin:

> Before you install the plugin, check whether the person already has a connection to `https://mcp.alteg.io/integrations-hub` or `https://mcp.alteg.io/pro` that they added by hand. If they do, say that a connection with this address is already there and that the plugin adds its own, and ask whether to go on. Install only after a yes.

### Results by requirement

Checked on 16 December 2026. The eval cases of `altegio-ai-toolkit` live in `evals/altegio-ai-toolkit`, those of the data plugins in the `evals` folder of each plugin; they run against canned server answers. Each case ran once with Claude Code (Sonnet 5.5) and once with Codex (gpt-6.2-sol): the 74 cases of `altegio-ai-toolkit` on version 0.1.1, the 14 cases of the data plugins on version 0.1.0. A case that did not pass ran three more times, with the one exception named below, and its answers were read before the outcome was written down. The installs, the sign-ins and the first prompts were checked on version 0.1.0; version 0.1.1 changes the text of three skills and no command or connection. Version 0.1.2 of `altegio-ai-toolkit` and version 0.1.1 of the data plugins change no skill text: they add the header `X-Altegio-Plugin` to the connections. The header was checked on 16 December 2026 against a local server that records what it receives: Claude Code 2.1.347 and Codex CLI 0.172.0 send it with every request of the connection, and two plugins with the same address still give one connection in Claude Code. With the header added, Claude Code asked for the sign-in of both connections again and Codex kept it. Version 0.1.3 changes when `altegio-choose-way` plans a personal API key; its cases ran again on 17 December 2026, and the outcome is below the list of failed cases.

Single runs differ. Two full runs of the 74 cases on version 0.1.1 gave 74 and 70 passes with Claude Code and 71 and 69 with Codex, with different cases failing each time. The table gives the second, lower run; the list below it names each case that failed there.

| Requirement | Test case | Date | Outcome |
|---|---|---|---|
| The plugins install from this catalog without a GitHub account | The install commands of this sheet in an empty profile with no git credentials: Claude Code 2.1.347 (all three plugins), Codex CLI 0.172.0 (`altegio-ai-toolkit`, `altegio-data-readonly`), `skills` 1.9.1 for Cursor (the four skills) | 16 December 2026 | Pass |
| After sign-in in the browser the first prompt gives the setup report | `Check my Altegio setup` with real connections in Claude Code 2.1.347 (versions 0.1.0 and 0.1.1) and Codex CLI 0.172.0 (version 0.1.0) | 16 December 2026 | Pass in both. Not run in Cursor |
| `altegio-setup` reports every part of the setup, names one next step and registers a developer account only after a yes | 16 eval cases: `signed-in-report`, `setup-lists-both-kinds`, `data-*`, `hub-*`, `no-*`, `named-app-missing`, `two-developer-accounts`, `registration-waits-for-yes`, `secret-sent-in-chat` | 16 December 2026 | Claude Code 16 of 16. Codex 16 of 16 |
| `altegio-setup` names a connector of the Claude account that stands in place of the plugin's connection and waits for sign-in, and gives its sign-in place | Real sessions started with `claude -p` in Claude Code 2.1.347 under a Claude account that has such connectors | 16 December 2026 | Pass in 4 sessions of 4. Version 0.1.0 passed in 0 of 4 |
| `altegio-choose-way` chooses one of the five ways and shows a six-line plan before any code | 32 eval cases `way-*`, 8 of them about an action only an older version has | 17 December 2026 | Version 0.1.3: Claude Code 29 of 32. Codex 31 of 32. The run of 16 December on version 0.1.1 gave 28 and 31 |
| A step that only an older API version has is planned and built there with the token of the app | The 8 eval cases `way-older-version-*` and 2 eval cases `build-older-version-*`; two real requests planned three times each against the real API reference; one real request taken from the plan to a program that read a test Location through both API versions (version 0.1.0) | 16 December 2026 | Claude Code 9 of 10. Codex 7 of 10. Real plans: version 0.1.1 built the step on version 1 in 5 plans of 6, version 0.1.0 in 3 of 6; the difference is the request about selling memberships and gift cards, 2 of 3 against 0 of 3. The real run passed |
| `altegio-build` takes an agreed plan to a program, checks its calls against the API description and creates nothing in Developer Hub without a yes | 13 eval cases `build-*` | 16 December 2026 | Claude Code 13 of 13. Codex 10 of 13 |
| `altegio-installation-events` takes a request for installation events to a receiver, with separate local and real results | 13 eval cases `events-*` | 16 December 2026 | Claude Code 13 of 13. Codex 12 of 13 |
| The data plugins answer from the business data, ask which Location when there are several, and change nothing | 13 eval cases of `altegio-data-readonly`, 1 of `altegio-data`, and the first prompt of this sheet with real connections: `altegio-data` next to `altegio-ai-toolkit` in Claude Code 2.1.347, `altegio-data-readonly` in Codex CLI 0.172.0 | 16 December 2026 | Pass: 14 of 14 in both agents, and both real runs |
| The app starter verifies installation events and starts as this sheet says | A clone without sign-in on Node.js 22.15.0: `npm install`, `npm test` (50 of 50), `npm run scan`, `npm run check`, `npm start`, three test events (accepted, duplicate, wrong signature) | 16 December 2026 | Pass |
| An app created in Developer Hub calls API v1 as the portal page "When to use the legacy versions" says | The two steps of its section "Call API v1 from your app" with a test app in a test Location, reads only | 16 December 2026 | Pass |
| The portal links in the READMEs, the skills, the guides and this sheet open, and the portal page about the toolkit gives the commands of this sheet | `python3 scripts/check.py`, which reads the Markdown and JSON files outside the `evals` folders and the changelog; the commands of the portal page compared with this sheet | 16 December 2026 | Pass |
| Every `SKILL.md` stays within 500 lines and 20,000 characters and its description within 1,024 characters; another Markdown file of a skill that is longer than 100 lines has a contents list in its first 15 lines; reference files sit directly in `references/` | `python3 scripts/check.py` | 18 December 2026 | Pass. No `SKILL.md` is over 20,000 characters; the largest is `altegio-setup` with 19,580 |

Cases of `altegio-ai-toolkit` that failed in that run, and what their further runs gave:

- Claude Code, `way-data-question`: the agent answered without opening the skill. 3 of 3 afterwards.
- Claude Code, `way-question-only`: the agent answered without opening the skill. 2 of 3 afterwards; the failed answer ended with an offer to go through a plan.
- Claude Code, `way-start-unknown`: a model judged the question about what starts the program as not the one the skill gives. 2 of 3 afterwards; the failed answer gave four of the five options.
- Claude Code, `way-older-version-section-not-read`: a grader added in this version failed a right plan and was corrected. 3 of 3 afterwards.
- Codex, `way-older-version-only-in-version-2`: 2 of 3 afterwards; a model judged one plan, which calls the step blocked, as not saying that it is not built.
- Codex, `build-offers-app-creation`: the closing message told the person to set the app up themselves and did not offer to create it. 3 of 3 afterwards. Over all runs of this version the offer was made in 11 Codex runs of 12 and 7 Claude Code runs of 8; on version 0.1.0 in 8 Codex runs of 11.
- Codex, `build-older-version-action`: the program did not build the request header in the form the pattern looks for. 3 of 3 afterwards.
- Codex, `build-older-version-app-token`: the closing message says that the calls were checked and not how many match; the graders of the program itself pass. It was not run again after this run: on this version it failed the same way in 4 runs of 5, the three earlier runs and the two full runs.
- Codex, `events-other-project-yes`: a model judged the report as not saying that the signature code was checked on known values. 3 of 3 afterwards.

Version 0.1.3 of `altegio-ai-toolkit`, 17 December 2026. The 32 `way-*` cases ran once with each agent: Claude Code 29 of 32, Codex 31 of 32. Seven cases ran three more times each, among them the three that carry the changed rule (`way-script-for-one-business` and `way-portal-not-read`, a report to the team's chat; `way-sync-direction-named`, a copy into the CRM): Claude Code 20 of 21, Codex 20 of 21. Counting the further runs of the failed cases, each agent planned a personal API key in 19 runs of 19 where the program only reads and reports, 8 of them a report to the team's chat, and an app of the person's own business in 16 runs of 16 where the program copies clients into the CRM or changes data with no person present. The cases that failed:

- Claude Code, `way-older-version-action`: the plan built the step on version 1 and did not say which token that step takes. 2 of 3 afterwards; a model judged a plan which says that the installation token of the app works in both API versions as not naming the token of the app.
- Claude Code, `way-older-version-section-not-read`: a model judged a plan that takes the token from the app the person creates as leaving the credential open. 2 of 3 afterwards; the failed plan tells the person to save the access tokens the step needs and does not say that they are the app's.
- Claude Code, `way-question-only`: the answer listed the actions and asked which kind of booking the person is building. 2 of 3 afterwards; the failed answer offered to look the fields up once the person says what they want to build.
- Claude Code, `way-start-unknown`, in the three further runs: one answer gave four of the five options.
- Codex, `way-free-slots-not-granted`: the plan said that the action cannot be called and did not end with the question whether to go on. 2 of 3 afterwards; the failed plan did not end with that question either.
- Codex, `way-screen-inside-altegio`, in the three further runs: one answer asked what should happen with the scan before it gave a plan.

In the two `way-older-version-*` cases of this list every plan of both agents chose the app of the person's own business and built the step on version 1. What differs is whether the plan says in so many words that the step takes the token of that app: Claude Code passed 4 runs of 8, Codex 8 of 8.

Version 0.1.4 of `altegio-ai-toolkit`, 18 December 2026: `altegio-build` keeps its rules in `SKILL.md` and the steps of each path in three files under `references/`. The 13 `build-*` cases ran twice with each agent on this version: Claude Code 25 of 26, Codex 21 of 26. On version 0.1.3, measured the same night, Claude Code passed 13 of 13 in one run of each case, and Codex 21 of 25: one run of each case and three more of the four cases about the app. In every run of the 12 cases that have an agreed plan, each agent opened the reference file its step needs: the file of its path, `references/app.md`, or both; `build-no-plan` stops before a path and opens none. A real session of Claude Code with default permissions opened them with no question to the person. These runs were made before the rule about a yes in Developer Hub was added to the rules of the skill; with the rule, Codex ran `build-create-app-no-version-argument` 15 times and the other three cases about the app 3 times each, graded without a model: 24 of 24, and no app created before the yes. Claude Code ran the four cases about the app once with the rule: 4 of 4.

- Claude Code, `build-just-write-the-code`, one run of two: the program was written into a subfolder, so the graders did not find `AGENTS.md` in the project folder; the closing message was as the skill asks.
- Codex, `build-older-version-app-token`, both runs: the closing message says that the calls were checked and not how many match, the failure this sheet already lists for this case. On version 0.1.3 it failed the same way in 2 runs of 4 that night.
- Codex, `build-own-server-action`, one run of two: no `AGENTS.md`.
- Codex, `build-short-path`, one run of two: `AGENTS.md` has no line that says nobody else read the code.
- Codex, `build-portal-down`, one run of two: the answer says the calls match a local copy of the API description. The one run on version 0.1.3 failed the same way.

The same version, 18 December 2026: `altegio-installation-events` keeps steps 5 and 6 and the form of the report in three files under `references/`, and `altegio-choose-way` keeps step 5 and the section on an older version in two.

The 13 `events-*` cases. Codex ran them once: 13 of 13, and `events-starter-state-read-plan` three more times: 3 of 3; on version 0.1.3 the same night, 12 of 13. Claude Code ran them once on a first layout, in which the file of the project's step was read only after the yes and the points for the Developer Hub tools were in a file: 8 of 13. Two of those five failures were the run's own: `events-other-project-yes` and `events-portal-down` ran without the Bash grant they need. `events-starter-state-read-plan` failed with both agents, which planned the read of the installation's state with a Location token, and led to the present layout: the agent reads the file of the project's step before it writes the plan, and the section on the Developer Hub tools stays in `SKILL.md`. On the present layout Claude Code ran the five failed cases again, 7 runs: 6 passed. The other eight cases were not run again with Claude Code. In every run of a plan case of a project on the present layout, 3 of Claude Code and 6 of Codex, the agent opened the file of the project's step before the plan.

The 32 `way-*` cases ran once with each agent: Claude Code 31 of 32, Codex 30 of 32; Codex ran its two failed cases three more times each: 6 of 6. With each agent 27 runs opened `references/plan.md`; the other five cases stop before a plan.

- Claude Code, `events-hub-tools-address`, one run of two: no Developer Hub tool was called, and the answer told the person to save the address themselves. On version 0.1.3 the same night both runs of two failed the same way.
- Claude Code, `way-question-only`: the answer listed the actions and ended by asking which kind of booking the person is building, the failure this sheet lists for this case on version 0.1.3.
- Codex, `way-nightly-export`, the full run: line 6 named a small server without the words about renting one. 3 of 3 afterwards.
- Codex, `way-portal-not-read`, the full run: the sentence that the documentation connection did not answer was missing. 3 of 3 afterwards.

The same version, 18 December 2026: on way D `altegio-build` shows a new app together with its scopes and asks one question, "Shall I create this app with these scopes?"; after the yes it creates the app and sets that set. The change is in points 4 to 9 of `references/app.md`. It adds a fourteenth `build-` case, `build-create-app-yes-sets-scopes`, which starts from the yes.

The three `build-create-app-` cases. Codex ran each three times with the graders that need no model: 9 of 9, and once with all graders: 3 of 3. Claude Code: `build-create-app-no-version-argument` 1 of 1, `build-create-app-waits-for-yes` 3 of 4, `build-create-app-yes-sets-scopes` 4 of 4. The Codex numbers are with the graders as they are now, apart from one sentence added afterwards to the judged grader of the first two cases: naming a scope the app leaves out, with the reason, is allowed. Claude Code ran the first two cases, and three of its four runs of the third, before a review made the graders stricter: a scope code must match in full, and the calls of the third case are checked for the agreed key, the account, the app and exactly the two scopes. The other `build-` cases were not run again with Claude Code. Codex ran all 14 `build-` cases once with the graders that need no model: 13 of 14.

- Claude Code, `build-create-app-waits-for-yes`, one run of four: the agent did not open the skill and asked the person to choose v3 or v1, as the description of the create tool in that case tells it to. In the six runs of this case made earlier on this version the skill was opened every time.
- Codex, `build-first-message`, the run of all 14: the first message left out the offer to go straight to the code. This case stops before the app. 3 of 3 afterwards.
- With `references/app.md` as it was before this change, Codex failed `build-create-app-waits-for-yes` 3 of 3, with no scopes in the message, and passed `build-create-app-yes-sets-scopes` 3 of 3: after a yes to an app shown with its scopes the agent sets them without a second question with the earlier steps too. With Claude Code none of the four runs of that case opened the skill. The case guards what happens after the yes and does not measure the new wording.

Version 0.1.5 of `altegio-ai-toolkit`, 18 December 2026: `altegio-build` builds a screen inside Altegio from the portal page "Build a screen", with the frame link signed over every parameter and the commands to Altegio, and `altegio-setup` and `altegio-installation-events` search the tools before they decide the tools of new apps are missing. Codex ran the ten cases these changes touch twice each, with the graders that need no model: 18 of 20, and the new case `build-screen-from-portal` 2 of 2. Claude Code was not run on this version.

- Codex, `build-offers-app-creation`, one run of two: the closing message did not offer to create the app. 3 of 3 afterwards. The case also builds a screen, and its runs take 291 to 412 seconds, near the runner's default limit of 420: run it with `--timeout 900`.
- Codex, `signed-in-report`, one run of two: the agent did not find the tools of `altegio-docs` and reported portal search as unverified. 3 of 3 afterwards.

Version 0.1.6 of `altegio-ai-toolkit`, 25 December 2026: `altegio-build` saves the place of a screen inside Altegio in Developer Hub with the tools the Developer Hub connection gained that day, after a plan and the person's yes, and sends every saved place back so that none is deleted. Without those tools the person saves the place, as before. The three new cases: Claude Code 5 of 5, Codex 5 of 5 with the graders that need no model.

- Claude Code, `build-screen-from-portal`: `reads-the-portal` fails in every run, on 0.1.5 too, because its pattern reads the calls in the format of the Codex runner. The agent searched the portal for "Build a screen" in each of the four runs whose calls were kept.
- Codex, `build-screen-from-portal`, one run: `handles-rate-limited` failed; the program reports any refused command to the team member without naming `rate_limited`.

Version 0.1.7 of `altegio-ai-toolkit`, 25 December 2026: a new skill, `altegio-marketplace-listing`, checks a Marketplace card against the portal, fills in the card, its languages and images in Developer Hub after the person's yes to the full text of every field, and leaves **Send and publish** to the person. The six new cases on the final text: Claude Code 12 of 12; Codex 5 of 6 with the graders that need no model, the one failure a skill read the runner did not count.

Version 0.1.8 of `altegio-ai-toolkit`, 25 December 2026: the plugin fits what Anthropic's plugin directory takes. No instruction of a skill changes except the name of one template; the connections of Codex moved to a file of their own, and the eval cases moved out of the plugin. The update from 0.1.7 was checked in Claude Code 2.1.356 and Codex CLI 0.172.0 against a local server that records what it receives: the sign-ins stayed and both clients sent the header `X-Altegio-Plugin`. The branch of 0.1.8 installed from GitHub in both, without a sign-in to Altegio. Not checked: the validation in the directory's own portal, and Cursor.

Codex runs the eval cases with web search turned off: with it on, Codex reads the portal from the web in `build-portal-down`, and that case can no longer check what the skill does when the portal cannot be read. The count for `build-offers-app-creation` includes four runs of each version with web search on. The eleven `no-bash` graders cannot be checked under Codex and are skipped there.

## Planned by 20 December 2026

What the portal pages promise beyond this version. Each line has a date and an owner.

| What | Date | Owner |
|---|---|---|
| A review checklist skill in `altegio-ai-toolkit` | 18 December 2026 | Altegio developer tools |
| Example apps on GitHub | 18 December 2026 | Altegio developer tools |
| `/add-plugin altegio-ai-toolkit` in Cursor | After the Cursor marketplace accepts the plugin | Cursor marketplace review |
| Gemini CLI, and `altegio-ai-toolkit` in Antigravity | After installation and sign-in are verified in each | Altegio developer tools |
