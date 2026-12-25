# Altegio AI Toolkit

A plugin for coding agents that connects your agent to Altegio.

## What it installs

- **`altegio-docs`**: portal search, `https://developer.alteg.io/mcp`. No sign-in.
- **`altegio-integrations-hub`**: Developer Hub, `https://mcp.alteg.io/integrations-hub`. Your developer account and your apps. Sign-in in the browser.
- **`altegio-pro`**: your business data, `https://mcp.alteg.io/pro`. Appointments, clients, services and schedules; reads and changes. A separate sign-in in the browser: the connection gets the rights of your Altegio account in every Location (a branch of your business in Altegio) that account can open.
- **Skill `altegio-setup`**: checks each part of the setup and names the next step. Ask: "Check my Altegio setup".
- **Skill `altegio-choose-way`**: starts when you want to build something on Altegio. It asks up to five questions, chooses one of five ways and shows a plan of six lines before any code, including where the program runs and why. It checks action statuses through the documentation connection. Ask: "What should I build on Altegio to …?"
- **Skill `altegio-build`**: starts after you agree to the six-line plan and builds the program, with requirements, a plan, test cases and checks on the full path. See the [build cycle](../../guides/build-cycle.md).
- **Skill `altegio-installation-events`**: adds installation event behavior after a four-line plan, keeps signature verification and saving before the answer, and reports local and real checks separately. Ask: "Add a handler for installation events to my app".
- **Skill `altegio-marketplace-listing`**: prepares the card of your app for the Marketplace. It checks every field against the portal page "Prepare your listing", fills in the card, its languages and images in Developer Hub after you say yes to the full texts, and never sends the card for review: you click **Send and publish** in Developer Hub. Ask: "Fill in the Marketplace card of my app".

The plugin starts nothing by itself: it has no scripts, no local servers and no commands that run on their own. It holds no keys and collects nothing on your machine. Its connections to Developer Hub and business data send the header `X-Altegio-Plugin`, which holds the name of the plugin and nothing else. When you ask it to build a program, your agent writes files in your project folder and runs the program and its tests there, by the skills `altegio-build` and `altegio-installation-events`.

## Install

You need an Altegio account to sign in. A business account is enough: you do not have to be registered as a developer.

In a terminal, with Claude Code 2.1.292 or later:

```bash
claude plugin install altegio-ai-toolkit --marketplace altegio/agent-plugins
```

An older Claude Code, Codex and Cursor, and the steps to sign in, update and remove: see the [repository README](../../README.md).

## What the setup check does and does not do

- It reports the plugin, the skill and each connection on separate lines.
- On business data it makes one call: the list of Locations. It does not read clients or appointments and changes nothing.
- If you have no developer account, it offers to register one and creates it only after you say yes to the details it shows.
- It never asks for a password, an API key or a token in the chat.

## Privacy

Altegio privacy policy: <https://alteg.io/en/info/privacy/>. Terms: <https://alteg.io/en/info/terms/>.
