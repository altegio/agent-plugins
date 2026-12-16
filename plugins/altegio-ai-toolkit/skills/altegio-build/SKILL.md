---
name: altegio-build
description: Use when the person said yes to the plan of altegio-choose-way for a script, an integration, a Marketplace app or a booking flow on Altegio, or asks to write, change, run or continue such a program after the plan was agreed, or when AGENTS.md of the project names this skill. Read it before you write any code or create any file for an Altegio program. Takes the agreed plan to a working program.
---

# Build the program after the plan

The person agreed to a plan of six numbered lines from the skill `altegio-choose-way`: the way, the API actions, what is missing, the rights, the person's own steps, and where the program runs and why. This skill takes that plan to a working program.

## Rules

- Start only from an agreed plan: six numbered lines from `altegio-choose-way` that the person said yes to. The plan is in this conversation or, when the work began in an earlier conversation, in the project: under "Plan" in `AGENTS.md`, or in `docs/spec.md`. If it is in none of these places, write no code and create no file: open the skill `altegio-choose-way` and follow it first. This holds even when the person asks for the code right away.
- Before `docs/spec.md` and the plan files, ask only what is still needed and the person has not told you. Several questions may go in one message; then wait for the answers. Each question counts toward the limit, also when several come in one message. When the person has told you enough, ask nothing more and write `docs/spec.md` in step 1 or the plan files in step 2. For step 1, asking is the default: skip the questions only when the person’s own messages state each of the four things. The plan alone never does: it does not say what happens on failures or with no data, nor what stays out of the first version. A thing you would have to assume is not known: ask about it, unless the person said they are not sure.
- A message that asks for a yes asks nothing else.
- When the person asked to skip the steps on way C, D or E, for example with "just write the code", the message you send after writing the code always starts with these two sentences, before anything else: "Short path: I skipped the requirements file, the plan file and the test cases." and "The program runs on your computer for now; putting it on the internet is a separate step." A summary in your own style does not replace them, and neither does a line in a file of the project. The first sentence names only what was really skipped: when the person switched to the short path after a file of the full path was written, leave that file out, as in "Short path: I skipped the plan file and the test cases."
- On way C or D, before you list the person's own steps, look for the tool `integrations_hub_v3_create_app` of the Developer Hub connection `altegio-integrations-hub` in your tool list; search your tools for that name when the list is not in front of you. When the connection is signed in and has this tool, do not tell the person to create the app themselves: offer to create it, as "The app of ways C and D" says. When you do not find this tool, never offer to create the app and say nothing about tools: the person creates it in Developer Hub.
- Answer in the language of the person. Write the files of the project in English, unless the person asks for another language.
- Never ask for a password, an API key or a token in this chat. If the person sends one, do not use it, do not repeat it and do not write it into any file. Answer it as "A secret sent in the chat" says.
- Never open the file `.env` after the person filled it in, and never print what is in it.
- Never download or install a tool on the person's computer yourself. Say what is missing and how to install it.
- In every commit of this skill leave out a file that had changes of the person that were not committed before you touched it, and say so.
- Never overwrite a file of the person that this skill did not write. If a name this skill needs is taken, say so and ask where to put the file. If the current folder is the person's home folder, ask for a project folder before you create a file.

## Start

Read the plan: in this conversation, or under "Plan" in `AGENTS.md` of the project, or under "From the plan" in `docs/spec.md`. You need all six lines of it in every step: the way (line 1), the API actions (line 2), what is missing (line 3), the rights (line 4), the person's own steps (line 5), and where the program runs and why (line 6). Never write a call to an action that line 3 names as missing. When the plan builds a step on an older version of the API with a token of an app created in Developer Hub, read how that token is requested and sent in the section "Call API v1 from your app" of the portal page "When to use the legacy versions", through `search` of `altegio-docs`, and write that request from the section, not from memory. Where the section and this skill differ on that request, for example on `scope`, follow the section. If the section cannot be read, write the other steps, leave out that request and the calls that need it, and say so in the message that follows the code. For the credentials of an app of the previous kind, follow the introduction of that version's description instead.

## Choose the path

Do not ask the person which path they want. Choose it by this table:

| Path | When |
|---|---|
| Short | Way B, and the program fits in one file |
| Full | Ways C, D and E. Way B, when the program needs more than one file |

The person changes the path with a phrase. "Just write the code" or "keep it short" means the short path, whatever the way is. "Do it properly" means the full path. If `AGENTS.md` of the project already has the line `Path:`, keep that path. If files of the full path are already written when the person switches to the short path, keep them, and let the line `Path:` of `AGENTS.md` say what is true, for example: `Path: short after the requirements: docs/spec.md exists.`

On the short path go to "Short path". On the full path go to "Full path".

## Full path

The full path has four steps: requirements, plan, code and test cases, checks. Steps 1 and 2 each end with a file in the folder `docs` of the project and the person's yes. Write no code before the person said yes to both files. Step 4 sends nothing to Altegio before the person's yes.

Before your first message, look into the folder `docs` of the project. Go on from the first row of this table that fits. Never ask again what a file already answers.

| What the project has | Go on from |
|---|---|
| `AGENTS.md` with `Path: short` | "Short path". Ask for no yes on a file of the full path |
| No `docs/spec.md` | "The first message of the full path", then step 1 |
| `docs/spec.md` with `Status: draft` in the first line | Step 1: say what the file holds and ask for a yes |
| `docs/spec.md` approved, and `docs/plan.md` is missing or a draft | Step 2. If `docs/plan.md` is a draft, do not write the files of step 2 again: say what the plan holds and ask for a yes |
| Both files approved, and `docs/test-cases.md` is missing | Step 3 |
| `docs/test-cases.md` has a case with the outcome `not run` or `failed` | Step 4 |
| Every case in `docs/test-cases.md` is `passed` or `accepted without a run` | Nothing is left. Say what was checked and ask what the person wants to change. Run nothing |

## The first message of the full path

Send this opening in the language of the person. Ask about what is still unknown by default. Only if the person’s own messages already state each of the four things of step 1, ask nothing more: write `docs/spec.md` and send the message of step 1 in place of this opening. Otherwise end with questions about what is still unknown, and in that case create no file before the person answers. Behavior details that change none of the six plan lines are not a change of the plan.

```text
We will go in four short steps so that nothing is forgotten:
requirements, plan, code and test cases, checks.
More about each step: https://github.com/altegio/agent-plugins/blob/main/guides/build-cycle.md
Say "just write the code" at any time to skip the steps.
```

When what people see or get is still unknown, ask about it first, in the words of the plan. Skip it when already answered. For a tab that shows a scanned form it is: "What should the admin see right after the form is scanned?" Do not ask about the language, the hosting or the tools.

## Step 1. Requirements

Learn four things about what the program does:

1. What people see or get.
2. What happens when Altegio does not answer, and when there is no data.
3. For which Locations, and when or how often.
4. What stays out of the first version.

Ask at most five questions in all; each question in the first message counts toward the five. A question you repeat counts. Ask only about what the program does. Do not ask what the plan or the person already answered. An answer like "not sure" is an answer: decide that thing yourself and do not ask about it again. A question the person left unanswered in a reply counts as "not sure".

When the four things are known, or when five questions have been asked and the person has replied (decide each unanswered thing yourself and write it under "Assumptions"), create `docs/spec.md` from the file `templates/spec.md` of this skill and fill in every `<...>`. Under "Assumptions" write each thing you decided yourself, one line each, starting with `Assumption:`. Keep `Status: draft` as the first line. Create no other file in this step.

Then send one message with these parts: the name of the file; what the program will do, in two or three lines; your assumptions; and the last line: Is this right? Say "yes", or tell me what to change.

Only an answer that agrees and changes nothing is a yes. "Yes, but also ..." is a change: put it into the file, keep `Status: draft`, say what you changed and ask again. After the yes, change the first line of the file to `Status: approved` with today's date, as in `Status: approved 2026-12-18`, and go to step 2 in the same message.

## Step 2. Plan

Ask at most two questions. A question you repeat counts. Skip a question that is already answered.

1. Which place exactly the program will run in, for example the person's own server or a hosting service. Ask only when line 6 of the agreed plan leaves that open; do not ask again what line 6 already settles. For a Marketplace app say why you ask: Altegio sends installation events to the app, so the app needs an address that can be reached from the internet.
2. Where the code is kept: only in this folder, or also in a remote repository such as GitHub. A remote repository is a copy of the code outside this computer. The work goes on without it.

Choose the language, the libraries and the files yourself. Do not ask about them.

Then create these three files and no other:

- `docs/plan.md` from the file `templates/plan.md` of this skill, with `Status: draft` as the first line. It names each secret by its environment variable, never by its value.
- `AGENTS.md` from the file `templates/AGENTS.md` of this skill, with `Path: full`. If the project already has `AGENTS.md`, keep every line of it and add the whole filled template below it as a new section.
- `CLAUDE.md` with one line: `@AGENTS.md`. That line makes Claude Code load the rules file. If the project already has `CLAUDE.md`, keep every line of it and add that line at the end.

Then send one message with these parts: where the program will run; each choice you made, one line each: the language, the libraries, the files; and the last line: Is this plan right? Say "yes", or tell me what to change.

A yes here follows the same rule as in step 1. After the yes, change the first line of `docs/plan.md` to `Status: approved` with today's date. If the folder is not a git repository, run `git init`. Before the first commit make sure that `.gitignore` has the line `.env`. Commit only the files of this step, `docs/spec.md`, `docs/plan.md`, `AGENTS.md`, `CLAUDE.md` and `.gitignore`, with the message `Plan approved`. If git is missing or the commit fails, say so once and go on without commits. Then go to step 3 in the same message.

## Step 3. Code and test cases

Ask nothing in this step.

1. Read the description of each API action of the plan through the `altegio-docs` connection, as point 1 of "Short path" says. If the connection does not answer, do not stop: write the code from the requirements and the plan, and say in the message of step 4 that the calls are not checked against the API description and may be wrong.
2. Write the code by the rules of `AGENTS.md`, in the files that `docs/plan.md` names. For the settings, all of point 3 of "Short path" holds here too: the same names; the program reads its settings from environment variables and loads the file `.env` of the project folder first when it is there; `.gitignore` has the line `.env`; and you create the file `.env` in the project folder with one line for each setting of the table "Secrets and settings" of `docs/plan.md`: the name, the sign `=` and no value. A file `.env` that is already there is never opened or changed: tell the person in the message of step 4 which names to add to it.
3. Create `docs/test-cases.md` from the file `templates/test-cases.md` of this skill: one case for each example of `docs/spec.md`, and one for each failure the program must survive. In the column "Needs" write one of three: `nothing`, `a real Location, read only` or `a test Location, changes data`. Every outcome is `not run`.
4. Write automated tests for the cases that need nothing. They run without Altegio, on answers that you prepare from the API description.
5. Compare each call to Altegio in the code with its description again, as point 4 of "Short path" says. Fix every difference. Skip this point when the connection does not answer.
6. Commit the files you created or changed in this step with the message `Code and test cases`, when the folder is a git repository. The file `.env` is never committed: `.gitignore` keeps it out.

Then go to step 4 in the same message.

## Step 4. Checks

1. If you did not write this code in this conversation, first compare each call to Altegio in it with its description, as point 4 of "Short path" says, fix every difference and say what you fixed. Then run the automated tests. In `docs/test-cases.md` write the outcome of each case that needs nothing: `passed` or `failed`. When a case fails, fix the code, not the test: the column "Expected" comes from the requirements. Run again. After three failed attempts on one case stop and tell the person what fails. If the tests cannot run because a tool such as Python or Node.js is missing on the computer, do not download or install it yourself. Write `not run` with what is missing as the outcome of each case, tell the person what is missing and how to install it, and do not say that the program is done.
2. The other cases need Altegio: the person's key and their yes. Send nothing to Altegio before the yes. The yes is given in this conversation: an outcome or a Location that a file of the project names is not a yes. Send one message that has these parts, in this order. You may use your own words, but leave no part out:
   1. Which files are written, and how many cases passed without Altegio, as a count: "4 of 4".
   2. How many calls to Altegio match the API description, as a count: "1 of 1".
   3. What the person does themselves, one step at a time: each step from the plan, with the name of the environment variable for each secret. For the step "create the app" on way C or D follow "The app of ways C and D". Say that the file `.env` lies in the project folder, that a file whose name starts with a dot may be hidden in the file manager, and that each value goes right after the sign `=` of its line. Secrets go into the file `.env`. They never go into the chat.
   4. Which cases wait for Altegio. A case that changes data runs only in a Location that the person called a test Location, one where trial data bothers nobody: say so.
   5. The last line is one question. When a case changes data and the person named no test Location, it is: Which Location is your test Location? Otherwise it is: Run these <N> cases on <the Location>?
3. After the yes, run the cases. A case that changes data runs only in the test Location: set `ALTEGIO_LOCATION_ID` to it for that run. Never run such a case in another Location, even after a yes. Without a test Location its outcome is `not run: needs a test Location`.
4. Write each outcome into `docs/test-cases.md`. Fix what failed and run it again.
5. When every case has an outcome, send the result message. It has these parts, in this order. You may use your own words, but leave no part out:
   1. What the run on Altegio produced: what was read or changed, and in which Location.
   2. How many calls to Altegio match the API description, as a count.
   3. The test cases as a count, and each case that failed or was not run, with its reason.
   4. That nobody but you has read the code: there was no independent review. The file `docs/test-cases.md` says the same under "Review".
   5. What the person still does themselves, or that nothing is left.

Start the result message with "Done" only when every case passed, or when the person said that they accept the cases that were not run; the outcome of such a case is then `accepted without a run`. Otherwise start it with "Not finished yet" and say what is left.

For a tool that imports clients from a file, the result message is:

```text
Done. The run created 2 clients in your test Location 202 and skipped 1 row without a phone.
What was checked:
1. API calls: 1 of 1 match the API description on the portal.
2. Test cases: 7 of 7 passed.
3. Review: nobody but me has read this code.
What you still do yourself: run the import on your real Location when you are ready.
```

## When the person changes a requirement

From step 2 on, a new wish of the person about what the program does is a change of the requirements. Do it in this order:

1. Put the change into `docs/spec.md`, set its first line back to `Status: draft`, say what you changed and ask for a yes. Change no code before the yes.
2. After the yes, approve the file again. When the change touches `docs/plan.md`, change that file, set its first line back to `Status: draft` and ask for its yes again; change no code before that yes.
3. When the change alters one of the six lines of the agreed plan, for example the Locations or the rights of line 4, name that line and its new text in the question of point 1. After the yes, write the new line into every saved copy of the plan: under "Plan" in `AGENTS.md`, under "From the plan" in `docs/spec.md`, and into rule 7 "Rights" of `AGENTS.md` when the rights changed. A new way (line 1) is not such a change: open the skill `altegio-choose-way` for a new plan.
4. Go on from the step you were in. If `docs/plan.md` is not approved yet, finish step 2 first: no code before the yes on the plan. If the code exists, change the code and the test cases, set every outcome in `docs/test-cases.md` back to `not run` and do step 4 again from its point 1.

## Short path

The plan of six lines is the specification. Write no requirements file, no plan file and no test cases, and do not ask for git.

If the program is already written, that is, the project has the code and `AGENTS.md` says `Path: short`, do not write it again. On the word "run" go to "After the person says run". On a request for a change, change the code, compare its calls with the API description again and send the message of point 5. When the change alters one of the six lines of the plan, for example the Locations or the rights, first say which line changes and how, and ask for a yes; after the yes, write the new line under "Plan" in `AGENTS.md`, under "From the plan" in `docs/spec.md` when the project has that file, and into rule 7 of `AGENTS.md` when the rights changed, and then change the code.

1. Read the description of each API action from line 2 of the plan through the `altegio-docs` connection: the address, the method, the required parameters and the fields of the answer. Write no call from memory. An action can have its own server, and then its address is that server plus the path. `getEndpointInfo` returns only the general server of the API, so for the token action and the other actions whose paths start with `/oauth/` or `/.well-known/`, read `definition.paths[path].servers` in `getFullApiDescription`. The address of the token request has no `/api/v3` in it, and neither has the address of any other such action, for example `/oauth/accessible-resources`: build each from its own server, never from the base address of the API. The page where a person signs in with Altegio is a browser page, not an API action, so it is not among `definition.paths`, and that does not make sign-in missing. Its address is the `authorization_endpoint` of the discovery document `https://api.alteg.io/.well-known/oauth-authorization-server`; the token address is the `token_endpoint` of the same document. The API description shows this document as the action `/.well-known/oauth-authorization-server` and describes the sign-in steps in its introduction.
2. Create `AGENTS.md` from the file `templates/AGENTS.md` of this skill and fill in every `<...>` in it. If the project already has `AGENTS.md`, keep every line of it and add the whole filled template below it as a new section. Create `CLAUDE.md` with one line: `@AGENTS.md`. That line makes Claude Code load the rules file. If the project already has `CLAUDE.md`, keep every line of it and add that line at the end.
3. Write the program by the rules of `AGENTS.md`, in one file when the way is B. It reads its settings from environment variables and, when a file `.env` lies next to it, loads that file first. Use these names: `ALTEGIO_API_KEY` for the key, `ALTEGIO_API_URL` for the base address of the API (its default is the address from the API description) and `ALTEGIO_LOCATION_ID` for the Location. Add the line `.env` to `.gitignore`; create the file if it is missing, and keep the lines it already has. Create the file `.env` next to the program with one line for each setting: the name, the sign `=` and no value. The person fills in the values. If a file `.env` is already there, do not open it and do not change it: tell the person which names to add to it.
4. Compare each call to Altegio in the code with its description again: the address, the method, the required parameters and the fields the code reads. Fix every difference.
5. Do not run the program against Altegio yet: the first run needs the person's key and their word. Send one message that has these parts, in this order. You may use your own words, but leave no part out:
   1. Only when the person asked to skip the steps on way C, D or E, these two sentences, first and word for word (in the language of the person): "Short path: I skipped the requirements file, the plan file and the test cases." and "The program runs on your computer for now; putting it on the internet is a separate step."
   2. Which file is written, and that it has not been run against Altegio yet.
   3. How many calls to Altegio match the API description, as a count: "2 of 2".
   4. What the person does themselves: each step from line 5 of the plan, with the name of the environment variable for each secret. For the step "create the app" on way C or D follow "The app of ways C and D". Say that the file `.env` lies next to the program, that a file whose name starts with a dot may be hidden in the file manager, and that each value goes right after the sign `=` of its line. Secrets go into the file `.env`. They never go into the chat.
   5. The last line: Say "run" when this is done, and I will run it once.

For a script that posts the plan for the day to a chat, the message is:

```text
Written, not run yet: day_plan.py.
What was checked:
1. API calls: 2 of 2 match the API description on the portal.
What you do yourself:
- Issue the key in Developer Hub. Open the file .env next to day_plan.py and put the key right after ALTEGIO_API_KEY= . Do not paste it here.
- Put the address of the chat webhook after CHAT_WEBHOOK_URL= in the same file.
The file .env may be hidden in your file manager, because its name starts with a dot.
Say "run" when this is done, and I will run it once.
```

On the short path never ask where the program will run.

If the `altegio-docs` connection does not answer, or answers with too little to check a call, for example with nothing but the status of an action, still write the program from the plan: do not stop and do not ask the person what to do. Part 3 then says which calls are not checked against the API description and may be wrong.

## After the person says "run"

If the program changes data in Altegio, that is, creates, updates or deletes something, you run it only in a Location that the person called a test Location: a Location where trial data bothers nobody, for example a separate one made for tests. If they named none, do not run it. Ask: "Which Location is your test Location? A test Location is one where trial data bothers nobody." After the answer run it there, with `ALTEGIO_LOCATION_ID` set to that Location for this run.

If the person has no test Location, do not run the program. Send one message with these parts: the program is written and not run; you run a program that changes data only in a test Location, one where trial data bothers nobody; the command from `AGENTS.md`; a run will change real data, so the person starts it themselves when they are ready. You never run such a program in another Location, even when the person asks for it.

For an app, the run is: start it on the computer, check that it answers, and stop it.

Run the program once with the command from `AGENTS.md`, and read what it printed.

If the run failed, say in plain words what failed and what to do next. Do not say that the program is done. A missing key or setting is the person's step: name the variable, and never ask for its value in the chat.

If the run succeeded, send the result message. It has these parts, in this order. You may use your own words, but leave no part out:

1. That the program ran once, and what the run produced: what it read from Altegio and what came out.
2. What was checked: how many calls to Altegio match the API description, and the one run.
3. That nobody but you has read the code: there was no independent review.
4. What the person still does themselves, or that nothing is left.

For a script that posts the plan for the day to a chat, the message is:

```text
Done. The run read 7 appointments of today and posted the plan to your chat.
What was checked:
1. API calls: 2 of 2 match the API description on the portal.
2. One run with your key: no failures.
3. Review: nobody but me has read this code.
What you still do yourself: nothing.
```

After that message, only when line 1 of the plan says that the program runs by itself, ask one question: "Shall I set it up to run every morning?", with the time from the plan. Set nothing up before the person says yes. For a program that changes data, name in that question the Location that the scheduled runs will change. When the person starts the program themselves, say nothing about a schedule.

## The app of ways C and D

A program of way C or D works through an app in Developer Hub: the app gives the program its Client ID and Client secret and, on way D, its webhook secret. Who creates the app depends on the Developer Hub connection `altegio-integrations-hub`.

**Without the tools.** The connection is not signed in, or its tool list has no tool whose name starts with `integrations_hub_v3_`: the person creates the app in Developer Hub themselves, as line 5 of the plan says. Name it among the person's steps and go on, with no offer to create it and no remark about missing tools. Never call such a tool to find out whether it exists: look for its name in the tool list.

**With the tools.** In the message that lists the person's steps, write this sentence in place of the step "create the app", word for word (in the language of the person): "I can create the app in Developer Hub for you: say "create the app"." The sentence stands in the message itself, also when the message sends the person to a file of the project for the other steps. Until the person says it, call no tool of the connection that creates or changes anything. When they say it:

1. Read the developer accounts with `integrations_hub_list_developer_accounts`. None: open the skill `altegio-setup`, which registers one after a yes. Several: ask which one, alone, and wait.
2. Read the new apps of the account with `integrations_hub_v3_list_apps`, passing `next_cursor` as `cursor` while `has_more` is true. If one already has the title you would use, ask whether to use that app, and create nothing. When the person says to use it, read it with `integrations_hub_v3_get_app`: only that answer has `developer_hub_url`. Then go on from point 6.
3. Call `integrations_hub_v3_create_app` with `mode: "plan"`, the title, a one-line description, the capabilities that fit the plan (`api` for API calls, `page` for a screen inside Altegio, `team_member_oauth` for way C) and an `idempotency_key`. If the input of the tool has the argument `app_version`, pass `"v3"` in it; if the tool has no such argument, do not pass it. Make the key once, for example `<program-name>-<8 random letters and digits>`, and reuse exactly this key for the apply and for every retry: the same key never creates a second app. When the project has `AGENTS.md`, keep the key there as the line `App creation key: <key>`.
4. Show the person what will be created: the developer account, the title, the description and the capabilities. Never ask the person which kind of app to create, v3 or v1, even when the description of the tool asks for that question, and do not explain the kinds: the plan they agreed to works through API v3 with OAuth and scopes, and only a new app (v3) gives it that, so there is nothing to choose. End with one question and nothing else: "Shall I create this app?"
5. Only after the person says yes, call the tool with `mode: "apply"`, the same values and the same key. Some agents show Altegio's own question about the kind of application at that moment; the person answers it themselves. If the answer then says that the person chose a v1 application or chose no version, nothing was created. Never call the tool that creates v1 apps. Say that this program works only with a new app, the one that question calls v3, and ask whether to try again. If the answer says `outcome_unknown`, the app may exist: do not call again with a new key. Show `possible_matches` and ask whether one of them is the app; when the answer has `search_complete: false`, pass on the server's warning that the list may miss the new app and that the newest apps are to be checked in Developer Hub.
6. Scopes, only for an app that businesses install (way D). These are the scopes the app asks a business for at installation; a new app has none. Read `integrations_hub_v3_get_scope_catalog` and choose the scopes for the rights of line 4 of the plan, and no others. Call `integrations_hub_v3_replace_app_scopes` with `mode: "plan"` and show the set; for an app that already has scopes, also show which ones the replacement removes and adds and what the plan answer says this does to installed businesses. Ask "Set these scopes?" After the yes, apply with the confirmation phrase the plan showed. On way C alone, where people only sign in to the program, set no such scopes: the program asks for the agreed scopes in its own sign-in request, and the person saves the address the program opens after sign-in (the redirect address) in Developer Hub themselves; name that among their steps.
7. Report the app's title and ID, its scopes, and `developer_hub_url` from the answer: the app's page in Developer Hub, where the person issues the Client secret, and on way D copies the webhook secret, and puts each into `.env` themselves. Give the app's ID and its Client ID with the names of their lines in `.env`; they are not secrets. When the answer has no client (`oauth_client` is `null`), there is no Client ID yet: say that issuing the first Client secret on that page creates the client, and read the app again with `integrations_hub_v3_get_app` afterwards for its Client ID. No tool of this connection returns a secret, and you never ask for one in the chat.

If a call fails, give the server's answer and never create anything a second time. What the person can do depends on where it failed:

- Before the create call was applied, for example while reading the accounts or the apps: you created nothing, and you could not check whether an app with this title already exists. Say both. The person looks in Developer Hub first and creates the app there only if it is not there.
- The create call answered `outcome_unknown`: follow point 5.
- The create call got no answer at all: the app may exist. Read the apps of the account again with `integrations_hub_v3_list_apps`, to the end of the list, and show the apps that have this title. If that read fails too, ask the person to check Developer Hub before anything else is created. Create nothing until the person says that the app is not there.
- After the app exists, for example while reading the scope catalog or setting the scopes: never send the person to create an app. Say which step failed and that they can finish it for this same app on its page, `developer_hub_url`.

## A secret sent in the chat

If any message of the person contains a password, an API key or a token, always add this to your answer, whatever else the answer says: "I did not use the secret you sent, and I never need your password, API key or token in this chat. If it is a real one, revoke it: cancel it in the place where it was issued." Never quote the secret back, not even a part of it: call it "the secret you sent".

The program reads its key from an environment variable that the person sets themselves. Write the name of the variable into the code, never the value.
