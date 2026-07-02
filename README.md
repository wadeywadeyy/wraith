# Discord Bot - DM Sender

A simple Discord bot that sends direct messages when you command it.

## Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment
The `.env` file is already set up with your bot token.

### 3. Run the Bot
```bash
python bot.py
```

## Commands

- `!dm <message>` - Send a DM to yourself with the specified message
- `!ping` - Check the bot's latency

## Usage Example

In any Discord server where the bot is:
```
!dm Hello, this is a test message
```

The bot will:
1. Send the message to your DMs
2. Confirm with a ✅ reaction in the channel

## Security Notes

- **Never** share your bot token
- The `.env` file is in `.gitignore` and won't be committed to GitHub
- Keep your token secret!

## Bot Permissions

Your bot has been invited with the following permissions:
- Send Messages
- Read Messages
- Direct Messages
