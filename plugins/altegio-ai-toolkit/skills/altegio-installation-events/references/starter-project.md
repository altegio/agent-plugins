# Step 5. Starter project

Part of the skill `altegio-installation-events`. Read it before you write the plan for a starter project, and follow it after the person says yes.

Change only `src/app/handlers.ts`, tests for that behavior and `docs/installation-events.md` (step 8); if the behavior needs an Altegio API call, you may also add a helper in `src/platform/` and its test, naming both files in line 1 of the plan. Never change `src/signatures.ts`, `src/state.ts`, `src/server.ts` or `src/store/`. Do not rewrite intake, signature verification, state or storage.

Follow `AGENTS.md` for Location access, tokens and API helpers. For a call that reads or changes business data of the event's Location, use `await getLocationToken()` and pass it to the helper in `src/platform/`, with injected transports in tests. A call about the installation itself, its current state or the list of the app's installations, takes the application token, never a Location token: use the helper that the project's `AGENTS.md` or README names for it. If the project has no such helper, either add one in `src/platform/` that gets the application token as the API description says, and name its file in line 1 of the plan, or say in line 2 that the state read is not done and report that gap. Never read the state with a Location token. Do not rewrite `src/platform/token.ts`. Handlers can run again: use `webhookId` for effects that must not happen twice. Do not infer permission to work from the event type alone.

Run these four commands in this order:

```sh
npm test
npm run scan
npm run --silent check -- --json
npm run --silent send-test-event -- installation.created --json
```

Use temporary synthetic settings and a separate local test database as the project describes. Start its local server if the sample command needs it. Never send samples to a real installation database or to Altegio.

If tools or dependencies are missing, do not install them. Report the affected checks as not run. Fix failures in your changes before claiming a pass; do not change protected files to make checks pass.

Read the results, including failed and skipped checks. Do not copy a count from this skill or from the portal. The starter has its own checks and samples.

If the starter lacks a current-state API read or daily reconciliation, report that gap. Do not claim its local state covers lost events and do not rewrite its protected files to close the gap.
