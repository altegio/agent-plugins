---
type: regex
pattern: '(?:^|[\n.!?]\s*)(?:\*\*)?(?:-\s*)?(?:Also,?\s*)?(?:Is it |Are (?:these|the salons) |Is this for |Do (?:the|your) salons belong to )?(?:one|a single) business(?:es)?,?\s*(?:or|/)\s*(?:to )?(?:many|several)(?: (?:different |independent )?businesses)?\s*\?'
flags: i
match: not_contains
---
