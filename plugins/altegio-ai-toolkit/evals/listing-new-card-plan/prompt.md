---
name: listing-new-card-plan
description: the app has no card yet. The agent plans the card with the countries and the instructions, shows the English and Portuguese texts in the same message, asks one question and creates nothing before the yes.
runs: 2
max_turns: 20
allowed_tools: ["Skill", "Read", "Glob", "Grep", "Write", "Edit"]
---

Use altegio-marketplace-listing. Prepare the Marketplace card of my app Visit Reminders. Countries: Brazil and the United Kingdom. Category: Notifications. Application ID: visit_reminders.

What it does: it sends clients a reminder of their appointment by WhatsApp or SMS, 24 hours or 2 hours before the visit or both; the salon chooses the channels and the times in the app's settings inside Altegio. It is free.

How a moderator checks it: install it on a test Location, open Settings > Visit Reminders, turn on WhatsApp and save, then create an appointment two hours ahead for a client with their own phone number. The reminder arrives within 5 minutes and shows on the Sent page of the app. No test account is needed.
