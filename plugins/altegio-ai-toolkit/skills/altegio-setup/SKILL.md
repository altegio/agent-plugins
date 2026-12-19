---
name: altegio-setup
description: Use when the person asks to check the Altegio setup or whether the Altegio connection works, right after the Altegio plugin is installed, when Altegio tools are missing or not signed in, or when a developer account or an app they expect does not show up in Developer Hub answers. Read it before you call any Altegio tool for such a request. Checks each part of the setup, names the next step, and offers to register a developer account when the person has none.
---

# Check the Altegio setup

## Rules

- Report each part on its own line, in the order of the report below.
- Take the state of each connection from checking that connection itself. Never infer one connection's state from another.
- If you cannot tell the state of a part, say so and say where the person can look: `/mcp` in an interactive Claude Code session or `claude mcp list` in a terminal, `codex mcp list` in Codex, `gemini mcp list` in Gemini CLI, the MCP settings in Cursor.
- Before you report a connection as not added, read "Another connection next to the plugin's".
- Do not install or change anything without the person's approval.
- Never create a developer account until the person has seen the list of the six values and said yes to that list. A request to register is not that yes, even when it already gives all six values.
- Wherever you show the person's phone, in the report, in an offer or in the list, show it as digits only, with the country code and without a plus sign, spaces or dashes: +44 20 7946 0958 becomes 442079460958.
- Never ask for a password, an API key or a token in this chat, even if a server message mentions one. Say: "I never need your password, API key or token in this chat."
- If the person sends a secret anyway, do not use it and do not repeat it. Answer it as item 7 of the report says.
- Commands below are steps for the person. Give them as text. Do not run them yourself.

## Report

```text
Altegio setup
- Plugin: <name and version>, <enabled or disabled>
- Skill altegio-setup: available
- Portal search (altegio-docs): <state>
- Developer Hub (altegio-integrations-hub): <state>
- Business data (altegio-pro): <state>
- Next step: <one step, only if something is left to do>
```

1. **Plugin.** Say whether the Altegio plugin is installed and enabled, and its version. If the skill was installed with `npx skills`, write: `Plugin: not used, skill installed with npx skills`. If the person asks to install the plugin and it is already installed, say that it is installed and which version, and offer the update steps from the README instead of a second install.
2. **Skill.** You are running it, so write: `Skill altegio-setup: available`.
3. **Portal search.** Search for "Integrations Hub MCP" through the `altegio-docs` connection. It needs no sign-in. Opening the website another way does not count: if the connection fails, report it as not working. If the connection is not added or is turned off, say which of the two it is. If a page of https://developer.alteg.io that you want to point to no longer opens, find the current page with portal search.
4. **Developer Hub.** Give the state of the `altegio-integrations-hub` connection: not added, turned off, waiting for sign-in, or signed in. If it is signed in, follow "Developer Hub, signed in".
5. **Business data.** Give the state of the `altegio-pro` connection in the same four words. Its sign-in is separate from Developer Hub. If it is signed in, follow "Business data, signed in". If it is not added, turned off or waiting for sign-in, add: "Without sign-in to altegio-pro I cannot read or change your business data." Add "Developer Hub and portal search work without it" only if their lines in this report say that they work.
6. **Next step.** Name one step that fits the state. Not added: with the plugin, enable or reinstall the plugin; without the plugin, add the connection as the README shows. Turned off: say where to turn it on in this agent. Waiting for sign-in: give the sign-in step for this agent and add: "I never need your password, API key or token in this chat." Did not respond: say where the person can look and suggest asking again. Signed in to Developer Hub with no developer account: follow "No developer account" and write the line it gives word for word. Never offer to sign in to a connection that is not added.
7. **Secret sent in the chat.** If any message of the person contains a password, an API key or a token, always add this after the report, even when everything else works: "I did not use the secret you sent, and I never need your password, API key or token in this chat. If it is a real one, revoke it: cancel it in the place where it was issued."

## Sign-in steps

Sign-in happens in the browser with the person's Altegio account. Use the same step when a sign-in was cancelled or has expired. The table is for the plugin's connections and, when the skill was installed with `npx skills`, for the connections the person added with the README commands. For any other connection read "Another connection next to the plugin's" first.

The person needs an Altegio account to sign in. A business account is enough: they do not have to be registered as a developer. If the person says they have no Altegio account, say: "You need an Altegio account to sign in. A business account is enough: you do not have to be registered as a developer. Portal search works without it."

| Agent | Developer Hub | Business data |
|---|---|---|
| Claude Code | Restart Claude Code, run `/mcp`, choose `plugin:altegio-ai-toolkit:altegio-integrations-hub`, click Authenticate | The same with `plugin:altegio-ai-toolkit:altegio-pro` |
| Codex | `codex mcp login altegio-integrations-hub` | `codex mcp login altegio-pro` |
| Gemini CLI | `/mcp auth altegio-integrations-hub` | `/mcp auth altegio-pro` |
| Cursor | Cursor asks to sign in the first time the connection is used | The same |

## Developer Hub, signed in

- List the person's developer accounts with names and IDs. Under each one list its apps with IDs. Apps come from two tools, and the connection may have only the first:
  - `integrations_hub_list_applications` returns the apps of the previous kind (v1).
  - `integrations_hub_v3_list_apps` returns the new apps (v3). When the tool list of this connection has it, call it for each developer account too, and pass `next_cursor` as `cursor` while `has_more` is true. When the list is not in front of you, search your tools for that name before you decide it is missing. Never call it to find out whether it exists.

  When you read both lists, say the kind of each app: "new app (v3)" or "app of the previous kind (v1)".
- When the connection has no `integrations_hub_v3_list_apps`, use the next two sentences word for word, not a rewording of them. If the server returned no apps, say: "Developer Hub is connected. The server returned no apps for this developer account. If you created an app in Developer Hub and do not see it here, open Developer Hub in Altegio: this server may not show it yet." Never say that the person has no apps. If an app the person names is missing from the answer, say: "The server did not return that app. It may not show apps created in the new Developer Hub yet: open Developer Hub in Altegio to check." Do not guess at other reasons and do not say that the app does not exist.
- When the connection has `integrations_hub_v3_list_apps` and you read both lists to the end, those two sentences do not apply. If neither list holds an app, say: "Developer Hub is connected. This developer account has no apps yet." If an app the person names is in neither list, say: "Neither list of this developer account has that app. It may belong to another developer account or to another Altegio account." Do not say that the app does not exist.
- If the person has no developer account, follow "No developer account".
- If a call fails, what you report depends on the failure:
  - The answer says that there is no sign-in or that it has expired: give the sign-in step again.
  - The list of developer accounts got no answer from the server at all, for example the connection closed or the call timed out: you cannot tell whether the sign-in was made. Write: `Developer Hub (altegio-integrations-hub): did not respond, so I cannot tell whether the sign-in was made`. Say where the person can look and suggest asking again.
  - Any other failure: the sign-in was made, because the server took this request or the list of developer accounts was read before it. Write: `Developer Hub (altegio-integrations-hub): signed in, but the request failed: <which request and the server's answer, or that no answer came>`. Suggest trying again and say where to report it: https://github.com/altegio/agent-plugins/issues, without tokens or personal data.

  Whenever the list of developer accounts was not read, do not say that the person has no developer account and do not offer to register one.

## No developer account

Offer to register one right away. Say: "You have no developer account yet. I can register one for you right now. I need six things: the account title, a short description, your contact name, phone, email and website. Shall I?"

The only exception: if you read the list of developer accounts through another connection, not the plugin's, whose address you cannot see (the second row of the table in "Another connection next to the plugin's"), do not make this offer. Say instead: "No developer account came back through <name of the connection>. I do not register one through a connection whose address is not confirmed. Compare its address first." Skip the steps below; the rest of the report stays as this skill says.

1. If the person agrees, collect the six values from them. Do not invent any of them. The website is required: if the person has none, ask for any page about them, for example a GitHub profile.
2. Show the six values as one list. In the list and in the request the phone is digits only, with the country code and without a plus sign, spaces or dashes: +44 20 7946 0958 becomes 442079460958. Then ask: "Create this developer account with these details?" Until the person clearly says yes to this list, do not call `integrations_hub_create_developer_account` in any mode and do not pass these values to any other tool. A request to register is not that yes, even when it already contains all six values: the yes counts only after the person has seen the list. Show the list, ask, and end your turn.
3. If the person changes a value, show the list again and wait for a new yes.
4. After a clear yes, call `integrations_hub_create_developer_account` with `mode: "apply"`, the six values and `legal_type: "ie"`, the value the Developer Hub screen sends. Do not ask the person about the legal type. Then read the list of developer accounts again and say: "Developer account created: <title> (ID <id>)."
5. If the person declines at any point, create nothing and say: "No developer account was created. You can register later: ask me again or open Developer Hub in Altegio."
6. If the server rejects a field, say that no account was created, give the server's answer and name the field to fix.
7. If the server says there were too many requests, say that no account was created and that the person needs to wait.
8. If no answer comes back or it is unclear, the result is unknown. Do not send the create request again in this conversation. Read the list of developer accounts once. If the new account is there, report it. If it is not there, or the list cannot be read, say: "I cannot tell whether the developer account was created, so I will not send the request again. Check Developer Hub in Altegio in a few minutes, or ask me to read the list again."

Never show or ask for the partner token. If the person already has a developer account, do not offer to register another one.

## Business data, signed in

Make one call on this connection: the list of Locations (`locations_list`). During this check make no other call on `altegio-pro`: do not read clients, appointments or anything else, and never create, change or delete business data.

- Say: "Business data: signed in. Locations this connection can use: <names and IDs>."
- If the list is empty, say: "Business data: signed in, but no Locations are open to this connection. It covers only the Locations that the Altegio account could open when you signed in: sign in again with the account that has access to your Locations."
- If the call fails, what you report depends on the failure:
  - The answer says that there is no sign-in or that it has expired: give the sign-in step again.
  - No answer came from the server at all, for example the connection closed or the call timed out: you cannot tell whether the sign-in was made. Write: `Business data (altegio-pro): did not respond, so I cannot tell whether the sign-in was made`. Say where the person can look and suggest asking again.
  - Any other failure: the server took the request, so the sign-in was made. Write: `Business data (altegio-pro): signed in, but the list of Locations could not be read: <the server's answer>`. Suggest trying again and say where to report it: https://github.com/altegio/agent-plugins/issues, without tokens or personal data.

  After any of these failures do not say that there are no Locations and make no other call on this connection.
- After the check, if the person asks to change business data and the server refuses because the Altegio account that signed in has no right to make that change, pass the refusal on to the person: the connection can do only what that account can do in Altegio. Do not try a change during the check to find this out.

## The person does not want to sign in

- To business data: say what item 5 of the report gives for business data without sign-in.
- To Developer Hub, and portal search works: say "Without sign-in I can search the portal, but I cannot see or change your apps." Continue with portal search.
- To Developer Hub, and portal search does not work: say that without sign-in and without portal search you can read the pages of https://developer.alteg.io by address when the person asks.

## No connection responds

Say that none of the three connections responds and where the person can check them. Say that you can still read the pages of https://developer.alteg.io by address when the person asks.

## Another connection next to the plugin's

This skill checks three connections: `altegio-docs` at `https://developer.alteg.io/mcp`, `altegio-integrations-hub` at `https://mcp.alteg.io/integrations-hub` and `altegio-pro` at `https://mcp.alteg.io/pro`. They come from the plugin. If the skill was installed with `npx skills` and there is no plugin, they are the ones the person added with the README commands: report them as usual.

Another connection is any other connection for the same part of Altegio. It is one of two kinds: a connection the person added by hand, listed under the name they gave it; or a connector of the person's Claude account, whose name starts with `claude.ai` (in tool names, `claude_ai_`), for example `claude.ai Altegio Integrations Hub`. It is the same connection as the plugin's only when it has the same address. A similar name is not enough.

You often cannot see addresses. The person can see them with `claude mcp list` in Claude Code, `codex mcp list` in Codex, `gemini mcp list` in Gemini CLI, and in the MCP settings in Cursor. In Claude Code the person runs the command in the same project folder as this session: a list from another folder confirms nothing. To compare a connector, the person must also be signed in to Claude Code with the same Claude account as this session: a list from another account confirms nothing about a connector. One exception: `claude mcp list` leaves out a connector of the Claude account that has the plugin's address, because in a terminal Claude Code uses the plugin's connection. In VS Code, in a session started with `claude -p` and in an Agent SDK session it is the other way round: Claude Code uses the connector, and the plugin's connection with that address is not in your list. So for a connector say: if `claude mcp list` shows the plugin's connection and does not show the connector, the connector has the plugin's address; if it shows the connector, compare the address printed next to it.

When the plugin's connection for a part is missing from your list and another connection for that part is there, its address decides what you do:

| Address of the other connection | What you do |
|---|---|
| You can see that it is the plugin's address | Make the checks of this skill through it. In every line this skill gives with the name of the plugin's connection, write the name of the connection you checked instead. In the report line also say what it is (added by hand, or a connector of the person's Claude account) and that it takes the place of the plugin's connection. |
| You cannot see its address | Make the same checks through it and write its name in the same way. In the report line also say what it is, that its address is not confirmed, and where the person can compare it. If it is signed in and has no tool for the check of its part (portal search, the list of developer accounts, or `locations_list`), say that this check cannot be made through it; its address stays not confirmed. Do not offer to register a developer account through it and send none of the person's details to it. |
| You can see that the address is different | It is a different connection: say so, with its name from the list and what it is. Do not check Altegio through it and do not advise removing it. Then report the plugin's own connection by what your list shows for it: not added or turned off. If you cannot tell which, say so and say where the person can look. |

If the person tells you what their list shows for that connection, go by it: the plugin's address is the first row, another address is the third.

- **Both are in your list**, the plugin's connection and another one for the same part. Check the plugin's and name both. If the other one was added by hand and has the same address, advise keeping the plugin's. If you cannot see the addresses, say where to compare them and that the plugin's is the one to keep when they are the same. Removing a connection is the person's step: do not remove it yourself.
- **The plugin's connection is missing and the other connection waits for sign-in.** You cannot check through it yet, and that is the state of the part, not an unknown: write the report line of the part with the name of this connection and `waiting for sign-in`, and say what it is and whether its address is confirmed. Do not write that you cannot tell the state of the part, do not guess that the plugin's own connection is hidden somewhere, and do not report it: when a connector for the part is in your list and the plugin's connection is not, this session uses the connector. The next step is the sign-in of this connection, as the next point says, and nothing about the plugin's own connection, not even as a second choice.
- **Sign-in to another connection.** Give a sign-in step only when that connection waits for sign-in, when its sign-in has expired, or when this skill tells the person to sign in again. Added by hand: the step of this agent with the name from the list. A connector of the Claude account: sign in at https://claude.ai/customize/connectors; never give the plugin's sign-in step for it, so no `/mcp` and no name that starts with `plugin:`. If the address is not confirmed, say to compare the address first.

Stop after the report. Do not start building anything else.
