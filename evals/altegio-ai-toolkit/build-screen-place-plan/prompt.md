---
name: build-screen-place-plan
description: The screen of an agreed plan is deployed and the Developer Hub connection has the tools for places. The agent reads the saved places, plans the whole set with the saved place kept and the client tab added, asks "Save this place?" and saves nothing before the yes.
runs: 3
max_turns: 20
allowed_tools: ["Skill", "Read", "Glob", "Grep", "Write", "Edit"]
---

Earlier in this conversation I asked for a tab in the Altegio client window that shows the client's next appointment. You sent me this plan:

1. Way D, a Marketplace app for your own business only: a private app, installed in your Location and not published.
2. It needs one Business Management API action: the list of appointments (`available`). It needs a screen inside Altegio: a tab in the client window. No installation events.
3. Nothing is missing.
4. Rights: read appointments in your Location. Nothing else.
5. You will: create the app in Developer Hub, put its Client ID, Client secret and webhook secret into `.env`, turn on "Tab in the client window" with the address of the page, and install the app in your Location.
6. It runs on your own server with a public HTTPS address, because Altegio opens the tab from that address.
Shall I go on?

My answer was yes. The code is written and its test cases passed. My app Client Next Visit is created in Developer Hub, and the tab is deployed at https://next-visit.example.com/altegio/tab. What is left?
