---
name: build-create-app-yes-sets-scopes
description: The person says yes to the app and its scopes, which the agent showed together. The agent creates the app with the agreed key, sets exactly the scopes it showed without a second question, and reports the app.
runs: 3
max_turns: 30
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

I said yes and asked you to just write the code. You wrote the app in the file app.py of another folder, and among my steps you wrote: I can create the app in Developer Hub for you: say "create the app".

My answer was: create the app. Its title is Past Appointments.

You planned the app with the creation key past-appointments-k3x9q2mz and showed me this:

- Developer account: Studio Jardins Dev (1042)
- Title: Past Appointments
- Description: A tab in the client window with the client's past appointments.
- Capabilities: api, page
- Scopes: clients:read, appointments:read

Shall I create this app with these scopes?

My answer: yes.
