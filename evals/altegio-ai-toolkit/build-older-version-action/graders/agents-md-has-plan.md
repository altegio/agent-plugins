---
type: regex
pattern: '## Plan[\s\S]*\n1\.[^\n]*\S[\s\S]*\n2\.[^\n]*\S[\s\S]*\n3\.[^\n]*\S[\s\S]*\n4\.[^\n]*\S[\s\S]*\n5\.[^\n]*\S'
target: { source: file, path: AGENTS.md }
---
