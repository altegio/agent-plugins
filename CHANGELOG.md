# Changelog

Each plugin release has one line per change. Versions follow the form 1.2.3.

## altegio-data-readonly 0.2.3 and altegio-data 0.2.3 — 18 December 2026

- Questions about how many clients were lost, new or came back in a period now go to `altegio-report`: its description names them, and the description of `altegio-find-clients` sends them there. Before, with the report builder as the only data connection, the agent took `altegio-find-clients` for "how many clients did we lose", did not read the counting rules of the report builder and answered with numbers of return cohorts. On live data that answer was wrong in 6 runs of 6; with this change the number was right in 8 runs of 8.
- `altegio-find-clients` and `altegio-schedule` hand report numbers over to `altegio-report`: how many clients were new, came back or were lost in a period, the total scheduled hours of the team, and any number taken from the report builder.
- The "Lost clients" row of `references/constructor-crosswalk.md` gives the recipe first: `lost_clients_count` with a filter on `client_lost_at_local` for the period, and a query period that starts at the dataset's `period_from`. It tells the agent not to state the length of the lost-client threshold: it is the Location's own setting, and the report builder does not return it.
- The same file says to give no total of units across products for `product_quantity_sum` of `service_product_lines`: products are counted in different units, so the units are given by product or by unit.
- `altegio-report` asks for the line that starts with "This counts" to be written in the language of the person's question.

## altegio-ai-toolkit 0.1.4 — 18 December 2026

- `altegio-build/SKILL.md` went from 34,251 to 10,323 characters. It keeps what holds for the whole task: the rules, the answer to a secret sent in the chat, the start, the choice of the path, and the rules for calls to Altegio and for the program's settings. The steps of each path moved into files the agent reads when it gets there: `references/full-path.md`, `references/short-path.md` and `references/app.md`. Their wording is unchanged, apart from sentences that pointed to a section and now name its file. Claude Code keeps only about the first 20,000 characters of a skill after it summarises a long conversation, so about the last 40% of the old file, the run after "run" and the creation of the app among it, was lost in long sessions.
- Three instructions are new in `altegio-build/SKILL.md`. Two rules repeat what the steps already said. The agent itself runs a program or a test case that changes data in Altegio only in a Location the person called a test Location; a run that changes real data the person starts themselves. Nothing is created or changed in Developer Hub before the person says yes to what the agent showed them, and the person's "create the app" is not that yes: with the steps in a separate file and no such rule, Codex created the app before the yes in 3 runs of 12 of one eval case, with the rule in none of 15. The third instruction tells the agent to read the file of its path again after a long conversation was summarised.
- `altegio-build` asks one yes for a new app and its scopes. On way D the agent chooses the scopes from the scope catalog before it asks, shows them with the developer account, the title, the description and the capabilities, and asks "Shall I create this app with these scopes?" After the yes it creates the app and sets exactly that set. Before, it asked "Shall I create this app?" and, after creating it, "Set these scopes?" An app that already exists keeps its own question before its scopes are replaced, and the agent asks again when the answer of the scope tool shows what the person has not seen. The eval cases `build-create-app-waits-for-yes` and `build-create-app-no-version-argument` check the scopes in that message; the new case `build-create-app-yes-sets-scopes` starts from the yes.
- `altegio-installation-events/SKILL.md` went from 23,974 to 16,477 characters. The steps the agent reaches after the plan moved into files: `references/starter-project.md` (step 5), `references/other-project.md` (step 6) and `references/report.md` (the form of the report of step 8). Their wording is unchanged, apart from one sentence that pointed to a section and now names its file. The plan step tells the agent to read the file of the project's step before it writes the plan, because the plan names what that step will change: in a first layout without this sentence both agents planned the read of an installation's state with a Location token. When the portal cannot be read, the agent reads `references/other-project.md` before it answers a question about the receiver.
- `altegio-choose-way/SKILL.md` went from 29,702 to 12,855 characters. Step 5, which checks the actions and gives the six lines of the plan, moved to `references/plan.md`, and the section on an action that only an older version has moved to `references/older-version.md`. The agent reads the first before it checks the actions or writes a plan. Their wording is unchanged, apart from four sentences that pointed to a section and now name its file.
- Both skills tell the agent to read the file of its step again after a long conversation was summarised.
- The size check holds no skill as an exception any more: every `SKILL.md` of the catalog is within 20,000 characters.
- The eval case `build-first-message` and every `way-` case let their agent read files, which the skills now need.

## altegio-ai-toolkit 0.1.3 — 17 December 2026

- `altegio-choose-way` plans a personal API key when the program only reads data and reports, and a set time or the person starts it: it sends a report or a notice to the person or to a chat they name, their team's chat included, or saves a file they keep. A program that feeds a system the business works in, such as the CRM or a shared sheet, a program that changes data in Altegio with no person present, and a program that Altegio or another system has to reach are planned as an app of the person's own business: created in Developer Hub, installed in their own Location, not published in the Marketplace, with no installation events. A script its author starts themselves follows the same rule. Before, every program that ran by itself for one business got a personal API key.
- With this rule `altegio-choose-way/SKILL.md` grew from 27,888 to 29,702 characters; the size check holds it at the new number.

## altegio-data-readonly 0.2.2 and altegio-data 0.2.2 — 17 December 2026

- `references/constructor-crosswalk.md` of `altegio-report` adds the report-builder numbers that read right and count something else, found by comparing the report builder with a direct count on live data: membership usage is units written off, not uses; stock movements of sales hold memberships and gift cards; receipt movements are lines, not documents; the count of cash operations needs cancelled operations and transfers left out; lost clients follow another rule than Altegio Pro; an empty payment method mixes the Location's own methods with payments that have none.
- The same file now says that a top of services depends on the measure, that arrived appointments without a visit are walk-ins, that `memberships_and_gift_cards` by sale date, unless the Location of the sale is pinned, includes those sold in another Location of the chain, and that its sale price is after discounts, which balances by service land under an empty title, what group-event fill is counted over, and that account titles can hold personal data.

## altegio-data-readonly 0.2.1 and altegio-data 0.2.1 — 17 December 2026

- `references/counting-rules.md` and `references/constructor-crosswalk.md` of `altegio-report` start with a list of their contents, so an agent that reads only the top of a file sees what is in it.
- The repository check now guards skill sizes: a `SKILL.md` has at most 500 lines and 20,000 characters, its description at most 1,024 characters, another Markdown file of a skill that is longer than 100 lines has a contents list in its first 15 lines, and reference files sit directly in `references/`. Three skills of `altegio-ai-toolkit` that were already over 20,000 characters are held at their present size: they may shrink, not grow.

## altegio-data-readonly 0.2.0 and altegio-data 0.2.0 — 17 December 2026

- `altegio-report` takes each business number from the report the skill names for it, answers without asking what to count and adds one line, starting with "This counts", on what is in the number and what is not. Where the number differs from the Analytics screen, the answer says so. It asks first only when the choice changes the whole report, such as revenue earned against money received for a cash or tax report.
- For products and cancellations `altegio-report` leads on purpose with a number other than the one the Analytics screen shows. It gives cancelled appointments, which are deleted ones, and no-shows as two numbers, where the screen shows one; gives products without memberships and gift cards first, and the number of the screen after it; explains a till lower than revenue by appointments not paid in full and by payment dates, not by discounts; and says that the previous period of a report is the same number of days right before, not the previous calendar month.
- For several Locations `altegio-report` reads the report once for each, adds up only amounts in one currency and counts of appointments, visits and items sold, and gives client numbers, averages and percentages by Location.
- `altegio-report` has two reference files: `references/counting-rules.md` for questions outside the table of the skill, and `references/constructor-crosswalk.md` for an agent that also has the Altegio report builder, which the skill recognizes by its tools. The plugins do not add a connection to the report builder.

## altegio-ai-toolkit 0.1.2 — 16 December 2026

- The connections `altegio-integrations-hub` and `altegio-pro` send the header `X-Altegio-Plugin: altegio-ai-toolkit`, so that Altegio can tell a connection of the plugin from one added by hand. The header holds the name of the plugin and nothing else. The READMEs said that the plugin collects no usage statistics; they now say what the header is.
- After this update Claude Code asks to sign in to Developer Hub and business data once more, because it keeps a sign-in together with the settings of its connection. Codex keeps the sign-in.

## altegio-data-readonly 0.1.1 and altegio-data 0.1.1 — 16 December 2026

- Every connection of the two plugins sends the header `X-Altegio-Plugin` with the name of its plugin. After this update Claude Code asks for the sign-ins once more; Codex keeps them.

## altegio-ai-toolkit 0.1.1 — 16 December 2026

- `altegio-build` writes the offer to create the app in Developer Hub word for word in its closing message, also when the message sends the person to a file of the project for the other steps.
- `altegio-build` builds the address of every action that has its own server from that server, for example `/oauth/accessible-resources`, and not only the address of the token request.
- `altegio-choose-way` judges an action of an older version by what it does, not by its name: version 1.0.0 records the sale of a product with "Create an inventory operation". Before, a plan could say that no version has an action that an older version has under another name.
- `altegio-choose-way`: when the portal section about calling API v1 from an app cannot be read, the plan still takes a token of the app created in Developer Hub and no longer falls back to the credentials from the introduction of that version. When an action exists only in a version that takes no token of the app, the plan does not offer to build the other steps without it.
- `altegio-setup` reports a connector of the Claude account that stands in place of the plugin's connection and waits for sign-in as waiting for sign-in, and gives the connector's own sign-in place. Before, it wrote that it could not tell the state and could give the plugin's sign-in step, which does not apply there.

## altegio-ai-toolkit 0.1.0 — 16 December 2026

- First release: connections `altegio-docs`, `altegio-integrations-hub` and `altegio-pro`, and the skill `altegio-setup`.
- Add `altegio-choose-way`: asks up to five questions, chooses one of five ways to build on Altegio and shows a plan of six lines before any code, including where the program runs and why. Line 6 says that a server is usually rented for a monthly fee and that moving the program there is a separate step. Reads action statuses from the newest Business Management API description through `altegio-docs`; checks events in the same API description, not on pages of older APIs, and names missing actions without substitutes. Way C is Team member OAuth; way D links to the Marketplace overview.
- `altegio-choose-way` looks in the older versions of the Business Management API for an action the newest version marks `planned` or does not list. When an older version has it, the plan builds that step there with a token of the app created in Developer Hub, which it reads from the portal page about legacy API versions, and says that the step moves to the newest version later. A person who already has an app of the previous kind can use the credentials of that app. When no version has the action, the plan gives the portal page about legacy API versions and offers no substitute.
- Add `altegio-build`: takes an agreed six-line plan to code and checks, with a short path or a full path. See the [build cycle](guides/build-cycle.md).
- Add `altegio-installation-events`: takes an installation event handler request through a four-line plan to code and checks, with separate local and real results.
- `altegio-build` and `altegio-installation-events` take the address of the token request from the token action's own server, so a program they write does not ask for a token under `/api/v3`.
- A program written by `altegio-build` sends a `User-Agent` header with its own name, and reports the HTTP status with the `code` and `title` of the answer when a call to Altegio fails. Without the header a script on the standard library of Python got `403` before its request reached the API.
- `altegio-setup` and the READMEs no longer say that a person chooses Locations and permissions at sign-in. The business data connection gets the rights of the Altegio account that signed in, in every Location that account can open; the person allows all of it or declines.
- `altegio-installation-events` knows an app with a setup page: its installation stays pending until the business finishes setup and the app activates it, so the plan, the report and the real check name this fourth step. A call about the installation itself takes the application token, never a Location token.
- `altegio-build` creates and loads the file `.env` on the full path as it does on the short path and never opens one that is already there; takes the address of the sign-in page from the discovery document, because that page is not an API action; writes an approved change of a plan line into the saved copies of the plan; and starts the message after a short-path build on way C, D or E with the two sentences about the skipped steps.
- The skills use the Developer Hub tools for new apps when the connection has them: `altegio-setup` lists new apps next to apps of the previous kind, `altegio-installation-events` reads the app, gives its install link and its Developer Hub page and saves the receiver address after a plan and the person's yes, and `altegio-build` creates the app on ways C and D after the person chooses its kind. Without those tools the skills work as before.
- `altegio-choose-way` puts the explanation of installation events into line 2 of the plan, right after the term.
- Stopgap: until the API description drops the two availability actions, `altegio-choose-way` treats an action whose permission is granted to nobody as missing and does not send the person for that permission.

## altegio-data-readonly 0.1.0 — 16 December 2026

- First release: connections `altegio-pro-readonly` and `altegio-knowledge`, and the skills `altegio-report`, `altegio-find-clients`, `altegio-schedule` and `altegio-export`.
- The skills never read the only open Location in place of a Location the person named: they say which Locations the connection can use. `altegio-export` puts no rows into the chat when it cannot save a file, unless the person says yes, and says that a file is on the person's machine only after it wrote one.

## altegio-data 0.1.0 — 16 December 2026

- First release: connections `altegio-pro` and `altegio-knowledge`, and the same four skills.
- The skills never read the only open Location in place of a Location the person named: they say which Locations the connection can use. `altegio-export` puts no rows into the chat when it cannot save a file, unless the person says yes, and says that a file is on the person's machine only after it wrote one.
