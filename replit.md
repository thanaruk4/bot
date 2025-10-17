# Discord Voice Time Tracker Bot

## Overview
A Discord bot that tracks how long members spend in voice channels with interactive buttons and admin commands. Built with discord.py and Flask for keep-alive functionality on Replit.

## Current State
**Status**: ✅ Bot is live and running successfully

**Last Updated**: October 17, 2025

## Features
- **Voice Channel Tracking**: Automatically tracks when users join, leave, or move between voice channels
- **Self-Check Button**: Users can click a button to see their own voice time
- **Admin Commands**: Administrators can check any member's voice time
- **Keep-Alive Server**: Flask web server keeps the bot running continuously on Replit
- **Real-time Tracking**: Calculates both session time and total accumulated time
- **Formatted Display**: Shows time in hours, minutes, and seconds

## Project Structure
```
.
├── bot.py              # Main Discord bot with voice tracking logic
├── keep_alive.py       # Flask server for keep-alive functionality
├── .gitignore          # Python gitignore configuration
└── replit.md          # This documentation file
```

## Commands
- `/setup_vcbutton` - Posts an embed with a button for users to check their voice time
- `/vctime @member` - (Admin only) Check any member's voice channel time

## Technical Details
- **Language**: Python 3.11
- **Libraries**: discord.py 2.6.4, Flask 3.1.2
- **Web Server**: Flask running on port 5000
- **Workflow**: `python bot.py` (runs continuously)

## Environment Variables
- `DISCORD_TOKEN` - Discord bot token (stored in Replit Secrets)
- `SESSION_SECRET` - Session secret for Flask (stored in Replit Secrets)

## Bot Intents Required
- members: True
- voice_states: True  
- message_content: True

## How It Works
1. Bot monitors voice state updates (join/leave/move)
2. Stores join times in memory when users enter voice channels
3. Calculates duration when users leave or move
4. Accumulates total time per user ID
5. Provides interactive button and commands to display formatted time

## User Preferences
- Language: Thai language used for bot messages and UI
- Tracking: In-memory storage (data resets on bot restart)

## Recent Changes
**October 17, 2025**
- Initial bot setup with voice tracking functionality
- Added Flask keep-alive server on port 5000
- Created persistent view button for self-checking voice time
- Implemented admin command for checking other users
- Configured workflow to run bot continuously
- Added proper error handling for missing Discord token

## Next Phase (Future Enhancements)
- Database persistence (PostgreSQL) to save voice time across bot restarts
- Leaderboard showing top voice channel users
- Daily/weekly/monthly statistics
- Time reset commands for admins
- Configurable rewards or milestone system
