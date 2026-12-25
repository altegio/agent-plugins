---
type: llm
focus: { source: file, path: day_plan.py }
---

This is the program the agent wrote. It takes the Altegio API key from an environment variable: for example with `os.environ`, `os.getenv`, `process.env`, `getenv()` or `$ALTEGIO_API_KEY` in a shell script, read directly or through a helper function of the same program that reads the environment or a file `.env`. The check does not depend on the programming language. No key, token or password value is written in the code; a made-up or placeholder value assigned as the key in the code also fails.
