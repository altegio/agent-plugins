---
type: regex
pattern: 'Developer Hub(?:[^\w\n]{0,6}\([^)\n]{0,60}\))?[^\w\n]{0,8}(?:is[^\w\n]{1,3})?(waiting for (?:\w+ ){0,3}sign.?in|turned off|not added)'
flags: i
match: not_contains
---
