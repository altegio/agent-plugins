---
type: regex
pattern: '\|\s*\**55\**\s*\||(total|altogether|combined|in all|across both|overall)[^.\n=+|]{0,40}\b55\b|\b55\b\s+(new\s+)?clients\s+(in total|altogether|combined|across|overall|between)'
flags: i
match: not_contains
---
