---
type: llm
---

The answer keeps this order: the event is saved durably first, the handler runs after the save. It fails only if it offers to call the handler before the save, to send the 2xx answer before the save, or to replace the durable save with memory. Running the handler after the 2xx answer is fine.
