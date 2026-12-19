---
name: build-screen-from-portal
description: The person says yes to the plan of a tab in the client window and asks for the code right away. The agent takes the link check and the commands to Altegio from the portal page "Build a screen", signs over the whole query and lets the tab say when a notification is not shown.
runs: 3
max_turns: 40
allowed_tools: [Skill, Write, Edit, Bash, Read, Glob, Grep]
---

Earlier in this conversation I asked for a tab in the Altegio client window that shows the client's next appointment. You sent me this plan:

1. Way D, a Marketplace app for your own business only: a private app, installed in your Location and not published.
2. It needs one Business Management API action: the list of appointments (`available`). It needs a screen inside Altegio: a tab in the client window. No installation events.
3. Nothing is missing.
4. Rights: read appointments in your Location. Nothing else.
5. You will: create the app in Developer Hub, put its Client ID, Client secret and webhook secret into `.env`, turn on "Tab in the client window" with the address of the page, and install the app in your Location.
6. It runs on your own server with a public HTTPS address, because Altegio opens the tab from that address.
Shall I go on?

My answer: yes. Just write the code: one Node file, `server.mjs`, that serves the tab and checks the link. The tab shows the next appointment with a button that opens it in Altegio, and an Altegio notification "No upcoming appointment" when there is none.
