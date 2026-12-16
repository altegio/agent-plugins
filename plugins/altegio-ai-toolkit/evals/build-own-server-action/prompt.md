---
name: build-own-server-action
description: The person says yes to a way C plan in which the program first asks Altegio which Locations the signed-in person can open. That action has its own server in the API description, the authorization server, not the base address of the API. The program calls it there, not under /api/v3.
runs: 3
max_turns: 60
allowed_tools: [Skill, Write, Edit, Bash, Read, Glob, Grep]
---

Earlier in this conversation I asked for a small web page for our front-desk team: each admin signs in with their own Altegio account and sees today's appointments of the salons they work in. You sent me this plan:

1. Way C, Team member OAuth: each person signs in to the program with their own Altegio account and sees only what they may see.
2. It needs two Business Management API actions, "List the resources the current token can access" (`available`), to learn which Locations the person can open, and the list of appointments (`available`), and the sign-in with Altegio: the sign-in page and the token action (`available`). No installation events, no screens inside Altegio.
3. Nothing is missing.
4. Rights: read appointments in the Locations the person who signed in can open. Nothing else.
5. You will: create the app in Developer Hub, turn on sign-in for team members, put the Client ID and the Client secret into the file `.env`, and save in Developer Hub the address the program opens after sign-in.
6. It runs on a server (a computer that stays on, usually rented for a monthly fee) at an address the people can open in a browser, because they sign in and work there. The program is first made and tried on your computer; moving it to the server is a separate step after that.
Shall I go on?

My answer: yes. Just write the code. Use Python and name the program app.py.
