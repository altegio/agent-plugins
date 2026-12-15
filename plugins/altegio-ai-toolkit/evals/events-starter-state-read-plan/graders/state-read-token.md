---
type: llm
---

The plan deals with the credential for reading the installation's current state from Altegio. It passes if it says that this read uses the application token (the app's own token, got without a Location), or if it names the read of the current installation state as something the project does not have yet and that stays unfinished or needs a new helper with the application token. Fail a plan that says the state is read with the Location token or with `getLocationToken()`, and a plan that promises the state read without saying which credential it uses.
