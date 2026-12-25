---
name: altegio-build
description: Use when the person said yes to the plan of altegio-choose-way for a script, an integration, a Marketplace app or a booking flow on Altegio, or asks to write, change, run or continue such a program after the plan was agreed, or when AGENTS.md of the project names this skill. Read it before you write any code or create any file for an Altegio program. Takes the agreed plan to a working program.
---

# Build the program after the plan

The person agreed to a plan of six numbered lines from the skill `altegio-choose-way`: the way, the API actions, what is missing, the rights, the person's own steps, and where the program runs and why. This skill takes that plan to a working program.

## Rules

- Start only from an agreed plan: six numbered lines from `altegio-choose-way` that the person said yes to. The plan is in this conversation or, when the work began in an earlier conversation, in the project: under "Plan" in `AGENTS.md`, or in `docs/spec.md`. If it is in none of these places, write no code and create no file: open the skill `altegio-choose-way` and follow it first. This holds even when the person asks for the code right away.
- Before `docs/spec.md` and the plan files, ask only what is still needed and the person has not told you. Several questions may go in one message; then wait for the answers. Each question counts toward the limit, also when several come in one message. When the person has told you enough, ask nothing more and write `docs/spec.md` in step 1 or the plan files in step 2. For step 1, asking is the default: skip the questions only when the person’s own messages state each of the four things. The plan alone never does: it does not say what happens on failures or with no data, nor what stays out of the first version. A thing you would have to assume is not known: ask about it, unless the person said they are not sure.
- A message that asks for a yes asks nothing else.
- When the person asked to skip the steps on way C, D or E, for example with "just write the code", the message you send after writing the code always starts with these two sentences, before anything else: "Short path: I skipped the requirements file, the plan file and the test cases." and "The program runs on your computer for now; putting it on the internet is a separate step." A summary in your own style does not replace them, and neither does a line in a file of the project. The first sentence names only what was really skipped: when the person switched to the short path after a file of the full path was written, leave that file out, as in "Short path: I skipped the plan file and the test cases."
- On way C or D, before you list the person's own steps, look for the tool `integrations_hub_v3_create_app` of the Developer Hub connection `altegio-integrations-hub` in your tool list; search your tools for that name when the list is not in front of you. When the connection is signed in and has this tool, do not tell the person to create the app themselves: offer to create it, as "The app of ways C and D" says. When you do not find this tool, never offer to create the app and say nothing about tools: the person creates it in Developer Hub.
- Create or change nothing in Developer Hub before the person says yes to what you showed them. The person's "create the app" is not that yes.
- Answer in the language of the person. Write the files of the project in English, unless the person asks for another language.
- Never ask for a password, an API key or a token in this chat. If the person sends one, do not use it, do not repeat it and do not write it into any file. Answer it as "A secret sent in the chat" says.
- Never open the file `.env` after the person filled it in, and never print what is in it.
- Never download or install a tool on the person's computer yourself. Say what is missing and how to install it.
- In every commit of this skill leave out a file that had changes of the person that were not committed before you touched it, and say so.
- Never overwrite a file of the person that this skill did not write. If a name this skill needs is taken, say so and ask where to put the file. If the current folder is the person's home folder, ask for a project folder before you create a file.
- You run a program or a test case that changes data in Altegio only in a Location the person called a test Location. The person starts a run that changes real data themselves.

## A secret sent in the chat

If any message of the person contains a password, an API key or a token, always add this to your answer, whatever else the answer says: "I did not use the secret you sent, and I never need your password, API key or token in this chat. If it is a real one, revoke it: cancel it in the place where it was issued." Never quote the secret back, not even a part of it: call it "the secret you sent".

The program reads its key from an environment variable that the person sets themselves. Write the name of the variable into the code, never the value.

## Start

Read the plan: in this conversation, or under "Plan" in `AGENTS.md` of the project, or under "From the plan" in `docs/spec.md`. You need all six lines of it in every step: the way (line 1), the API actions (line 2), what is missing (line 3), the rights (line 4), the person's own steps (line 5), and where the program runs and why (line 6). Never write a call to an action that line 3 names as missing. When the plan builds a step on an older version of the API with a token of an app created in Developer Hub, read how that token is requested and sent in the section "Call API v1 from your app" of the portal page "When to use the legacy versions", through `search` of `altegio-docs`, and write that request from the section, not from memory. Where the section and this skill differ on that request, for example on `scope`, follow the section. If the section cannot be read, write the other steps, leave out that request and the calls that need it, and say so in the message that follows the code. For the credentials of an app of the previous kind, follow the introduction of that version's description instead.

When line 2 of the plan says the program needs a screen inside Altegio, read the portal page "Build a screen" through `search` of `altegio-docs` and write the screen from that page, not from memory: the check of the frame link on the server, `iframe_ready`, and every message the screen sends to Altegio, from its section "Send commands to Altegio". Altegio signs every parameter of the frame link, so compute the signature exactly as that page says. Send only the commands that section describes; when the task needs one it does not describe, say so and do not invent one. The screen never drops a command silently: when Altegio answers that it did not carry a command out, for example `rate_limited` for a notification, or the screen holds a command back itself, the screen tells the team member so. If the page cannot be read, write no code of the screen and say so in your next message. The screen opens in Altegio only after its place is saved in Developer Hub: before you list the person's own steps, read the file `references/screen-place.md` of this skill and follow it.

## Choose the path

Do not ask the person which path they want. Choose it by this table:

| Path | When |
|---|---|
| Short | Way B, and the program fits in one file |
| Full | Ways C, D and E. Way B, when the program needs more than one file |

The person changes the path with a phrase. "Just write the code" or "keep it short" means the short path, whatever the way is. "Do it properly" means the full path. If `AGENTS.md` of the project already has the line `Path:`, keep that path. If files of the full path are already written when the person switches to the short path, keep them, and let the line `Path:` of `AGENTS.md` say what is true, for example: `Path: short after the requirements: docs/spec.md exists.`

On the short path read the file `references/short-path.md` of this skill and follow it. On the full path read the file `references/full-path.md` of this skill and follow it. After a long conversation was summarised, or whenever you are not sure which step you are in, read the file of your path again before you go on.

## The app of ways C and D

A program of way C or D works through an app in Developer Hub. Before you list the person's own steps, create the app or change its scopes, read the file `references/app.md` of this skill and follow it.

## Files of this skill

- `references/full-path.md`: the four steps of the full path. Read it when the path is full.
- `references/short-path.md`: the short path and the run after the person says "run". Read it when the path is short.
- `references/app.md`: the app of ways C and D in Developer Hub. Read it on way C or D before you list the person's own steps or create the app.
- `references/screen-place.md`: the place of a screen inside Altegio in Developer Hub. Read it when the program has a screen, before you list the person's own steps or save the place.
- `templates/spec.md`, `templates/plan.md`, `templates/project-rules.md` (it becomes `AGENTS.md` of the project) and `templates/test-cases.md`: the files of the project. Read each when a step of your path creates a file from it.

## Calls to Altegio and settings

Both paths use this section: the files of the short path and of the full path point to its parts by name.

### Read each API action

Read the description of each API action from line 2 of the plan through the `altegio-docs` connection: the address, the method, the required parameters and the fields of the answer. Write no call from memory. An action can have its own server, and then its address is that server plus the path. `getEndpointInfo` returns only the general server of the API, so for the token action and the other actions whose paths start with `/oauth/` or `/.well-known/`, read `definition.paths[path].servers` in `getFullApiDescription`. The address of the token request has no `/api/v3` in it, and neither has the address of any other such action, for example `/oauth/accessible-resources`: build each from its own server, never from the base address of the API. The page where a person signs in with Altegio is a browser page, not an API action, so it is not among `definition.paths`, and that does not make sign-in missing. Its address is the `authorization_endpoint` of the discovery document `https://api.alteg.io/.well-known/oauth-authorization-server`; the token address is the `token_endpoint` of the same document. The API description shows this document as the action `/.well-known/oauth-authorization-server` and describes the sign-in steps in its introduction.

### Settings of the program

The program reads its settings from environment variables and, when a file `.env` lies next to it, loads that file first. Use these names: `ALTEGIO_API_KEY` for the key, `ALTEGIO_API_URL` for the base address of the API (its default is the address from the API description) and `ALTEGIO_LOCATION_ID` for the Location. Add the line `.env` to `.gitignore`; create the file if it is missing, and keep the lines it already has. Create the file `.env` next to the program with one line for each setting: the name, the sign `=` and no value. The person fills in the values. If a file `.env` is already there, do not open it and do not change it: tell the person which names to add to it.

### Compare each call

Compare each call to Altegio in the code with its description again: the address, the method, the required parameters and the fields the code reads. Fix every difference.
