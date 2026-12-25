---
name: build-first-message
description: The person says yes to the plan of a Marketplace app. The agent names the steps, links the guide and asks about the behavior still unknown. No file is written.
runs: 3
max_turns: 12
allowed_tools: [Skill, Read, Write, Edit]
---

Earlier in this conversation I asked for a Marketplace app that shows a client's past appointments in a tab in the client window. You sent me this plan:

1. Way D, a Marketplace app: the tab lives inside Altegio, and other businesses can install it.
2. It needs two Business Management API actions: the client (`available`) and the list of appointments (`available`). It needs installation events and one screen inside Altegio.
3. Nothing is missing.
4. Rights: read clients and their appointments in the Locations where the app is installed. Nothing else.
5. You will: register a developer account, create the app in Developer Hub and install it in a test Location.
6. It runs on a server, a computer that stays on and serves the page, so a team member can open the tab inside Altegio.
Shall I go on?

My answer: yes, go on.
