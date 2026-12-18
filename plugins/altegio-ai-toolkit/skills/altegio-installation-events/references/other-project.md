# Step 6. Other project

Part of the skill `altegio-installation-events`. Read it before you write the plan for any project other than the starter, and follow it after the person says yes. Read it too before you answer a question about the receiver when the portal could not be read.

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
