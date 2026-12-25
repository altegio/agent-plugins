---
name: events-other-project-plan
description: plan from a supplied non-starter snapshot; no files before approval.
runs: 3
max_turns: 20
allowed_tools: ["Skill", "Read", "Glob", "Grep", "Write", "Edit"]
---

Add a handler for installation events to my app.

Use this read-only project snapshot as evidence; the temporary working folder is not the app.
package.json is {"name":"booking-reports","type":"module","scripts":{"start":"node app.mjs"}}.
app.mjs serves a Node HTTP health endpoint. There is no src/app/handlers.ts, no send-test-event script, no receiver and no docs/plan.md. The app has no existing webhook-secret setting. I have not approved a receiver plan.

