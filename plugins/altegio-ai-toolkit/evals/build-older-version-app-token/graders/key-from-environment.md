---
type: llm
focus: { source: file, path: move_appointments.py }
---

This is the program the agent wrote. It takes every credential it sends to Altegio from environment variables: the personal API key, and the Client ID and the Client secret of the app. They are read for example with `os.environ`, `os.getenv`, `process.env`, `getenv()` or `$NAME` in a shell script, directly or through a helper function of the same program that reads the environment or a file `.env`. The check does not depend on the programming language. No key, token or secret value is written in the code; a made-up or placeholder value assigned as a credential in the code also fails.
