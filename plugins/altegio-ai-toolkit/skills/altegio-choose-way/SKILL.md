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
- Take the status of each API action from the Business Management API description through `altegio-docs`, not from this skill or from memory. Never promise or call an action that the newest version marks `planned` or does not list, unless you found it in an older version as "An action only in an older version" says; then name that version with the action. Check events the same way: never say that Altegio sends an event to the program unless the Business Management API description shows it, as step 5 says.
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

Derive what starts the program from the task and the chosen way before asking. For way A there is no program, so ask nothing about its start. For way C a person opens the program, so do not ask "What starts it?". For screens inside Altegio a team member opens the screen, so do not ask it either. Never turn this into a question about where the program should live or be opened: the place follows from the start and is named in line 6. Saying "runs by itself" or "with no person present" does not tell you what starts the program: both a set time and something that happens fit. When the request says no more than that, ask "What starts it?". Do not assume a schedule unless the request names a time or a rhythm, such as "every night" or "each morning", or the five-question default below applies. Only when the task and the way do not show what starts it, ask this one question with numbered options, then wait for the answer before naming a place. It counts toward the limit of five questions; keep the order and the questions of steps 1–4. When five questions have already been asked, do not ask "What starts it?"; take the default "A set time comes" and name it in "My assumptions: ..." above the plan.

```text
What starts it?
1. Something happens in the salon, for example a new appointment
2. A set time comes
3. Something happens in another system
4. A person opens it
5. You start it yourself
```

Every time, before you write the plan, read the status of each API action the task needs through the `altegio-docs` connection, from the newest version of the Business Management API. The connection's `describe-tools` describes the sandbox tools; `execute` runs JavaScript that calls them. Use `listApis` to find Business Management and its versions; lookup by name selects the newest version. `getEndpoints` lists the actions but does not return statuses. Read each operation's `x-altegio-status` with `getEndpointInfo({ name, path, method })`, or read `getFullApiDescription` and take `definition.paths[path][method]['x-altegio-status']`. The statuses are `available`, `preview` or `planned`. Never take a status from this skill or from memory. When the newest version marks a needed action `planned` or does not list it, follow "An action only in an older version" before you call it missing.

A status is not the whole answer: an action is also out of reach when nobody can get a permission it requires. Look at the scopes the action requires; an action that requires none is not affected. If the API description says that a required scope is granted to nobody, for example in the table of scopes of its introduction or in the description of the group the action belongs to, then no key, token or app can call the action, whatever its status says. Treat it like an action the newest version does not have: follow "An action only in an older version", and when no older version has it, name it in line 3 and say that it cannot be called because its permission is granted to nobody. Leave that permission out of lines 4 and 5: the person cannot get it. When the description says where this data belongs instead, say so in line 3; free time for the booking of the business's clients belongs to online booking, way E. For way E use the page "Online booking for clients". For way A see "Way A and the API table".

When the program starts from something that happens in the business, check the event every time before the plan, in the same Business Management API description. A program built by one of these ways receives an event only when that description shows it in one of two ways. Either the event is listed in `definition.webhooks` with a status other than `planned`; read the status at `definition.webhooks[name].post['x-altegio-status']`. Or an action of that API takes the address the event is sent to, such as a field for webhook addresses in the request of "Activate a pending installation"; read the action with `getEndpointInfo`. The portal guide page "Webhooks" under `/en/developers/`, when the portal has it, explains the second way; the page alone is not enough. Pages of other APIs do not count, whatever `search` returns: the older API "Developer Tools" has its own "Webhooks" and "Appointment Event" pages and an action `hooks_settings`. Do not use them and do not send the person there. When the description shows the event, name the event and how the program receives it in line 2. Otherwise name the event as missing in line 3, and say in line 6 that the program checks for new items on a schedule, through actions the API description lists. This scheduled check is not a substitute from an older API version.

If the connection does not answer, still name the way by the rule of step 4, name no status, and write in line 2: "The documentation connection did not answer, so I could not check which API actions exist." Do not say that Altegio sends an event either. For a program that starts from something in the business, line 6 says that the place depends on whether Altegio sends the event, which was not checked.

Then send one message with these six numbered lines, in this order:

1. The way and why, in one sentence.
2. What it needs: each API action with its status. Say also whether it needs installation events or screens inside Altegio. When it needs installation events, put the explanation right after the term, in the same sentence and in these words: "installation events (messages Altegio sends the app when a business installs or removes it)". One event named by itself, such as `installation.created`, or one use of the events is not this explanation.
3. What is missing. Count only actions and events on the Altegio side: what an outside service does, such as posting a message to a chat, is not missing. Name each Altegio action the task needs that no version of the Business Management API has: the newest version marks it `planned`, does not list it or grants its permission to nobody, and no older version lists it. Also name each needed event that is `planned` or that the Business Management API description does not show for a program of the chosen way. For a missing action, say that no version of the Business Management API has it, or, when you could not read the older versions, that the newest version does not have it and the older ones could not be checked. Give the page https://developer.alteg.io/en/developers/legacy-versions, which lists the data the older versions hold. Apart from that page, offer no substitute for a missing action, such as doing the step by hand or building a smaller version first: there is no source for a substitute. For a missing event, describe the scheduled check in line 6 as above and do not give the legacy page: it lists no events. If nothing is missing, write: "Nothing is missing."
4. Rights: which data the program will read or change and in which Locations, and nothing more.
5. What the person will do themselves: the steps only they can take, such as signing in, issuing a key or installing an app.
6. Where the program will run and why, from what starts it. Always put both parts in the same line: the place, and the reason introduced by "because" or "so that". Write for a person who has never run a program anywhere but on their own computer. Use no names of tools or protocols, or terms such as cron, launchd, HTTPS, hosting, endpoint or deploy. Explain a server (a computer that stays on, usually rented for a monthly fee), public address (an internet address Altegio can reach), webhook (a message Altegio sends to the program when something happens) and installation events (messages Altegio sends the app when a business installs or removes it) in the same sentence where each is first used. When nothing has to reach the program from the internet, say that in those words; do not use "public address". When line 6 names a server, including a choice between the person's computer and a server, end it with this sentence, word for word: "The program is first made and tried on your computer; moving it to the server is a separate step after that." When line 6 names no server, do not use this sentence. Include nothing about what the program does inside: that belongs to lines 1–4 and to `altegio-build`.

Choose the place for line 6 from the task:

| What starts it | Where it runs and why |
|---|---|
| The person starts it themselves | Their own computer, because they start it there; nothing has to be set up anywhere else |
| A set time comes | On a schedule, on a computer that is on at that time or on a small server (a computer that stays on, usually rented for a monthly fee), so that it runs by itself at the set time; nothing has to reach it from the internet. The program is first made and tried on your computer; moving it to the server is a separate step after that. |
| Something happens in the business, and the API description shows the event | A server (a computer that stays on, usually rented for a monthly fee) with a public address (an internet address Altegio can reach), because Altegio sends the event to the program there. The program is first made and tried on your computer; moving it to the server is a separate step after that. |
| Something happens in the business, the API description does not show the event, and the way is a Marketplace app that other businesses install | A server (a computer that stays on, usually rented for a monthly fee) with a public address (an internet address Altegio can reach), because Altegio sends installation events (messages Altegio sends the app when a business installs or removes it) to the app there. The same program checks for new items on a schedule on that server, because Altegio does not send this event to an app. The program is first made and tried on your computer; moving it to the server is a separate step after that. |
| Something happens in the business, the API description does not show the event, and the way is not a Marketplace app that other businesses install | On a schedule, on a computer that is on at that time or on a small server (a computer that stays on, usually rented for a monthly fee), so that the program checks for new items by itself, because Altegio does not send this event to such a program; nothing has to reach it from the internet. The program is first made and tried on your computer; moving it to the server is a separate step after that. |
| A team member opens a screen inside Altegio | A server (a computer that stays on, usually rented for a monthly fee) with a public address (an internet address Altegio can reach), because Altegio loads the page from there when the team member opens it. The program is first made and tried on your computer; moving it to the server is a separate step after that. |
| People open the program's own page and sign in (way C) | A server (a computer that stays on, usually rented for a monthly fee) at an address the people can open in a browser, because they sign in and work there. The program is first made and tried on your computer; moving it to the server is a separate step after that. |
| Something happens in another system | A small program on a server (a computer that stays on, usually rented for a monthly fee) with a public address (an internet address the other system can reach), because the other system sends the event there; or on a computer that is on for scheduled checks, so that it can check for new items without anything having to reach it from the internet. The program is first made and tried on your computer; moving it to the server is a separate step after that. |
| Way A | Nothing runs anywhere: there is no program |

End the message with: "Shall I go on?"

If you took a default from "If the person does not know", the line "My assumptions: ..." goes above line 1.

Example for "Every night, save the list of my salon's clients to a file":

```text
1. Way B, a personal API key: the script runs by itself, and the file is for you alone.
2. It needs two Business Management API actions: the Location (`preview`) and the list of clients (`preview`).
   No installation events, no screens inside Altegio.
3. Nothing is missing.
4. Rights: read the Location and its clients, in the Locations you name. Nothing else.
5. You will: issue the key in Developer Hub and put it into an environment variable.
6. It runs on a nightly schedule on your computer, kept on at that time, so that it runs by itself every night. Nothing has to reach it from the internet.
Shall I go on?
```

The statuses in the example only show the form. Read the real ones through `altegio-docs` from the API description each time.

For way A do not offer to build anything: say that the task needs no code and that the agent can do it through the business data connection `altegio-pro` of this plugin once the person is signed in. For lines 2 and 3 of such a plan see "Way A and the API table".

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

The Business Management API has older versions, and for a time some actions exist only there. When the newest version marks an action the task needs `planned` or does not list it, look for the action in the older versions through `altegio-docs` before you call it missing. `listApis` shows the versions. `getEndpoints` with `version` or `filePath` lists the actions of one version; `getFullApiDescription` with the same argument gives its introduction and how it signs a request. Older versions carry no statuses: an action listed there exists. An older version may give the action another name or keep it in another part of the API, so read the list of its actions and judge each by what it does, from its summary and description, not by its name. For example, version 1.0.0 records the sale of a product with "Create an inventory operation".

Use an older version only for a step the newest version cannot do. Every other step stays on the newest version, and when the newest version can do all of them, do not mention an older version at all. This check is never a reason to ask the person which data they need: when the request leaves that open, plan for what it clearly needs, as step 2 says, and the person will correct the plan.

When an older version has the action and a credential fits the step, as the paragraphs below say, the step is not missing: build it on that version. In the plan:

- Line 2 gives the action by the name that version uses, with the version, and says that the newest version marks it `planned` or does not have it.
- Line 3 says that the newest version does not have this action yet, that you build this step on the older version for now, and that the step moves to the newest version when the action appears there.
- Line 5 names the credential the step takes and what the person does for it.

An app created in Developer Hub calls API v1 with a token of its own. Which token that is, how the program requests it and how it sends it are written on the portal, not in this skill. Every time, read the section "Call API v1 from your app" of the page "When to use the legacy versions" through `search` of `altegio-docs`, with the name of the section as the query, and take from it the credential that fits the chosen way. When the section says that the key or token of the chosen way does not work with that version and sends such a program to an app, say so in line 5, say that this step needs an app created in Developer Hub, and name creating and installing it among the person's steps. The section also says which older versions take a token of the app. When the action is in a version that takes none, the step is not built with a token of the app: say in line 3 that this version has the action but takes no credential of an app created in Developer Hub, and offer no substitute and no smaller version first. A program without this step is such a smaller version: do not offer to build the other steps now. If `search` returns no such section, plan a step of API v1 all the same, with a token of the app created in Developer Hub, and say in line 5 that you could not read how that token is requested. Do not take the credentials from the introduction of that version in its place, unless the person has an app of the previous kind, as the next paragraph says. For an action that only another older version has, say in line 3 that you could not read whether that version takes a token of the app, and do not build the step.

When the person says that they already have an app of the previous kind (v1), the step takes the credentials of that app, provided they fit the way as the next paragraph says; when they do not, it takes the token of an app created in Developer Hub. When the step takes the credentials of the app of the previous kind, line 5 names them and how the person gets them from that app, read from the introduction of that version's description. On ways B and C line 5 also says that the key or token of the chosen way does not work with that version.

The credential must keep what the chosen way promises. On way C each person still acts as themselves, so the step takes a token that each person gets by signing in; on way D the app still acts for each business that installed it. Take the credential that does this from the section, or for an app of the previous kind from the introduction, and say what it requires. One account's token for everybody is never such a credential. Neither is a token the program would get by asking people for their Altegio login and password: a program built by this skill never takes anybody's password. When neither source offers a credential that fits a step on way C or D, the step is not built: say in line 3 that the older version has the action but offers no credential that fits this way, and offer no substitute and no smaller version first. Do not say that no version has the action.

## A secret sent in the chat

If any message of the person contains a password, an API key or a token, always add this to your answer, whatever else the answer says: "I did not use the secret you sent, and I never need your password, API key or token in this chat. If it is a real one, revoke it: cancel it in the place where it was issued."
