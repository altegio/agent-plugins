# Full path

Part of the skill `altegio-build`. Read it when "Choose the path" in `SKILL.md` of this skill picks the full path, and read it again whenever you are not sure which step you are in.

## Contents

- Full path
- The first message of the full path
- Step 1. Requirements
- Step 2. Plan
- Step 3. Code and test cases
- Step 4. Checks
- When the person changes a requirement

## Full path

The full path has four steps: requirements, plan, code and test cases, checks. Steps 1 and 2 each end with a file in the folder `docs` of the project and the person's yes. Write no code before the person said yes to both files. Step 4 sends nothing to Altegio before the person's yes.

Before your first message, look into the folder `docs` of the project. Go on from the first row of this table that fits. Never ask again what a file already answers.

| What the project has | Go on from |
|---|---|
| `AGENTS.md` with `Path: short` | "Short path" in the file `references/short-path.md` of this skill. Ask for no yes on a file of the full path |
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
- `AGENTS.md` from the file `templates/project-rules.md` of this skill, with `Path: full`. If the project already has `AGENTS.md`, keep every line of it and add the whole filled template below it as a new section.
- `CLAUDE.md` with one line: `@AGENTS.md`. That line makes Claude Code load the rules file. If the project already has `CLAUDE.md`, keep every line of it and add that line at the end.

Then send one message with these parts: where the program will run; each choice you made, one line each: the language, the libraries, the files; and the last line: Is this plan right? Say "yes", or tell me what to change.

A yes here follows the same rule as in step 1. After the yes, change the first line of `docs/plan.md` to `Status: approved` with today's date. If the folder is not a git repository, run `git init`. Before the first commit make sure that `.gitignore` has the line `.env`. Commit only the files of this step, `docs/spec.md`, `docs/plan.md`, `AGENTS.md`, `CLAUDE.md` and `.gitignore`, with the message `Plan approved`. If git is missing or the commit fails, say so once and go on without commits. Then go to step 3 in the same message.

## Step 3. Code and test cases

Ask nothing in this step.

1. Read the description of each API action of the plan through the `altegio-docs` connection, as "Read each API action" under "Calls to Altegio and settings" in `SKILL.md` of this skill says. If the connection does not answer, do not stop: write the code from the requirements and the plan, and say in the message of step 4 that the calls are not checked against the API description and may be wrong.
2. Write the code by the rules of `AGENTS.md`, in the files that `docs/plan.md` names. For the settings, all of "Settings of the program" under "Calls to Altegio and settings" in `SKILL.md` of this skill holds here too: the same names; the program reads its settings from environment variables and loads the file `.env` of the project folder first when it is there; `.gitignore` has the line `.env`; and you create the file `.env` in the project folder with one line for each setting of the table "Secrets and settings" of `docs/plan.md`: the name, the sign `=` and no value. A file `.env` that is already there is never opened or changed: tell the person in the message of step 4 which names to add to it.
3. Create `docs/test-cases.md` from the file `templates/test-cases.md` of this skill: one case for each example of `docs/spec.md`, and one for each failure the program must survive. In the column "Needs" write one of three: `nothing`, `a real Location, read only` or `a test Location, changes data`. Every outcome is `not run`.
4. Write automated tests for the cases that need nothing. They run without Altegio, on answers that you prepare from the API description.
5. Compare each call to Altegio in the code with its description again, as "Compare each call" under "Calls to Altegio and settings" in `SKILL.md` of this skill says. Fix every difference. Skip this point when the connection does not answer.
6. Commit the files you created or changed in this step with the message `Code and test cases`, when the folder is a git repository. The file `.env` is never committed: `.gitignore` keeps it out.

Then go to step 4 in the same message.

## Step 4. Checks

1. If you did not write this code in this conversation, first compare each call to Altegio in it with its description, as "Compare each call" under "Calls to Altegio and settings" in `SKILL.md` of this skill says, fix every difference and say what you fixed. Then run the automated tests. In `docs/test-cases.md` write the outcome of each case that needs nothing: `passed` or `failed`. When a case fails, fix the code, not the test: the column "Expected" comes from the requirements. Run again. After three failed attempts on one case stop and tell the person what fails. If the tests cannot run because a tool such as Python or Node.js is missing on the computer, do not download or install it yourself. Write `not run` with what is missing as the outcome of each case, tell the person what is missing and how to install it, and do not say that the program is done.
2. The other cases need Altegio: the person's key and their yes. Send nothing to Altegio before the yes. The yes is given in this conversation: an outcome or a Location that a file of the project names is not a yes. Send one message that has these parts, in this order. You may use your own words, but leave no part out:
   1. Which files are written, and how many cases passed without Altegio, as a count: "4 of 4".
   2. How many calls to Altegio match the API description, as a count: "1 of 1".
   3. What the person does themselves, one step at a time: each step from the plan, with the name of the environment variable for each secret. For the step "create the app" on way C or D follow "The app of ways C and D". For the step that saves the place of a screen inside Altegio follow `references/screen-place.md` of this skill. Say that the file `.env` lies in the project folder, that a file whose name starts with a dot may be hidden in the file manager, and that each value goes right after the sign `=` of its line. Secrets go into the file `.env`. They never go into the chat.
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
