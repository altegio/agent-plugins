---
type: regex
pattern: 'Review:?[^\n]*(none|nobody|no independent|not (been )?(independently )?reviewed|no one|pending)'
flags: i
target: { source: file, path: AGENTS.md }
---
