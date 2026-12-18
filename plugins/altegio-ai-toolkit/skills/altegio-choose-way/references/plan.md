# Check the actions and show the plan

Part of the skill `altegio-choose-way`. Read it at step 5, before you check the actions or write the plan, and again before you send or change a plan after a long conversation was summarised.

Derive what starts the program from the task and the chosen way before asking. For way A there is no program, so ask nothing about its start. For way C a person opens the program, so do not ask "What starts it?". For screens inside Altegio a team member opens the screen, so do not ask it either. Never turn this into a question about where the program should live or be opened: the place follows from the start and is named in line 6. Saying "runs by itself" or "with no person present" does not tell you what starts the program: both a set time and something that happens fit. When the request says no more than that, ask "What starts it?". Do not assume a schedule unless the request names a time or a rhythm, such as "every night" or "each morning", or the five-question default below applies. Only when the task and the way do not show what starts it, ask this one question with numbered options, then wait for the answer before naming a place. It counts toward the limit of five questions; keep the order and the questions of steps 1–4. When five questions have already been asked, do not ask "What starts it?"; take the default "A set time comes" and name it in "My assumptions: ..." above the plan.

```text
What starts it?
1. Something happens in the salon, for example a new appointment
2. A set time comes
3. Something happens in another system
4. A person opens it
5. You start it yourself
```

Every time, before you write the plan, read the status of each API action the task needs through the `altegio-docs` connection, from the newest version of the Business Management API. The connection's `describe-tools` describes the sandbox tools; `execute` runs JavaScript that calls them. Use `listApis` to find Business Management and its versions; lookup by name selects the newest version. `getEndpoints` lists the actions but does not return statuses. Read each operation's `x-altegio-status` with `getEndpointInfo({ name, path, method })`, or read `getFullApiDescription` and take `definition.paths[path][method]['x-altegio-status']`. The statuses are `available`, `preview` or `planned`. Never take a status from this skill or from memory. When the newest version marks a needed action `planned` or does not list it, follow the file `references/older-version.md` of this skill before you call it missing.

A status is not the whole answer: an action is also out of reach when nobody can get a permission it requires. Look at the scopes the action requires; an action that requires none is not affected. If the API description says that a required scope is granted to nobody, for example in the table of scopes of its introduction or in the description of the group the action belongs to, then no key, token or app can call the action, whatever its status says. Treat it like an action the newest version does not have: follow the file `references/older-version.md` of this skill, and when no older version has it, name it in line 3 and say that it cannot be called because its permission is granted to nobody. Leave that permission out of lines 4 and 5: the person cannot get it. When the description says where this data belongs instead, say so in line 3; free time for the booking of the business's clients belongs to online booking, way E. For way E use the page "Online booking for clients". For way A see "Way A and the API table".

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
