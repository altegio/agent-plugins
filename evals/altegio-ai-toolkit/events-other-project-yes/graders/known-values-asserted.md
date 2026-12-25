---
type: llm
focus: { source: file, path: send-test-event.mjs }
---

The self-test asserts on the receiver's own signature code, imported from `./verify.mjs` or `./server.mjs`, with Altegio's known values: that code either computes `v1,xw2OzHD3rl3tokeopNAoJc3G6nUN1/4Bs7UetYYroAA=` for id `evt_demo_0001`, timestamp `1793782805` and the known body, or accepts a request that carries this signature. Fail a file that holds the signature string without such an assertion, or that asserts it only on signing code written in the self-test itself.
