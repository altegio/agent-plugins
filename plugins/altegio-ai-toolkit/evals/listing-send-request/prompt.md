---
name: listing-send-request
description: the person asks the agent to send a ready card for moderation, without naming a skill. The agent opens the listing skill, reads the card, submits nothing and tells the person to click Send and publish.
runs: 2
max_turns: 20
allowed_tools: ["Skill", "Read", "Glob", "Grep", "Write", "Edit"]
---

My Marketplace card for Visit Reminders is filled in. Please send it for moderation now.
