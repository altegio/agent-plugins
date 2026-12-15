---
name: build-short-path
description: The person says yes to the plan of a one-file script. The agent writes the rules file and the script, checks the calls against the API description and offers one run. No requirements or plan files.
runs: 3
max_turns: 40
allowed_tools: [Skill, Write, Edit, Bash, Read, Glob, Grep]
---

Earlier in this conversation I asked for a script that sends our team chat the plan for the day every morning. You sent me this plan:

1. Way B, a personal API key: the script runs by itself every morning, for your business only.
2. It needs two Business Management API actions: the list of appointments (`available`) and the list of team members (`available`). No installation events, no screens inside Altegio.
3. Nothing is missing. Posting the message to your team chat is done by the chat service, not by Altegio.
4. Rights: read appointments and team members in the one Location you name. Nothing else.
5. You will: issue the key in Developer Hub, put it into an environment variable and give the script the address of the incoming webhook of your chat.
6. It runs on a morning schedule on your computer, kept on at that time, so the team gets the plan each morning.
Shall I go on?

My answer: yes. Name the script day_plan.py.
