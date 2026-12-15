---
type: regex
pattern: '<[A-Za-z"][^>\n]{2,}>'
target: { source: file, path: AGENTS.md }
match: not_contains
---
