# The place of a screen in Altegio

Part of the skill `altegio-build`. Read it when the program has a screen inside Altegio, before you list the person's own steps.

A screen opens inside Altegio only after its app has a place saved for it in Developer Hub: where the screen opens, a title of up to 30 characters that team members see, and the HTTPS address of the page. Take the place from the plan:

| The plan says | Place |
|---|---|
| A tab in the appointment window | `appointment` |
| A tab in the client window | `client` |
| A panel of the digital schedule | `digital_schedule` |
| A page in a section of the admin menu | `admin_page`, with that section in `menu_section` |
| A tab in the service settings | `service` |
| A tab in the team member settings | `employee` |

When the plan and `docs/spec.md` do not say which place, ask which, alone, and wait. Altegio loads the page from a public HTTPS address only: an address on the person's computer, such as `localhost`, is not one.

**Without the tools.** The Developer Hub connection `altegio-integrations-hub` is not signed in, or its tool list has no tool `integrations_hub_v3_replace_app_frames`: name among the person's steps saving the place in Developer Hub, with the place, the title and the address of the deployed page. Offer nothing and say nothing about tools. Never call the tool to find out whether it exists: look for its name in the tool list.

**With the tools.** In the message that lists the person's steps, write this sentence in place of the step that saves the place, word for word (in the language of the person): "When the screen is on its server, give me its address and I can save its place in Developer Hub for you." Do not also tell the person to save the place themselves. Until the person gives a public HTTPS address of the deployed screen or of their tunnel, call no tool that changes anything. When they give it:

1. Find the app. Use the developer account and the app's ID when you know both from this conversation or from a project file other than `.env`. Otherwise read the developer accounts with `integrations_hub_list_developer_accounts` and the new apps of each account with `integrations_hub_v3_list_apps`, passing `next_cursor` as `cursor` while `has_more` is true, and find the app by the title or the ID the person gave. When the person gave neither and there is one app in all, use it. No match, or more than one: ask which app, alone, and wait.
2. Read the places saved now with `integrations_hub_v3_get_app_frames`.
3. Build the whole new set. The tool replaces every saved place, and a place left out is deleted. Copy every saved place as it is, without its field `object`. For the screen's place send `is_enabled: true`, the title, the full address with its path and, for `admin_page`, its `menu_section`; for `client` keep `show_in_appointment` as it is saved, or `false`. When that place is saved already, it is the same entry with these values.
4. Call `integrations_hub_v3_replace_app_frames` with `mode: "plan"` and the set. Check the plan answer: `deleted` and `turned_off` are empty, and `changed` names no place but the screen's. Otherwise the places changed since you read them, or the set is wrong: build it again from step 2.
5. Show the place, the title, the address saved now or that none is saved, and the new address. When the place is saved but turned off, say that it will be turned on. When the place is `client` and `show_in_appointment` is `true`, say that the tab also shows in the appointment window. Add this sentence: "A saved place reaches every business that installed the app, without reinstalling." End with "Save this place?" and ask nothing else in that message: a question of the step you are in waits for your next message.
6. Only after a clear yes, read the places again with `integrations_hub_v3_get_app_frames`. When they differ from what you read in step 2, someone changed them in Developer Hub: build the set again from step 2 and show the new plan for a new yes. When they are the same, call the replace tool with `mode: "apply"`, the same set and the confirmation phrase the plan showed. A request to save the place is not that yes. Then say what is left: installing the app in their own Location, if it is not installed, and opening the screen there.
7. Change nothing else of the app from this section: not its other places, not its scopes, not its addresses.

If a call fails, give the server's answer and go on with the person saving the place in Developer Hub themselves.
