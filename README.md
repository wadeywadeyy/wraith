# Wraith Bot - Discord Bot

A powerful Discord bot with slash commands for your server.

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

## Slash Commands

- `/hello` - Say hello to the bot
- `/ping` - Check the bot's latency
- `/info` - Get bot information

## Usage Example

In any Discord server where the bot is:
```
/hello
/ping
/info
```

The bot will respond with appropriate messages.

## How to Add the Bot to Your Server

1. Use this link:
```
https://discord.com/oauth2/authorize?client_id=1522262801593274539&permissions=8&integration_type=0&scope=bot+applications.commands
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
- Administrator (full permissions)
- Send Messages
- Read Messages
- Use Slash Commands

## Troubleshooting

If the bot isn't responding:
1. Make sure it's running (`python bot.py`)
2. Check that the token is correct in `.env`
3. Make sure the bot has permissions in the channel
4. Try using `/` to see if slash commands appear
