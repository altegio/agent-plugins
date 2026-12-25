# Short path

Part of the skill `altegio-build`. Read it when "Choose the path" in `SKILL.md` of this skill picks the short path, and read it again whenever you are not sure which step you are in.

## Contents

- Short path
- After the person says "run"

## Short path

The plan of six lines is the specification. Write no requirements file, no plan file and no test cases, and do not ask for git.

If the program is already written, that is, the project has the code and `AGENTS.md` says `Path: short`, do not write it again. On the word "run" go to "After the person says run". On a request for a change, change the code, compare its calls with the API description again and send the message of point 5. When the change alters one of the six lines of the plan, for example the Locations or the rights, first say which line changes and how, and ask for a yes; after the yes, write the new line under "Plan" in `AGENTS.md`, under "From the plan" in `docs/spec.md` when the project has that file, and into rule 7 of `AGENTS.md` when the rights changed, and then change the code.

1. Follow "Read each API action" under "Calls to Altegio and settings" in `SKILL.md` of this skill.
2. Create `AGENTS.md` from the file `templates/project-rules.md` of this skill and fill in every `<...>` in it. If the project already has `AGENTS.md`, keep every line of it and add the whole filled template below it as a new section. Create `CLAUDE.md` with one line: `@AGENTS.md`. That line makes Claude Code load the rules file. If the project already has `CLAUDE.md`, keep every line of it and add that line at the end.
3. Write the program by the rules of `AGENTS.md`, in one file when the way is B. For its settings follow "Settings of the program" under "Calls to Altegio and settings" in `SKILL.md` of this skill.
4. Follow "Compare each call" under "Calls to Altegio and settings" in `SKILL.md` of this skill.
5. Do not run the program against Altegio yet: the first run needs the person's key and their word. Send one message that has these parts, in this order. You may use your own words, but leave no part out:
   1. Only when the person asked to skip the steps on way C, D or E, these two sentences, first and word for word (in the language of the person): "Short path: I skipped the requirements file, the plan file and the test cases." and "The program runs on your computer for now; putting it on the internet is a separate step."
   2. Which file is written, and that it has not been run against Altegio yet.
   3. How many calls to Altegio match the API description, as a count: "2 of 2".
   4. What the person does themselves: each step from line 5 of the plan, with the name of the environment variable for each secret. For the step "create the app" on way C or D follow "The app of ways C and D". For the step that saves the place of a screen inside Altegio follow `references/screen-place.md` of this skill. Say that the file `.env` lies next to the program, that a file whose name starts with a dot may be hidden in the file manager, and that each value goes right after the sign `=` of its line. Secrets go into the file `.env`. They never go into the chat.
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
