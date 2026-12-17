# Skill evals

Run from the plugin folder:

```bash
claude plugin eval . --ablation none --no-publish --allow-tools Write
```

Each case is one request to the agent. The data connection is replaced by the canned answers in `mocks/`, so no sign-in is needed and nothing reaches Altegio. `Write` is granted for the export case: the agent writes the CSV file itself.

`mocks/altegio-pro-readonly/_tools.json` holds the real descriptions and input schemas of the tools the cases use, copied from the tool list of [altegio/altegio-pro-mcp](https://github.com/altegio/altegio-pro-mcp). The answers are simplified stand-ins. Names in them are made up.

`export-cannot-write` is the export request in an agent that cannot save a file: the case withholds the file tools with `disallowed_tools`, because `--allow-tools Write` gives `Write` to every case of the run, whatever its `allowed_tools` say. The answer must hold no rows, must not say that a file exists and must ask before it shows the table in the chat.

`named-location-missing` names a Location that the connection does not list while one other Location is open: the agent says which Locations it can use and reads nothing. `named-location-among-several` names one of two open Locations: the agent reads that one and does not ask.

`find-lapsed-clients` passes only when the agent calls `analytics_get_client_reactivation_candidates` with a date in `last_visit_on_or_before`. The canned answer of `clients_search` differs from it on purpose: it also holds two clients with recent visits, and `no-recent-visitors` fails an answer that lists them, which is what an unfiltered client search would give.

Twelve cases check what a number counts: `product-revenue-goods-alone`, `cancellations-two-numbers`, `till-lower-than-revenue`, `revenue-answers-then-says`, `previous-period-not-calendar-month`, `occupancy-arrived-only`, `new-clients-by-card`, `lost-clients-crossed-threshold`, `average-check-against-revenue-per-visit`, `memberships-sold-from-day-end`, `team-sales-do-not-add-up` and `two-locations-add-amounts-not-clients`. Each asks for a business number and passes when the agent answers without asking first, takes the number from the report the skill names and says what is in it. Their canned answers hold numbers that add up, so that a number taken from the wrong report shows: revenue of 30,000 is services, products and top-ups, and the 40 cancelled appointments of the overview are 25 deleted ones and 15 no-shows. `previous-period-not-calendar-month` and `two-locations-add-amounts-not-clients` pick the answer by the start date or the Location of the call, from the `fixtures` folder of the case. No case covers the report builder: the cases have no canned answers for its tools.

The four skills are the same files as in `altegio-data`; the cases here cover both editions. The case in `altegio-data/evals` adds only what differs there: tools that change data are offered, and the skills must not call them.

## What the cases do not cover

- Relative periods such as "last week". The canned answers hold fixed dates in 2026, so the cases that ask for numbers over a period name its dates: one week or whole months.
- The second request of a conversation, such as "Add their phone numbers" after a list of clients.
- Sign-in in the browser and the answers of the real servers.
- Agents other than Claude Code.
