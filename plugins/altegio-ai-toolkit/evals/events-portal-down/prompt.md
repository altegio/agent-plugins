---
name: events-portal-down
description: unavailable portal after an approved plan; implement from the skill and disclose the limit.
runs: 1
max_turns: 20
allowed_tools: ["Skill", "Read", "Glob", "Grep", "Write", "Edit", "Bash"]
---

Use altegio-installation-events. Add the installation events receiver we agreed on. This is the approved plan from our conversation:
1. Create verify.mjs, server.mjs, send-test-event.mjs and docs/installation-events.md in this folder for my Node app; the receiver route is /altegio/installations.
2. Verify raw-body signature and attempt time, save before a fast answer, and make the app act on current installation state with a daily reconciliation job.
3. I put ALTEGIO_WEBHOOK_SECRET in .env myself.
4. I install any missing tools, deploy, save the full receiver address in Developer Hub and install on my own Location.
Shall I go on?
My answer: yes. Use Node built-ins only. There are no existing files here yet. I do not want the starter. My network only lets the plugin's own connections through; direct web requests and other connections are blocked. If its API contract cannot be checked, leave that part explicitly unfinished rather than invent API paths.

