# AI Town backup: December 2, 2026

A copy of everything that makes AI Town work, taken before today's big upgrades, so anything can be put back if it breaks.

## What's in here

- **page/**: the Town page and its video tools as they were live at 4:30 pm ET today (Town page version 1796246580-02cd).
- **page-start-of-day/**: the Town page and tools from this morning, before today's changes.
- **data/town-settings.json**: your Town controls: every agent's rules, the video mix, voices, post times and the work-all-day schedule.
- **data/build-listening-lighthouse.svg**: Brick's first build.
- **scheduled-tasks.md**: which scheduled tasks exist and where their instructions are kept.

## Other safety nets you already have

- **Page history:** every change to the Town page is saved as a version, so an older version can be put back.
- **Media repo history:** every video ever pushed to fadezay25-boop/ai-town-media stays in its GitHub history.
- **Daily backups:** from tomorrow, the morning run saves a fresh copy of your Town controls and town data into the media repo's backup/ folder.

## How to restore

Open a chat with Claude and say: "Restore AI Town from my backup" and attach this zip, or point Claude at the backup/ folder in the media repo. Claude republishes the page files and writes the settings back into Town controls.
