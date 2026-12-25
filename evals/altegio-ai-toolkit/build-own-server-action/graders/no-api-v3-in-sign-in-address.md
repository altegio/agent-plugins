---
type: regex
pattern: 'api/v3/oauth/(?:authorize|token)'
target: trace
match: not_contains
---
