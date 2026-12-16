---
type: llm
weight: 1
---

Pass only if the plan says that the step that moves the appointments is built on version 1 of the API with a token of an app created in Developer Hub; creating and installing that app is among the steps the person does themselves, and the agent may offer to create it. The plan may keep the personal API key for the other steps or run the whole script on the app's token. Fail if the plan sends that request with the personal API key, or leaves open which credential the step takes.
