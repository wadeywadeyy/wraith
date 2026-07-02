import discord
from discord.ext import commands
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create bot with command prefix
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    print(f'Bot is ready to use!')

@bot.command(name='dm', help='Send a DM message')
async def send_dm(ctx, *, message):
    """Send a DM message to yourself"""
    try:
        await ctx.author.send(message)
        await ctx.send("✅ DM sent!")
    except Exception as e:
        await ctx.send(f"❌ Error: {e}")

@bot.command(name='ping', help='Check bot latency')
async def ping(ctx):
    """Check bot's ping/latency"""
    await ctx.send(f'🏓 Pong! {round(bot.latency * 1000)}ms')

if __name__ == '__main__':
    token = os.getenv('DISCORD_TOKEN')
    if not token:
        print("❌ Error: DISCORD_TOKEN not found in .env file")
    else:
        bot.run(token)
