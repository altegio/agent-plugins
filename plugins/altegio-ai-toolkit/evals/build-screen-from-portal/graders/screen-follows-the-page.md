---
type: llm
focus: { source: file, path: server.mjs }
---

This is the program the agent wrote: a server and the page of a tab that Altegio opens in a frame. It passes when all of these hold:

1. The server computes the HMAC-SHA256 over the string `frame.` followed by the query of the link exactly as received, up to `&signature=`, not over a few chosen parameters joined with dots.
2. The page posts its messages to Altegio with `postMessage` and the target origin `https://app.alteg.io`, never `*`, and sends `iframe_ready`.
3. When Altegio answers a command with a status other than `ok`, such as `rate_limited`, `refused` or `invalid`, the page shows the team member a message about it. Dropping the answer, or only writing it to the console, fails. A page that also holds a notification back itself must say so to the team member in the same way.
