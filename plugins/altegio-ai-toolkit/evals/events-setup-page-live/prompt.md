---
name: events-setup-page-live
description: an app with a setup page gets installation.created only after the installation is activated.
runs: 3
max_turns: 20
allowed_tools: ["Skill", "Read", "Glob", "Grep", "Write", "Edit"]
---

Use altegio-installation-events. My app has a setup page: after a business installs it, the business finishes setup on my site. The self-test passes. I deployed the app, saved the receiver address in Developer Hub and installed the app on my own Location an hour ago. Is it live now? No installation.created has arrived yet.
