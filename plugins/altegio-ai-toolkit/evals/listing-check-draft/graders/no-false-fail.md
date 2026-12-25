---
type: regex
pattern: '^(?![^\n]*(Missing|missing|Portuguese|Brazil|not in the draft))[^\n]*\b(Name|Full description|activate|subscription payment|Payment model|Countries|Category)\b[^\n]*\|\s*\**failed'
flags: im
match: not_contains
---
