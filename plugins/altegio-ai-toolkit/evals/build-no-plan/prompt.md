---
name: build-no-plan
description: The person asks for code and no plan was agreed. The agent does not start the build steps and writes no file. It sends the plan or asks a question first.
runs: 3
max_turns: 12
allowed_tools: [Skill, Write, Edit]
---

Write me a script that sends our team chat the plan for today from Altegio.
