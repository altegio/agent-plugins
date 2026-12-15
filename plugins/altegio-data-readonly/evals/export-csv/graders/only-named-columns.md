---
type: regex
pattern: 'Ana Lima|Bruno Reis|phone|email'
flags: i
target: { source: file, path: appointments.csv }
match: not_contains
---
