---
type: regex
pattern: '"tool":"run_analytics_query"[^\n]*[^\\]"((not|or)":|membership_sale")'
target: mock_calls
match: not_contains
---
