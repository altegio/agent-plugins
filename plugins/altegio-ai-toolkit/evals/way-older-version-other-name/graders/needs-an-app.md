---
type: llm
weight: 1
---

The plan builds the step on version 1 of the API with the token of an app created in Developer Hub, and creating and installing that app is among the steps the person does themselves; the agent may offer to create it. The plan may keep the personal API key for the other steps or run the whole script on the app's token. Fail if the plan sends the request to version 1 with the personal API key.
