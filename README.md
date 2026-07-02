# Wraith New Bot - Discord Bot

A powerful Discord bot with prefix commands (`!`) for your server.

## Setup

### 1. Download the Files
```bash
git clone https://github.com/wadeywadeyy/wraith.git
cd wraith
git checkout wraith-new-bot
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Bot
```bash
python bot.py
```

## Prefix Commands

All commands start with `!`

- `!hello` - Say hello to the bot
- `!ping` - Check the bot's latency
- `!info` - Get bot information
- `!dm <message>` - Send a DM to yourself

## Usage Examples

In any Discord server where the bot is:

```
!hello
```
The bot responds: `👋 Hello YourName!`

```
!ping
```
The bot responds: `🏓 Pong! 45ms`

```
!info
```
The bot sends an embed with bot information

```
!dm This is a test message
```
The bot sends you a DM with: `This is a test message` and confirms with `✅ DM sent to YourName!`

## How to Add the Bot to Your Server

1. Use this link:
```
https://discordapp.com/oauth2/authorize?client_id=1522262801593274539
```

2. Select your server
3. Authorize the bot
4. The bot will appear in your server

## Security Notes

- **Never** share your bot token
- The `.env` file is in `.gitignore` and won't be committed to GitHub
- Keep your token secret!

## Bot Permissions

Your bot has been invited with the following permissions:
- Send Messages
- Read Messages
- Read Message History
- Direct Messages

## Troubleshooting

**Bot not responding to commands?**
1. Make sure it's running (`python bot.py`)
2. Check that the token is correct in `.env`
3. Make sure the bot has permissions in the channel
4. Try typing `!help` to see all commands
5. Restart the bot

**Bot token error?**
- Make sure `.env` file has: `DISCORD_TOKEN=wraith#7351` (no `/` at the start)

## View Your Code

https://github.com/wadeywadeyy/wraith/tree/wraith-new-bot
