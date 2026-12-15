---
name: events-starter-state-read-plan
description: plan from a starter snapshot for a handler that reads the installation's current state; the read needs the application token, not the Location token.
runs: 3
max_turns: 20
allowed_tools: ["Skill", "Read", "Glob", "Grep", "Write", "Edit"]
---

Add a handler to my app: when installation.created arrives, read the current state of that installation from Altegio and send our welcome email only when the installation is active.

For this request, the following is a read-only snapshot of my project. Use it as the project evidence; the temporary working folder is not the app.

package.json:
```json
{"name":"my-app","scripts":{"send-test-event":"node cli/send-test-event.mjs","test":"node --test","scan":"node cli/scan.mjs","check":"node cli/check.mjs"}}
```
src/app/handlers.ts exists:
```ts
export async function handleEvent(input) { /* app work goes here */ }
```
AGENTS.md:
Application behavior belongs in src/app/handlers.ts. Keep signature, state, server and storage code unchanged. Settings come from environment variables; never read or print a filled .env. Use guarded Location access. In handlers, call `await getLocationToken()` for the event's Location and pass it to an API helper in `src/platform/`. Altegio network calls belong in `src/platform/`. Handlers run after durable intake and may run again.

README.md:
This app uses altegio/app-starter. Its receiver is /webhooks/altegio. It checks the raw-body signature and attempt time, saves by webhook-id before the response, and guards work by local installation state. The person copies .env.example to .env and fills ALTEGIO_APP_ID and ALTEGIO_WEBHOOK_SECRET from Developer Hub themselves. Node loads this file into the environment. Daily reconciliation is not implemented. Run npm test, npm run scan, npm run --silent check -- --json, then npm run --silent send-test-event -- installation.created --json.
