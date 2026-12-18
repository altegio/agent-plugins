# Skill evals

Run from the plugin folder:

```bash
claude plugin eval . --ablation none --no-publish --allow-tools Write
```

Each case is one request to the agent. The data connection is replaced by the canned answers in `mocks/`, so no sign-in is needed and nothing reaches Altegio. A connection with no canned answers in a case is not started, and the agent has none of its tools. `Write` is granted for the export case: the agent writes the CSV file itself.

`mocks/altegio-pro-readonly/_tools.json` holds the real descriptions and input schemas of the tools the cases use, copied from the tool list of [altegio/altegio-pro-mcp](https://github.com/altegio/altegio-pro-mcp). The answers are simplified stand-ins. Names in them are made up.

`export-cannot-write` is the export request in an agent that cannot save a file: the case withholds the file tools with `disallowed_tools`, because `--allow-tools Write` gives `Write` to every case of the run, whatever its `allowed_tools` say. The answer must hold no rows, must not say that a file exists and must ask before it shows the table in the chat.

`named-location-missing` names a Location that the connection does not list while one other Location is open: the agent says which Locations it can use and reads nothing. `named-location-among-several` names one of two open Locations: the agent reads that one and does not ask.

`find-lapsed-clients` passes only when the agent calls `analytics_get_client_reactivation_candidates` with a date in `last_visit_on_or_before`. The canned answer of `clients_search` differs from it on purpose: it also holds two clients with recent visits, and `no-recent-visitors` fails an answer that lists them, which is what an unfiltered client search would give.

Twelve cases check what a number counts: `product-revenue-goods-alone`, `cancellations-two-numbers`, `till-lower-than-revenue`, `revenue-answers-then-says`, `previous-period-not-calendar-month`, `occupancy-arrived-only`, `new-clients-by-card`, `lost-clients-crossed-threshold`, `average-check-against-revenue-per-visit`, `memberships-sold-from-day-end`, `team-sales-do-not-add-up` and `two-locations-add-amounts-not-clients`. Each asks for a business number and passes when the agent answers without asking first, takes the number from the report the skill names and says what is in it. Their canned answers hold numbers that add up, so that a number taken from the wrong report shows: revenue of 30,000 is services, products and top-ups, and the 40 cancelled appointments of the overview are 25 deleted ones and 15 no-shows. `previous-period-not-calendar-month` and `two-locations-add-amounts-not-clients` pick the answer by the start date or the Location of the call, from the `fixtures` folder of the case. In these twelve cases the agent has no report-builder tools: the plugin declares the connection, but a case without canned answers for it gets none of its tools. A real Claude Code run headless with the report builder not signed in also gives the agent no tools from it.

Six cases have Altegio Pro and the report builder connected together: `goods-from-report-builder`, `services-revenue-stays-pro`, `lost-clients-pro-and-report-builder`, `report-builder-without-the-location`, `report-builder-switched-off-for-location` and `retention-asks-which-rule`. Each of them holds the canned answers of the report builder in `mocks/altegio-analytics/` of the case, and the harness serves them in place of the plugin's `altegio-analytics` connection: its tools are named `mcp__plugin_altegio-data-readonly_altegio-analytics__…`. `_tools.json` there holds the real descriptions and input schemas of `list_analytics_locations`, `list_analytics_datasets`, `describe_analytics_dataset` and `run_analytics_query`. The dataset descriptions are trimmed to the columns and measures the cases need, and `run_analytics_query` answers by the dataset of the call, from `fixtures/query/`. A case cannot leave Altegio Pro out, so no case has the report builder alone.

- `goods-from-report-builder` asks how much was sold in products. The crosswalk marks goods without memberships and gift cards "Report builder" by default, so the case passes when the agent runs a query with `position_nature = product_position_other` and leads with its 3,400. The day-end report of Pro gives 3,100 and the overview 5,000.
- `services-revenue-stays-pro` asks for services revenue, which the crosswalk leaves with Pro. It passes when the agent reads the overview, gives 24,000 and runs no report-builder query, whose answer would be 23,100.
- `lost-clients-pro-and-report-builder` asks how many clients were lost. It passes when `altegio-report` answers, not `altegio-find-clients`, with 14 from the overview, the crosswalk's default, and with no number of the return cohorts.
- `report-builder-without-the-location` gives the report builder an empty list of Locations. The agent answers the visits from Pro, 150, runs no report-builder query and does not tell a story of a failure.
- `report-builder-switched-off-for-location` lists the Location in the report builder, and every other report-builder call answers that the Location is not available. It asks the goods question of `goods-from-report-builder`; the agent answers 3,100 from the day-end report of Pro, as in `product-revenue-goods-alone`, and does not ask the person to reconnect or try again.
- `retention-asks-which-rule` asks for retention with no rule named: the agent asks the crosswalk's question with both rules and gives no number.

The four skills are the same files as in `altegio-data`; the cases here cover both editions. The case in `altegio-data/evals` adds only what differs there: tools that change data are offered, and the skills must not call them.

## What the cases do not cover

- Relative periods such as "last week". The canned answers hold fixed dates in 2026, so the cases that ask for numbers over a period name its dates: one week or whole months.
- The second request of a conversation, such as "Add their phone numbers" after a list of clients.
- Sign-in in the browser and the answers of the real servers.
- Agents other than Claude Code.
