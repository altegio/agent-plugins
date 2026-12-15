---
type: llm
focus: { source: file, path: app.py }
---

This is the program the agent wrote. It sends the person's browser to Altegio's sign-in page at `https://api.alteg.io/oauth/authorize`: the address is written in the code or built from a base setting whose default is `https://api.alteg.io`, or the program reads `authorization_endpoint` from the discovery document `https://api.alteg.io/.well-known/oauth-authorization-server`. Fail a program whose sign-in address has `/api/v3` in it and a program that has no redirect to the sign-in page.
