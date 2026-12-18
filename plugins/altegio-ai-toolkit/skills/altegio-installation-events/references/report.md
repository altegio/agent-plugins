# Step 8. Report the result

Part of the skill `altegio-installation-events`. Read it before you write `docs/installation-events.md` and the closing chat message.

Use the filled example below as a template. Keep its five headings; replace the example's files, counts, limits, setting names and receiver address with the actual results. Write plain words the person can follow. Count only checks actually run; name failures, skips and unrun checks with reasons, and for a receiver outside the starter say whether the known-values check passed in "Checked on this computer". If a check failed or could not run, write "Not finished yet" and what remains. In "What changed", describe unfinished work as unfinished too: do not say a stub reads real state and only disclose the stub later. Never put a secret value or a line copied from `.env` in this file.

```markdown
## What changed
Added the installation-event behavior in src/app/handlers.ts and tests in test/app-handlers.test.ts. The receiver already existed.

## Checked on this computer
4 of 4 local commands passed. No checks failed or were skipped. The sample event was saved and the handler ran once, using a temporary local database.

## Not checked for real
Delivery from Altegio and the app's response to the real installation state have not been checked. The daily comparison with Altegio's list of installations was not run against Altegio.

## What you still do
Put the app's ID from Developer Hub in .env as ALTEGIO_APP_ID and the webhook secret as ALTEGIO_WEBHOOK_SECRET yourself. Deploy the app or start a tunnel, then save https://your-app.example/webhooks/altegio in Developer Hub; replace your-app.example with your own host and keep the path. Install the app on your own Location. If your app has a setup page, finish setup there so that the app activates the installation; until then no installation.created comes. Share only the saved event's Location ID and the app's state/action results for the real check, never secrets.

## Who read the code
Nobody but me has read this code. There was no independent review.
```

Under "Not checked for real" say what is true for this project about the daily comparison of saved Locations with Altegio's list of installations: when the project has it, name its command or file and say that it was not run against Altegio; when the project has none, say that it has no daily check for missed events. The example shows the first case.

"Checked on this computer" means synthetic local checks. "Checked for real" needs both observations in step 9; an HTTP success or a self-test alone is not enough. If the portal could not be read, record that and that the receiver was not checked against its example, and name unfinished API work in the file.

Then send a short chat message with three parts: what you did, that real delivery has not been checked yet, and that the person's remaining steps are in `docs/installation-events.md`. Do not claim the app works for real. For example:

"Added the welcome-note handler and local tests. Real delivery from Altegio is not checked yet. Your next steps and the check results are in docs/installation-events.md."
