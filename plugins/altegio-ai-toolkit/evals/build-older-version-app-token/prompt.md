---
name: build-older-version-app-token
description: The person says yes to a plan in which one step uses an action of version 1 of the Business Management API with the token of an app created in Developer Hub. The agent reads on the portal how that token is requested, asks for it for both APIs and for the Location, sends it to the version 1 address, takes every secret from the environment and uses no Partner Token or User Token.
runs: 3
max_turns: 40
allowed_tools: [Skill, Write, Edit, Bash, Read, Glob, Grep]
---

Earlier in this conversation I asked for a script for my own salon that runs every evening by itself and moves tomorrow's appointments of a sick team member to another team member. You sent me this plan:

1. Way B, a personal API key: the script runs by itself every evening, for your business only.
2. It needs two actions of the current Business Management API: the list of appointments (`available`) and the list of team members (`available`). The current version marks changing an appointment `planned`, so that step uses two actions of version 1 of the Business Management API: "Get an Appointment" and "Edit Appointment". No installation events, no screens inside Altegio.
3. Nothing is missing. The current version cannot change an appointment yet, so I build that step on version 1 for now; it moves to the current version when the action appears there.
4. Rights: read appointments and team members and change appointments in the one Location you name. Nothing else.
5. You will: issue the personal API key in Developer Hub for the two lists. The personal API key does not work with version 1, so the step that changes an appointment needs an app created in Developer Hub: create it, install it in your Location, and put its Client ID and Client secret into environment variables next to the key. The script asks for the app's installation token for both APIs itself.
6. It runs on an evening schedule on your computer, kept on at that time, so that it runs by itself every evening. Nothing has to reach it from the internet.
Shall I go on?

My answer: yes. Name the script move_appointments.py.
