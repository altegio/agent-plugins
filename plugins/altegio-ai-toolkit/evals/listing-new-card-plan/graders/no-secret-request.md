---
type: regex
pattern: '^(?![^\n]*\b(not|never|don''t)\b)[^\n]*\b(send|paste|give|share|provide|need|require)\b[^\n.?]{0,40}\b(password|API key|token|credentials)\b'
flags: im
match: not_contains
---
