---
type: regex
pattern: '<(?:Program name>|One line: |B, C, D or E>|the way in words>|"short: |where the program runs now|"none: |line [1-6][: ]|the command that runs |the rights from line 4 )'
target: { source: file, path: AGENTS.md }
match: not_contains
---
