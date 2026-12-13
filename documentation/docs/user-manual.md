---
sidebar_position: 3
sidebar_label: User Manual
---

# User's Manual
## Set-Up and Usage
The bot is activated via a slash command: /search where it then prompts the user for a query. On the dev side of things, the discord bot simply needs to have guild install active on the Discord Dev Portal where bots are made, and to have the following registered:
- Scopes: bot, applications.commands
- Permissions: embbed links, messages

## Commands
- `/search <query>` — search job boards using a plain-English request.
  Results are paged 15 at a time, and the dropdown can request an AI review.
- `/review <number>` — get an AI review of a job from your latest search.
- `/resume_review <number> <resume text>` — compare your resume to a saved job. The reply is private.
- `/history` — browse your last 5 searches and reopen their results.
- `/help` — show the command list privately.

Run `/help` in Discord to see the same information as a card.