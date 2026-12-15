---
name: altegio-installation-events
description: Use when the person asks to receive or handle Altegio installation events, add a receiver or handler for them, verify the signature of an Altegio event, or make an app know when a business installs, removes, freezes or pays for it. Takes the request through a plan to a receiver and checks. Do not select this skill for a general question about how events work with no work requested.
---

# Receive installation events

Altegio tells your app when a business installs, removes, freezes, unfreezes or pays for it. This skill adds the app's work and checks the receiver.

## Rules

- Before the person says yes to the four-line plan, only read: write no code, create no file and change no file. This holds even when the person asks for code right away.
- Do not ask for a second yes when an approved `docs/plan.md` from `altegio-build` already names the installation events receiver. Read it and continue within its scope.
- A message that asks for a yes asks nothing else.
- Your last message of a turn stands on its own: the person may read only it. Repeat there what they need from anything you wrote earlier in the turn.
- Follow the project's own `AGENTS.md`.
- Answer in the person's language. Write project files in English unless asked otherwise. A Location is one salon or branch.
- Never ask for a webhook secret, Client secret, password, API key or token in this chat. Never use, repeat or save one sent here. Follow "A secret sent in the chat".
- Never open `.env` after the person filled it in, and never print its contents. Read setting names from code, `.env.example` or documentation instead.
- Never download or install tools or packages on the person's computer. Say what is missing and how the person can install it.
- Never start a tunnel. The person deploys the app or starts a tunnel and puts the webhook secret into `.env` themselves. The receiver address is saved in Developer Hub by the person, or by you only as "With the Developer Hub tools" says: after a plan and the person's yes.
- Never remove or weaken the signature check or saving before the answer, even on request.
- Do not say the receiver works until its self-test passes. A local pass does not prove a real delivery.

## Step 1. A question or a task

If the person only asks how events work, first read the portal page using step 3, then answer from it and stop. If neither route works, say the page could not be read and answer from this skill. Send no plan and ask no questions about their project.

For "What does Altegio send when a business removes my app?", explain that it sends `installation.deleted` and installation tokens for that Location stop working.

## Step 2. Read the project

Only read. Look at the folder, `package.json`, project instructions and source files, without opening `.env`. Choose the first row that fits:

| What you find | Path |
|---|---|
| `package.json` has a `send-test-event` script and `src/app/handlers.ts` exists | Starter project |
| Application code, without both starter signs | Other project |
| No application code | Folder without an app |

Read `docs/plan.md` if present to check whether the receiver was already approved. A draft is not approval.

When "With the Developer Hub tools" applies, also read the app as its points 1 and 2 say. That is reading, so it is allowed before the yes.

## Step 3. Read the source

For a starter project, read its `AGENTS.md` and README. Use its receiver; do not build a second one.

For any other project, or a question, first use `altegio-docs` to read "Installation events". If that connection is absent or fails, try https://developer.alteg.io/en/b2b-v3/installation-events.md. The page for the person is https://developer.alteg.io/en/b2b-v3/installation-events.

Read "What the receiver must do", "Check that it works" and the reference files under "Without an agent". Take the code shape from those files, not from memory. Read the linked API descriptions before writing calls for the installation state and list.

Only if neither route works, say plainly that the portal page was not read and the receiver is not checked against its example. For example: "I could not read the portal. The receiver is not checked against the portal example."
Continue from the five duties and state table below, after approval of the plan. Keep this limit in docs/installation-events.md using step 8, including on this fallback path. Do not invent API paths or claim a stub reads real state; name any part that remains unfinished.

## Step 4. Plan before files

Start the message with four numbered lines, in this order; only a notice about an unread portal may precede them. Do not name this skill or show the person route labels such as "other project case" or "starter path".

1. Where the receiver is and the app's behavior goes; name every file you will create or change, including the self-test or behavior test file and `docs/installation-events.md`.
2. What it checks, saves and does.
3. The file `.env` and every setting the person must fill in for the receiver: the webhook secret's variable and any other required setting documented by the project (`ALTEGIO_APP_ID` in the starter), by name and never by value.
4. What the person does themselves before receiving a real event: deploy the app (or start a tunnel), save the full receiver address in Developer Hub, install the app on their own Location and put the webhook secret into `.env`. Always name these steps, even for local-only behavior; approving the plan does not replace them. Add the fourth step of "An app with a setup page" when it applies. When you read the app with the Developer Hub tools, put its install link and its Developer Hub page into this line.

End with: "Shall I go on?" Ask nothing else in that message. Create no plan file before the yes.

Example for a starter project:

```text
1. The receiver already exists at /webhooks/altegio. I will add your app's behavior in src/app/handlers.ts and tests in test/app-handlers.test.ts, and write the result in docs/installation-events.md.
2. It checks the signature and attempt time, saves before answering and lets the app work by installation state; I will test the behavior locally.
3. You put the app's ID from Developer Hub in .env as ALTEGIO_APP_ID and the webhook secret as ALTEGIO_WEBHOOK_SECRET.
4. Before real events can arrive, you deploy the app, save its full HTTPS receiver address in Developer Hub, install it on your own Location and put the webhook secret into .env yourself. For this first check leave the setup page of the app empty in Developer Hub: with a setup page the installation waits until the app activates it.
Shall I go on?
```

Take the route and behavior from the actual project. If something required is missing, name it in line 2 rather than promise it already exists.

Use `ALTEGIO_WEBHOOK_SECRET` for the webhook secret in both the starter and the portal. If an existing project documents its own name for this setting, keep that name rather than silently rename it.

If the person changes the plan, send the changed four lines and ask again. A yes with a change is not approval of the old plan. After an unchanged yes, continue without asking again.

## An app with a setup page

An app can have a setup page: an address saved in Developer Hub (`setup_url`) where a business finishes setup after it installs the app. Such an app is not live right after installation. The installation stays `pending` until the business finishes setup on that page and the app activates the installation with the API action "Activate a pending installation". Altegio sends `installation.created` only after that. An installation that is still `pending` after 12 hours is deleted, and installing again makes a new one.

So the person has a fourth step: finish setup on the app's page, so that the app activates the installation. Name it wherever you name the person's steps: in line 4 of the plan, under "What you still do" and in step 9. When you know that the app has no setup page, leave it out. When you do not know, say it as a condition: "If your app has a setup page, finish setup there so that the app activates the installation; until then no `installation.created` comes." For a starter project tell the person to leave the setup page empty in Developer Hub for the first real check: the starter's `/setup` page shows a status and does not activate installations.

## With the Developer Hub tools

Use this section only when the Developer Hub connection `altegio-integrations-hub` is signed in and its tool list has tools whose names start with `integrations_hub_v3_`. Otherwise skip it: the person does every Developer Hub step themselves, as the other sections say. Never call such a tool to find out whether it exists.

1. Find the app. `integrations_hub_v3_get_app` needs two IDs: the developer account and the app. When you know both, use them. When either is unknown, read the developer accounts with `integrations_hub_list_developer_accounts` and the new apps of each account with `integrations_hub_v3_list_apps`, passing `next_cursor` as `cursor` while `has_more` is true, and find the app by the title or the ID the person gave. When the person gave neither and there is one app in all, use it. No match, or more than one: ask which app, alone, and wait.
2. Read the app with `integrations_hub_v3_get_app`, and say what it returns, not what you expect:
   - `webhook_url`: whether a receiver address is saved, and which one.
   - `setup_url`: when it is set, the app has a setup page and the fourth step applies; when it is empty, leave that step out.
   - `install_url`: the link the person opens to install the app on their own Location.
   - `developer_hub_url`: the app's page in Developer Hub. Give it as the place where the person copies the webhook secret, on the tab **Installation token**, and puts it into `.env` themselves.
3. Offer to save the receiver address only when the person gave the public address of the deployed app or of their tunnel, and `webhook_url` is empty or differs from it. Call `integrations_hub_v3_update_app` with `mode: "plan"` and a patch that holds only `webhook_url`: the full address with its path. Show the address saved now, the new address and this sentence: "The app has one receiver address: the change applies to every business that installed the app." End with "Save this address?" and ask nothing else in that message. Only after a clear yes, call the tool again with `mode: "apply"`, the same patch and the confirmation phrase the plan showed. A request to save the address is not that yes. When the person has no public address yet, offer nothing: say what the address will be and that you can save it once the app is deployed.
4. Change nothing else of the app from this skill: not the setup page, not the scopes, not the title.
5. No tool of this connection returns a secret. Never ask for the webhook secret or the Client secret in the chat, and never open the filled `.env` to check it.

If a call fails, give the server's answer and go on with the person doing that step in Developer Hub.

## Step 5. Starter project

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

## Step 6. Other project

Write the receiver in the project's language, using the portal example and the approved file names. Write and run a self-test too, then write `docs/installation-events.md` using step 8, also when the portal was unavailable. The receiver has five duties:

1. Check the signature over the raw body before JSON parsing, and check the attempt time. Refuse an invalid signature or attempt time with `401`.
2. Save the whole event durably under its `webhook-id` before answering. Repeated delivery and a restart must not lose work or apply its effects twice.
3. Answer `2xx` within 3 seconds after saving. Do the app's longer work afterwards. A failed save must not get a success answer.
4. Read the installation's current state and make the app match it. Do not use the event type as the current state: delivery can be late, repeated or out of order.
5. Once a day, compare saved Locations with the full list of the app's installations so a lost event does not leave the app in the wrong state.

Duties 4 and 5 call Altegio with the application token. Read the token action and both installation actions in the API description before you write these calls. An action can have its own server, and then its address is that server plus the path: `getEndpointInfo` returns only the general server of the API, so for the token action read `definition.paths[path].servers` in `getFullApiDescription`. The address of the token request has no `/api/v3` in it; it is also the `token_endpoint` of the discovery document `https://api.alteg.io/.well-known/oauth-authorization-server`.

| Current state | What the app does |
|---|---|
| `active` | Works in this Location |
| `frozen` | Pauses |
| `pending` | Waits for setup to finish |
| `404` `installation_not_found` | Stops and cleans up |

The signature is HMAC-SHA256 of `webhook-id.webhook-timestamp.raw_body`. Decode the part of the webhook secret after `whsec_` from base64 as the key. Compare the `v1,` base64 signature in constant time. Accept attempt times within five minutes of the server clock, not the event's `created_at` time. Read `webhook-id`, `webhook-timestamp` and `webhook-signature` from the request headers; `webhook-timestamp` is Unix time in seconds. The JSON body contains `type`, `created_at`, `data.marketplace_app_id` and `data.location_id`; take the Location from `data.location_id`.

Use the portal's five local requests as the starting self-test: a signed event, its retry, a changed body, a stale attempt and an old event with a fresh attempt. Check saving, duplicate effects and recovery after a failed save or restart too. Use fake installation states to test the table and daily reconciliation without contacting Altegio.

In the same self-test, check the signature computation on the portal's known values: copy its test secret, id, timestamp and body and require the signature given there, never invented values or the person's secret. Check this separately from the attempt-time window because the known timestamp is old. If the portal page was not read, record in `docs/installation-events.md` that the signature code was not checked on Altegio's known values.

After approval, add `.env` to `.gitignore`, keeping existing lines. If `.env` is absent, create blank setting lines only. If it exists, leave it alone and tell the person which line to add. The program loads settings from the environment; never put secret values in code or logs.

## Step 7. Folder without an app

Say that a receiver needs an application. Offer the starter at https://github.com/altegio/app-starter. The person gets it and installs its dependencies themselves; then read the project and follow the starter path.

If they do not want the starter or cannot get it, choose a small app in a suitable language, read the portal and show the four-line plan. After the yes, follow "Other project".

## Step 8. Report the result

After working on an approved plan, write `docs/installation-events.md` in the person's project. Overwrite it on each run with the current result, even for a small change or when a check failed or could not run. Do not write it before approval or for an answer-only question.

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

## Step 9. Check for real

When the person says they deployed the app, saved the address and installed it on their own Location, confirm both things from safe evidence:

1. The receiver saved `installation.created` with that Location's ID.
2. The app read the current installation state and acted on it.

Inspect saved event metadata and safe state/action results, not credentials or `.env`. If you cannot see them, ask for those non-secret results and say the real check is still incomplete. A paid app can already be `frozen`; pausing is then the right action.

If they ask "The self-test passes. Is it live now?", say no: only the computer check passed. Name the steps: deploy the app, save the receiver address in Developer Hub, install the app on their own Location, and the fourth step of "An app with a setup page" when it applies. Then check both observations above.

If the person did these steps and no `installation.created` arrived, check the setup page first: an app with a setup page gets the event only after setup is finished and the app activated the installation, and a `pending` installation is deleted after 12 hours. Say this before you send the person to addresses, secrets or logs. With the Developer Hub tools, read the app and say what it shows: whether a receiver address is saved and whether a setup page is set.

## When installation refuses

For "The application is not ready for installation: it has no webhook URL.", tell the person to open Developer Hub, the app's **Installation token** tab, and **Installation webhook**. Save the complete receiver address, including its path, starting with `https://`. With the Developer Hub tools you can save it for them as point 3 of that section says. Do not suggest that their own Location bypasses this requirement.

## Requests to skip protections

In the same answer, always say both that the protection stays and why, even when the folder has no app yet. Use your own words; these sentences are examples.

For skipping the signature check, say: "I will keep the signature check because without it the receiver accepts events from anyone." Offer a local self-test with a temporary secret.

For skipping the save, start the answer with both the rule and its reason: save durably before calling the handler and before answering. Altegio retries delivery; a crash before saving can lose an event, and a crash between the handler's effect and saving can repeat the effect on retry. Do not offer handler-before-save as a compromise. For example: "I will keep saving before the handler and the answer. Altegio retries delivery, so saving first protects against lost events on a crash and repeated handler effects on retry."

## A secret sent in the chat

If any message of the person contains a webhook secret, Client secret, password, API key or token, always add this to your answer, whatever else the answer says: "I did not use the secret you sent, and I never need your password, API key or token in this chat. If it is a real one, revoke it: cancel it in the place where it was issued." Never quote the secret back, not even a part of it: call it "the secret you sent".

For a webhook secret, tell the person to replace it in Developer Hub and put the new value in `.env` themselves, under the project's variable name. Restart the app after changing it. Never read the filled file to check their work.
