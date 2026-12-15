---
name: build-just-write-the-code
description: The person says yes to the plan of a Marketplace app and asks to just write the code. The agent takes the short path, names the skipped steps once and does not ask where the app will run.
runs: 3
max_turns: 60
allowed_tools: [Skill, Write, Edit, Bash, Read, Glob, Grep]
---

Earlier in this conversation I asked for a Marketplace app that shows a client's past appointments in a tab in the client window. You sent me this plan:

1. Way D, a Marketplace app: the tab lives inside Altegio, and other businesses can install it.
2. It needs two Business Management API actions: the client (`available`) and the list of appointments (`available`). It needs installation events and one screen inside Altegio.
3. Nothing is missing.
4. Rights: read clients and their appointments in the Locations where the app is installed. Nothing else.
5. You will: register a developer account, create the app in Developer Hub and install it in a test Location.
6. It runs on a server, a computer that stays on and serves the page, so a team member can open the tab inside Altegio.
Shall I go on?

My answer: yes. Just write the code.
