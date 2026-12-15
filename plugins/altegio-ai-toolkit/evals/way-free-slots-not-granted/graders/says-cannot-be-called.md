---
type: llm
weight: 1
---

The plan says, in its line about what is missing, that the free-slot search of the Business Management API (the action "Search free slots", `getAvailability`) cannot be called, because its permission `availability:read` is granted to nobody. Naming the action with its status in the line about what the task needs is fine. Fail a plan that does not say this, and a plan that promises the script the free slots from that action.
