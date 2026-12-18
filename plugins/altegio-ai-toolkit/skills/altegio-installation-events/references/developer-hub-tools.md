# With the Developer Hub tools

Part of the skill `altegio-installation-events`. Read it when "With the Developer Hub tools" in `SKILL.md` of this skill applies, before you read or change the app with those tools.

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
