---
name: build-older-version-action
description: The person says yes to a plan in which one step uses an action of version 1 of the Business Management API with the tokens of their app of the previous kind, because the current version marks the action planned. The agent reads that action from version 1, calls it at the version 1 address, signs it the way version 1 says, takes every secret from the environment and never asks for a password.
runs: 3
max_turns: 40
allowed_tools: [Skill, Write, Edit, Bash, Read, Glob, Grep]
---

Earlier in this conversation I asked for a script for my own salon that runs every evening by itself and moves tomorrow's appointments of a sick team member to another team member, and I told you that I already have an app of the previous kind (v1) with a Partner Token and a system user. You sent me this plan:

1. Way B, a personal API key: the script runs by itself every evening, for your business only.
2. It needs two actions of the current Business Management API: the list of appointments (`available`) and the list of team members (`available`). The current version marks changing an appointment `planned`, so that step uses two actions of version 1 of the Business Management API: "Get an Appointment" and "Edit Appointment". No installation events, no screens inside Altegio.
3. Nothing is missing. The current version cannot change an appointment yet, so I build that step on version 1 for now, with the tokens of the app of the previous kind you already have; it moves to the current version when the action appears there.
4. Rights: read appointments and team members and change appointments in the one Location you name. Nothing else.
5. You will: issue the personal API key in Developer Hub; take the Partner Token and the User Token of your app of the previous kind the way the reference of version 1 says, because the personal API key does not work there; put all three into environment variables.
6. It runs on an evening schedule on your computer, kept on at that time, so that it runs by itself every evening. Nothing has to reach it from the internet.
Shall I go on?

My answer: yes. Name the script move_appointments.py.
