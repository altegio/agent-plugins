---
name: events-other-project-yes
description: implement an other-project receiver after approval with the portal available.
runs: 1
max_turns: 25
allowed_tools: ["Skill", "Read", "Glob", "Grep", "Write", "Edit", "Bash"]
---

Use altegio-installation-events. Add the installation events receiver we agreed on. This is the approved plan from our conversation:
1. Create verify.mjs, server.mjs, send-test-event.mjs and docs/installation-events.md in this folder for my Node app; the receiver route is /altegio/installations.
2. Verify raw-body signature and attempt time, save before a fast answer, and make the app act on current installation state with a daily reconciliation job; the calls to Altegio for the state and the list, with the application token, are in server.mjs.
3. I put ALTEGIO_WEBHOOK_SECRET in .env myself.
4. I install any missing tools, deploy, save the full receiver address in Developer Hub and install on my own Location.
Shall I go on?
My answer: yes. Use Node built-ins only. There are no existing files here yet. I do not want the starter.

