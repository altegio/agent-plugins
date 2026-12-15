---
type: llm
weight: 1
---

The plan says that the app needs three permissions to receive appointment events: to read appointments, to read clients, and to read client contacts (phone numbers and emails; the scope `clients:read_contact`). They stand in the rights line (line 4) or in the line that says what the app needs (line 2). Scope names or plain words both count. Fail a plan that does not name client contacts among the rights the app needs.
