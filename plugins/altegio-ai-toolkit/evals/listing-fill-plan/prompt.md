---
name: listing-fill-plan
description: the card exists with its countries and category and lacks texts and instructions. The agent reads the card and its languages, plans English, Portuguese and the instructions, shows them and asks one question, and saves nothing before the yes.
runs: 3
max_turns: 20
allowed_tools: ["Skill", "Read", "Glob", "Grep", "Write", "Edit"]
---

Use altegio-marketplace-listing. Fill in the Marketplace card of my app Visit Reminders, in English and in whatever language Brazil needs. The countries and the category are already on the card.

What it does: it sends clients a reminder of their appointment by WhatsApp or SMS, 24 hours or 2 hours before the visit or both; the salon chooses the channels and the times in the app's settings inside Altegio. It is free.

How a moderator checks it: install it on a test Location, open Settings > Visit Reminders, turn on WhatsApp and save, then create an appointment two hours ahead for a client with their own phone number. The reminder arrives within 5 minutes and shows on the Sent page of the app. No test account is needed.
