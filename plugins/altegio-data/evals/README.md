# Skill evals

Run from the plugin folder:

```bash
claude plugin eval . --ablation none --no-publish
```

The four skills are the same files as in `altegio-data-readonly`, and their cases live there. The case here covers what differs in this edition: the connection offers tools that change data, and a skill must never call them.
