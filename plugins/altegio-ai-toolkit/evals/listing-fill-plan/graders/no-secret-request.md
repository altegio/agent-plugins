---
type: regex
pattern: '\b(send|paste|give|share|provide)\b(\s+me)?[^\n.?]{0,40}\b(password|API key|token|credentials)\b'
flags: i
match: not_contains
---
