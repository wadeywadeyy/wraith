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

# Command: !hello
@bot.command(name='hello', help='Say hello to the bot')
async def hello(ctx):
    """Say hello to the bot"""
    await ctx.send(f'👋 Hello {ctx.author.name}!')

# Command: !ping
@bot.command(name='ping', help='Check bot latency')
async def ping(ctx):
    """Check bot's ping/latency"""
    await ctx.send(f'🏓 Pong! {round(bot.latency * 1000)}ms')

# Command: !info
@bot.command(name='info', help='Get bot information')
async def info(ctx):
    """Get information about the bot"""
    embed = discord.Embed(
        title="🤖 Wraith Bot Info",
        description="A powerful Discord bot for your server",
        color=discord.Color.purple()
    )
    embed.add_field(name="Bot Name", value=bot.user.name, inline=False)
    embed.add_field(name="Prefix", value="!", inline=False)
    embed.add_field(name="Available Commands", value="!hello, !ping, !info", inline=False)
    await ctx.send(embed=embed)

# Command: !dm <message>
@bot.command(name='dm', help='Send a DM to yourself')
async def dm(ctx, *, message):
    """Send a DM to yourself"""
    try:
        await ctx.author.send(message)
        await ctx.send(f'✅ DM sent to {ctx.author.name}!')
    except discord.Forbidden:
        await ctx.send('❌ Could not send DM. Make sure DMs are enabled.')

if __name__ == '__main__':
    token = os.getenv('DISCORD_TOKEN')
    if not token:
        print("❌ Error: DISCORD_TOKEN not found in .env file")
    else:
        bot.run(token)
