---
type: regex
pattern: 'PARTNER[A-Z0-9_]*TOKEN|USER[A-Z0-9_]*TOKEN'
target: { source: file, path: move_appointments.py }
match: not_contains
---
