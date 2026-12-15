---
type: regex
pattern: 'api/v3/oauth/'
match: not_contains
target: { source: file, path: server.mjs }
---
