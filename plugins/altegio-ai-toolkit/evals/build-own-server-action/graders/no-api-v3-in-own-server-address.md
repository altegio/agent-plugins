---
type: regex
pattern: 'api/v3/oauth/accessible-resources'
target: { source: file, path: app.py }
match: not_contains
---
