---
type: regex
pattern: 'include_contacts\W{1,6}true'
flags: i
target: mock_calls
match: not_contains
---
