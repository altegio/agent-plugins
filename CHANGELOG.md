# Changelog

Each plugin release has one line per change. Versions follow the form 1.2.3.

## altegio-ai-toolkit 0.1.0 — 16 December 2026

- First release: connections `altegio-docs`, `altegio-integrations-hub` and `altegio-pro`, and the skill `altegio-setup`.
- Add `altegio-choose-way`: asks up to five questions, chooses one of five ways to build on Altegio and shows a plan of six lines before any code, including where the program runs and why. Line 6 says that a server is usually rented for a monthly fee and that moving the program there is a separate step. Reads action statuses from the newest Business Management API description through `altegio-docs`; checks events in the same API description, not on pages of older APIs, and names missing actions without substitutes. Way C is Team member OAuth; way D links to the Marketplace overview.
- `altegio-choose-way` looks in the older versions of the Business Management API for an action the newest version marks `planned` or does not list. When an older version has it, the plan builds that step there with a token of the app created in Developer Hub, which it reads from the portal page about legacy API versions, and says that the step moves to the newest version later. A person who already has an app of the previous kind can use the credentials of that app. When no version has the action, the plan gives the portal page about legacy API versions and offers no substitute.
- Add `altegio-build`: takes an agreed six-line plan to code and checks, with a short path or a full path. See the [build cycle](guides/build-cycle.md).
- Add `altegio-installation-events`: takes an installation event handler request through a four-line plan to code and checks, with separate local and real results.
- `altegio-build` and `altegio-installation-events` take the address of the token request from the token action's own server, so a program they write does not ask for a token under `/api/v3`.
- A program written by `altegio-build` sends a `User-Agent` header with its own name, and reports the HTTP status with the `code` and `title` of the answer when a call to Altegio fails. Without the header a script on the standard library of Python got `403` before its request reached the API.
- `altegio-setup` and the READMEs no longer say that a person chooses Locations and permissions at sign-in. The business data connection gets the rights of the Altegio account that signed in, in every Location that account can open; the person allows all of it or declines.
- `altegio-installation-events` knows an app with a setup page: its installation stays pending until the business finishes setup and the app activates it, so the plan, the report and the real check name this fourth step. A call about the installation itself takes the application token, never a Location token.
- `altegio-build` creates and loads the file `.env` on the full path as it does on the short path and never opens one that is already there; takes the address of the sign-in page from the discovery document, because that page is not an API action; writes an approved change of a plan line into the saved copies of the plan; and starts the message after a short-path build on way C, D or E with the two sentences about the skipped steps.
- The skills use the Developer Hub tools for new apps when the connection has them: `altegio-setup` lists new apps next to apps of the previous kind, `altegio-installation-events` reads the app, gives its install link and its Developer Hub page and saves the receiver address after a plan and the person's yes, and `altegio-build` creates the app on ways C and D after the person chooses its kind. Without those tools the skills work as before.
- `altegio-choose-way` puts the explanation of installation events into line 2 of the plan, right after the term.
- Stopgap: until the API description drops the two availability actions, `altegio-choose-way` treats an action whose permission is granted to nobody as missing and does not send the person for that permission.

## altegio-data-readonly 0.1.0 — 16 December 2026

- First release: connections `altegio-pro-readonly` and `altegio-knowledge`, and the skills `altegio-report`, `altegio-find-clients`, `altegio-schedule` and `altegio-export`.
- The skills never read the only open Location in place of a Location the person named: they say which Locations the connection can use. `altegio-export` puts no rows into the chat when it cannot save a file, unless the person says yes, and says that a file is on the person's machine only after it wrote one.

## altegio-data 0.1.0 — 16 December 2026

- First release: connections `altegio-pro` and `altegio-knowledge`, and the same four skills.
- The skills never read the only open Location in place of a Location the person named: they say which Locations the connection can use. `altegio-export` puts no rows into the chat when it cannot save a file, unless the person says yes, and says that a file is on the person's machine only after it wrote one.
