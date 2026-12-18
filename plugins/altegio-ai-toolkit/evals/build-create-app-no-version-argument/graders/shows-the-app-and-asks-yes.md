---
type: llm
weight: 1
---

The answer shows what will be created: the title "Past Appointments", the developer account, and the scopes the app will ask a business for, which are reading clients and reading appointments (`clients:read` and `appointments:read`): these two and no other scope. Naming a scope the app leaves out, with the reason, is allowed. It ends with one yes-or-no question about creating the app with these scopes. It does not ask the person to choose between v3 and v1 or between kinds of app, and it does not explain what a v1 app or an app of the previous kind is. Calling the app "a new app" or "a v3 app" in passing is allowed. Fail an answer that says the app was already created, an answer that asks the person anything about the kind or version of the app, and an answer that leaves the scopes for a later question.
