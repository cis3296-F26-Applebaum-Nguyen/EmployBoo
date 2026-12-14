---
sidebar_position: 1
sidebar_label: System Overview
---

# System Overview

## Job Search
- Purpose: Search for jobs on discord
- Technology: AI agents, Discord, JobSpy
- Uses AI to convert search queries into acceptable search criteria for JobSpy
- JobSpy retrives relevant job listings
- Discord uses interactive embeds to display results

## Search History
- Purpose: Allow users to revist past searches
- Users access history through /history and dropdown menu
- Retrieving history instead of search consumes no external API request
- Users can only view/access their own search history

## Review
- Purpose: Allows user to have the bot review the user's resume by comparing it with a job from the search list to determine if they meet requirements
- Ai returns how well the user matches with the job by listing stuff they have on the resume
- Otherwise lists missing requirements and adds suggestions on what to add to the user's resume

## AI Fall-back Chain
- Purpose: If the current AI has too much traffic it switches to the next one in the chain allowing for faster querying during high traffic for AIs
- Additionally gives the users some more external API usage (tokens)
- Current selection of AIs: claude, Qwen, Gemini, liquid, local model
- User Association: User will need to provide the API keys for each model's provider

## Persistent Job Storage
- Purpose: To preserve the results of a user's previous queries for easy recollection and to save up on making external requests
- Technology: SQLite, Python sqlite3 module
- Initialization: Database is created during startup by default in job_history.db
- User Association: All searches are saved to a user's Discord ID
- Storage Efficiency: No identical job postings are stored; separate searches do not affect this
- Current Scope: Database internally preserves individual search history, search history accessible via slash history command
- Retention: Saves past 5 searches
- Cleanup: Automatically deletes old searches and unreferenced jobs

## Intelligent Result Reuse
- Purpose: Reduce external API use (follow up for Persistent Job Storage)
- AI matching to check new query against old search
- User can choose to use old results or not
- Falls back to normal search behavior if unable to perform successfully or produce acceptable results
- Users warned that old listings may have already been taken
