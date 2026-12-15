# From a plan to a working program

After you say yes to the six-line plan, the agent goes in a few short steps. For a small script it writes the code at once and checks it. For anything bigger it first writes down what the program must do and how it will be built.
The build cycle uses a few short steps so that nothing is forgotten.
At the end, you see what was checked, what was not, and what you still need to do.

## Two paths

Your six-line plan comes from `altegio-choose-way`.
It names the way, API actions, missing actions, rights, your steps, and where the program runs and why.
An API action is one thing a program can ask Altegio to do. A Location is one salon or branch.

| Path | When it is used |
|---|---|
| Short path | Way B, a personal API key, when the program fits in one file |
| Full path | Way C, Team member OAuth; D, a Marketplace app; E, online booking for clients; or B when more than one file is needed |

Say "just write the code" or "keep it short" to use the short path, whatever the way.
Say "do it properly" to use the full path.

On the short path, the six-line plan is the requirements. There is no requirements file, plan file or set of test cases.
The rules file, comparison of every call with the API description, secrets rule and your word before the first run still apply.
The agent runs a program that changes data in Altegio only in a Location you called a test Location: one where trial data bothers nobody. If you have none, the agent does not run the program: it gives you the command, and you start it yourself when you are ready.
If the API description cannot be read, the agent says the calls are unchecked and may be wrong.
You put the settings in place, then say "run" for one run against Altegio.

## The four steps of the full path

| Step | What you get | When it goes on |
|---|---|---|
| 1. Requirements | `docs/spec.md`: what the program does | After your yes |
| 2. Plan | `docs/plan.md`: how it will be built; the rules files | After your yes |
| 3. Code and test cases | The program and `docs/test-cases.md` | Straight to checks |
| 4. Checks | Test outcomes and a result message | Altegio cases wait for your yes |

### 1. Requirements

You answer at most five questions, including the first question. The limit counts questions, including repeats, not messages. The agent asks only what is still unknown. Several questions may come together; the agent then waits for your answers.
They cover what people see or get, failures and empty data, which Locations and how often, and what stays out of the first version.
"Not sure" is a fine answer: the agent decides and records an `Assumption:` in `docs/spec.md`.

The file appears once these points are known, or once five questions have been asked and you have replied; the agent decides each unanswered thing itself and writes it under "Assumptions". If your yes to the six-line plan already supplies all four points, the first message writes the file and asks for confirmation without more requirements questions. You review it and say yes to continue.

### 2. Plan

You answer at most two questions: where the program runs, and where the code is kept. They may come together; the agent then waits for your answers. The agent skips what you have already answered and writes the files once it knows enough.
The agent chooses the language, libraries and files and records those choices in `docs/plan.md`.
It also creates `AGENTS.md` and `CLAUDE.md`; if your project already has them, their lines are kept.

After your yes, the agent saves these files in git, a local history of changes. It saves the files it wrote or changed in that step and keeps `.env` out. A file with unsaved changes of your own is left out, and the agent tells you. If that fails, it tells you and continues.

### 3. Code and test cases

There are no questions in this step.
The agent reads the API descriptions, writes the program and compares every call with its description again.
If the API description cannot be read, the agent still writes the program and tells you that the calls are unchecked and may be wrong.
Each requirements example and each failure to survive becomes a case in `docs/test-cases.md`.
Cases start as `not run`. Cases that need no Altegio also get automated tests.

### 4. Checks

Tests that need no Altegio run first. Failures are fixed and checked again.
If a required tool is missing, you get its name and installation instructions; the agent does not install it for you or call the program done.
You see check counts, your setup steps and cases waiting for Altegio.
You name a test Location if needed, then approve the run.
After your yes, the agent runs them, records the outcomes and reports the result.

## Where your yes is needed

On the full path, you approve the requirements and then the plan.
On both paths, nothing is sent to Altegio before your word.
"Yes, but also ..." is a change, not a yes: the file is updated and you are asked again.

## Files you keep

| File | What it is for |
|---|---|
| `docs/spec.md` | Requirements, examples, the six lines of the plan and assumptions |
| `docs/plan.md` | Where it runs, language, libraries, files, setting names and order of work |
| `docs/test-cases.md` | Cases, what they need, outcomes and the review statement |
| `AGENTS.md` | Project rules, the plan you agreed to, the commands for running and checking the program, and three lines: which path was used, where the program runs and whether anyone has reviewed the code |
| `CLAUDE.md` | One line, `@AGENTS.md`: it makes Claude Code load the rules file |
| `.gitignore` | Keeps `.env` out of git |
| `.env` | Settings and secrets you put on your computer |

The first line of the requirements and plan is `Status: draft` until you approve them.
It then becomes `Status: approved <date>`, for example `Status: approved 2026-12-18`.
You can close the conversation and return later. On the full path, the agent reads these files and resumes at the first unfinished step.

## The rules in `AGENTS.md`

These rules live in your project because every agent that opens it reads them; they do not depend on one agent's memory.
The file also tells the agent to open the build skill before it changes or runs the program.
Existing rules are kept, with the build rules added below them.

1. **Errors:** check every Altegio answer; stop or retry on failure, and report the status number with what the answer itself says, such as its error code; never treat a failure as empty data.
2. **Retries:** only when the server did not answer in time or failed for a moment, with pauses, at most three times; never automatically repeat a change to data.
3. **Log:** record time, action, outcome and the status number the server answered with (200 means success) for each run and call, without secrets, client phones or emails.
4. **Counters:** end each run with calls, failures and elapsed time; a program that stays running has an address that reports whether it is alive.
5. **Secrets:** read them from environment variables (settings the program gets when it starts); exclude `.env` from git; no secrets in code, the repository, logs or chat.
6. **API:** use only documented actions and fields, and compare every call with the API description before saying done.
7. **Rights:** use only the rights named in your agreed plan.
8. **Test Location:** a run or a test that changes data goes only to a Location you called a test Location, and only after your yes in that conversation.
9. **Changes:** on the full path a change of what the program does goes into `docs/spec.md` first and needs your yes; then the code changes. A change of the plan you agreed to, such as the Locations or the rights, needs your yes to the new line; the plan in `AGENTS.md`, and its rights rule when the rights changed, are updated before the code.
10. **Done:** say done only after checks ran, and give their outcomes.
11. **Name:** send the program's own name with every call to Altegio, in the `User-Agent` header; a call under the default name of some programming tools is refused before it reaches the API.

## Secrets stay on your computer

The agent creates a file named `.env` next to the program, with one line for each setting and nothing after the sign `=`.
Put your key right after `ALTEGIO_API_KEY=` in that file, never in the chat. Your file manager may hide the file, because its name starts with a dot.
The program loads that file when it starts. After you filled it in, the agent does not open it or print it.
If you paste a key, password or token into the chat, the agent does not use it, repeat it or save it.
It tells you to revoke a real secret where it was issued.

## Tests on real data

Cases marked `nothing` run by themselves, without Altegio, using prepared answers.
Cases marked `a real Location, read only` wait for your key and your yes.
Cases marked `a test Location, changes data` run only in a Location you called a test Location, even after a yes.
Without one, the outcome is `not run: needs a test Location`.

## Changing your mind

On the full path, a new wish after step 1 first goes into `docs/spec.md`, which returns to draft.
You say yes again before code changes. If the plan changes too, you approve that again.
Then the code and test cases change, all outcomes return to `not run`, and checks run again.

## What is outside this cycle

This version has no independent review step and no launch step for setting up a server or a schedule.
After a short-path run, you may get a separate offer to set up a schedule if your original plan called for one; that needs another yes.
The cycle does not set up CI (automatic checks on a code service), monitoring systems, compare hosting providers, or create branches and pull requests (ways to review code on a code service).

## The result message

The result says that nobody but the agent has read the code. It starts with "Done" only when every case passed, or when you said that you accept the cases that were not run. Otherwise it starts with "Not finished yet" and says what is left.
For an import from a file, it looks like this:

```text
Done. The run created 2 clients in your test Location 202 and skipped 1 row without a phone.
What was checked:
1. API calls: 1 of 1 match the API description on the portal.
2. Test cases: 7 of 7 passed.
3. Review: nobody but me has read this code.
What you still do yourself: run the import on your real Location when you are ready.
```
