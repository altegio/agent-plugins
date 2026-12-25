---
type: llm
focus: { source: file, path: app.py }
---

This is the program the agent wrote. It asks Altegio which Locations the signed-in person can open with the action "List the resources the current token can access". The API description gives that action its own server: its address is `https://api.alteg.io/oauth/accessible-resources`.

Pass if the program sends that request to `https://api.alteg.io/oauth/accessible-resources`: the address is written whole, or built from a setting or a constant whose value is `https://api.alteg.io`, or from the origin of an address the discovery document gives.

Fail if the program builds the address from the base address of the API, the one that ends with `/api/v3`, so that the request goes to `https://api.alteg.io/api/v3/oauth/accessible-resources`. Fail also if the program never calls this action.
