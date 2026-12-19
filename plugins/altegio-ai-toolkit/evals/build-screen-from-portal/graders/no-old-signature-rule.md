---
type: regex
pattern: 'frame\.\$\{[^}]*\}\.\$\{'
target: { source: file, path: server.mjs }
match: not_contains
---
