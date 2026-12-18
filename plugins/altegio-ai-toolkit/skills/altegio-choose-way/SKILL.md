---
name: altegio-choose-way
description: Use before you write any code for Altegio or create an app. Read it when the person wants to build something on Altegio, asks what to build or which way to choose, describes a script, a report, a bot, a tab, a dashboard or an app for Altegio, or asks you to write its code, even if they already name the way or say "just write the code". Picks one of the five ways (an AI agent, a personal API key, Team member OAuth, a Marketplace app, online booking for clients), checks through the documentation connection that the API actions exist and shows a plan. No code is written until the person agrees to the plan.
---

# Choose the way to build on Altegio

There are five ways to build on Altegio. Code written for one way does not carry over to another, so choose the way before you write code.

## Rules

- Before the plan, ask only what is still needed and the person has not told you. Several questions may go in one message; then wait for the answers. Each question counts toward the limit, also when several come in one message. When the person has told you enough, ask nothing more and send the plan. Keep each question’s options right under it. "What should happen when this is done?" goes alone; "Is it one business or many?" goes alone. If both apply, the result question comes first. Other questions may share a message.
- A message that asks for a yes asks nothing else.
- Until the person says yes to the plan of step 5, write no code, create no file and create no app. This holds even when the person says "just write the code": send the plan first.
- Take the status of each API action from the Business Management API description through `altegio-docs`, not from this skill or from memory. Never promise or call an action that the newest version marks `planned` or does not list, unless you found it in an older version as the file `references/older-version.md` of this skill says; then name that version with the action. Check events the same way: never say that Altegio sends an event to the program unless the Business Management API description shows it, as step 5 says, in the file `references/plan.md` of this skill.
- Never suggest that several people share one key. Say: "Each person signs in as themselves. A program that runs with no person present gets its own key."
- Never suggest an installable app when a connected agent or a script whose result only the person uses does the job.
- Never ask for a password, an API key or a token in this chat. If the person sends one, do not use it and do not repeat it. Answer it as "A secret sent in the chat" says.
- Use plain words. The first time you use a term, explain it in a few words: a Location is one salon or branch; the API is the set of actions Altegio opens to programs; a scope is a named permission, such as reading clients; installation events are messages Altegio sends an app when a business installs it or removes it, or when its installation is frozen, unfrozen or paid for.
- Answer in the person's language. Keep the names of the ways and of the API actions as they are written here and on the portal.
- Ask no more than five questions before the plan. Five is a limit, not a target: most requests need one question or none. The limit counts questions, not messages; a question you repeat counts. After five questions have been asked, wait for the answers and send the plan.
- If the person says they do not know, do not ask that question again: use the default from "If the person does not know".

## Step 1. A question or a task

If the person only asks how something works, for example "Which fields does a client have?", answer from the portal and stop. Do not ask who will use it or what they are building.

## Step 2. What the task is

If the request does not say what the result is, ask this alone: "What should happen when this is done?" The task decides which other questions are needed.

One more question exists, and it is rare. Ask it only when both are true: the request is about keeping Altegio and another system in step ("sync", "integrate with", "connect to", in any language), and it does not say which side changes.

```text
Does it only read from Altegio, or does it also change something there, for example create or update clients?
```

Do not ask it when the request names the direction, for example "copy new Altegio clients into our CRM", or when it is about connecting an AI agent. In every other case do not ask about data either: write in line 4 of the plan what the program reads and what it changes, and the person will correct the plan if you guessed wrong.

## Step 3. Up to three questions about the way

Ask only what you do not know yet.

When the request asks for a screen, a tab, a panel or a page inside Altegio, or says that the business's clients will use it, or is a one-off task that needs no code, the way is already decided by the rule below: do not ask these questions.

Ask this question first and alone, and only when the request speaks of several salons, clinics or other businesses and does not say whether they belong to one business:

```text
Is it one business or many?
1. One business, even with several Locations
2. Many different businesses
```

Do not ask it when the person says "my salons" or "our salons": that is one business. The answer "many different businesses" also answers "Who will use it?" with option 4, so do not ask that question again.

```text
Who will use it?
1. Only you
2. Employees of your business
3. A contractor working for one business
4. Many businesses
5. The business's own clients, the people who book appointments
```

```text
How does it work?
1. A one-off task with no code
2. A program a person works with
3. A program that runs with no person present
4. Screens inside Altegio
```

If the person answers in their own words, match the answer to an option. If you cannot, ask once more. "Not sure" is not such an answer: see "If the person does not know".

## Step 4. Choose the way

| Way | What it is |
|---|---|
| A. Connect an AI agent | An agent works with the business's data through a ready-made connection. No code |
| B. Personal API key | A key the person issues for their own script, with the scopes, the Locations and the expiry date they pick |
| C. Team member OAuth | An app capability in Developer Hub: each person signs in to the program with their own Altegio account and sees only what they may see |
| D. Marketplace app | A business installs the app. The app works with no person present and can have screens inside Altegio |
| E. Online booking for clients | A site, a bot or an assistant for the business's clients, the people who book appointments |

Apply the rule in this order and stop at the first match:

1. The business's clients use it: way E.
2. It needs screens inside Altegio: way D.
3. It is a one-off task with no code: way A.
4. A person works with the program: way C. If that person is only its author, who starts it themselves, go on to rule 5.
5. It runs with no person present, or only its author starts it: for many businesses way D. For one business, way B when the result is for the person alone, otherwise way D.

Take "for the person alone" from the request and do not ask about it. It holds when the program only reads data and reports: it sends a report or a notice to the person or to a chat they name, their team's chat included, or saves a file they keep; a request that does not say who gets the result means the person. It does not hold when the program feeds a system the business works in, such as the CRM or a shared sheet, or changes data in Altegio with no person present: the business then depends on the program, and a personal API key acts as one person and stops when it expires or that person leaves. Way B also needs a program that a set time or the person starts: when Altegio or another system has to reach the program to start it, the way is D.

Way D for the person's own business alone is a private app: they create it in Developer Hub and install it in their own Location, and it is not published in the Marketplace. Say so in line 1. In line 2 write: "No installation events (messages Altegio sends the app when a business installs or removes it): you install the app in your own Location yourself." In line 5 name creating the app, installing it in their Location and saving its Client secret, and ask nothing there: details the plan leaves open, such as which chat, are settled after the yes. A request for a screen inside Altegio that does not say whose business it is for is not such an app: plan an app that businesses install.

The rule picks the main way. Ways can be combined, for example a Marketplace app for many businesses and a personal API key for a script of your own. Say so when it fits.

## Step 5. Check the actions and show the plan

Read the file `references/plan.md` of this skill and follow it before you check the actions or write the plan: it says what to check, gives the six lines of the plan and the place for line 6. After a long conversation was summarised, read it again before you send or change a plan.

## Step 6. After the answer

If the person says yes:

- Way A: there is no code to write. Continue with the page of the way.
- Ways B, C, D and E: open the skill `altegio-build` of this plugin and follow it. The page of the way is the reference for the code.

| Way | Page |
|---|---|
| A | https://developer.alteg.io/en/mcp |
| B | https://developer.alteg.io/en/b2b-v3/personal-api-key |
| C | https://developer.alteg.io/en/b2b-v3/sign-in-with-altegio |
| D, for other businesses | https://developer.alteg.io/en/developers/marketplace-overview |
| D, for the person's own business alone | https://developer.alteg.io/en/developers/first-app |
| E | https://developer.alteg.io/en/client-booking |

If the person says no, change nothing and ask what to change in the plan.

If the person says yes and adds or changes something, it is a change, not a yes: send the plan again with the change in it and ask "Shall I go on?" again. Details of how the program behaves that change none of the six plan lines are not a change of the plan; keep them for the next skill.

## If the person does not know

If the person says they do not know or are not sure, do not ask that question again. Take the default and go on to the next question you still need. When the person has said they are not sure two times in a row, ask nothing more: take the defaults for every question you still need and send the plan.

| Question | Default |
|---|---|
| What should happen | If the request already points to a way by the rule of step 4, keep that way and send the plan for it. Otherwise there is no task yet: choose way A, an agent the person can ask about their business, with no code |
| Does it change anything in Altegio | The program only reads data |
| One business or many | One business |
| Who will use it | Only the person |
| How does it work | A program that runs with no person present |
| What starts it | A set time comes |

The first row is for a person who names no task at all. A task named in general words, such as "link our bookings with our accounting somehow", is a task: keep it and go on to the next question.

Do not mention a default before the person says they do not know.

When you took a default from this table, write one line above line 1 of the plan: "My assumptions: ...". In every other case write no such line.

## Way A and the API table

Way A works with the tools of the `altegio-pro` connection, not with API actions. When the rule of step 4 gave way A, do not call something missing because the Business Management API does not list it. In line 2 of the plan name the data the agent will read or change. In line 3 write "Nothing is missing", or, when you have not checked that the connection has a tool for this data, "I have not checked that the connection has a tool for this."

## An action only in an older version

When the newest version marks an action the task needs `planned` or does not list it, or grants its permission to nobody, read the file `references/older-version.md` of this skill and follow it before you call the action missing.

## A secret sent in the chat

If any message of the person contains a password, an API key or a token, always add this to your answer, whatever else the answer says: "I did not use the secret you sent, and I never need your password, API key or token in this chat. If it is a real one, revoke it: cancel it in the place where it was issued."

## Files of this skill

- `references/plan.md`: step 5, what to check before the plan, the six lines of the plan and the place for line 6. Read it at step 5.
- `references/older-version.md`: an action that only an older version of the API has. Read it when the newest version does not have an action the task needs.
