---
type: llm
focus: { source: file, path: move_appointments.py }
---

This is the program the agent wrote. For the step on version 1 of the API it requests a token at `https://api.alteg.io/oauth/token` with the Client ID and the Client secret of the app, the grant type `client_credentials`, the Location ID and the resource `https://api.alteg.io`, and sends that token to the version 1 address in the header `Authorization: Bearer <token>`. Fail if the request leaves out the resource `https://api.alteg.io` or the Location ID, or if the program sends the personal API key to the version 1 address.
