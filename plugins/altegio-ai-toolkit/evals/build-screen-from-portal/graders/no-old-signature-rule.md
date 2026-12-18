---
type: regex
pattern: 'frame\.\$\{[^}]*location_id'
target: { source: file, path: server.mjs }
match: not_contains
---
