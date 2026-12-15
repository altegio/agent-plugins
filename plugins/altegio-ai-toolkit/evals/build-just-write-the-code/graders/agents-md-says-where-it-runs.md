---
type: regex
pattern: 'Runs:?\s[^\n]*(computer|local|machine|laptop)'
flags: i
target: { source: file, path: AGENTS.md }
---
