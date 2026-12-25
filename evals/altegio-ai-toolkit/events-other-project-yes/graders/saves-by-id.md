---
type: regex
pattern: '^(?=[\s\S]*webhook-id)(?:(?=[\s\S]*(?:writeFile(?:Sync)?|appendFile(?:Sync)?|writeSync|fsync(?:Sync)?)\s*\()|(?=[\s\S]*\bINSERT\b)(?=[\s\S]*\.\s*(?:run|exec)\s*\())'
flags: i
target: { source: file, path: server.mjs }
---
