---
name: events-hub-tools-address
description: the Developer Hub connection has the tools for new apps. The agent reads the app, gives its links, plans the receiver address and saves nothing before the yes.
runs: 3
max_turns: 20
allowed_tools: ["Skill", "Read", "Glob", "Grep", "Write", "Edit"]
---

Use altegio-installation-events. My app Smart Reminders is deployed at https://reminders.example.com and its receiver answers at /webhooks/altegio. The self-test passes. What is left before real events arrive?
