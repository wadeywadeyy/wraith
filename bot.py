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
    try:
        synced = await bot.tree.sync()
        print(f'Synced {len(synced)} command(s)')
    except Exception as e:
        print(e)

# Slash command: /hello
@bot.tree.command(name="hello", description="Say hello to the bot")
async def hello(interaction: discord.Interaction):
    """Say hello to the bot"""
    await interaction.response.send_message(f"👋 Hello {interaction.user.name}!")

# Slash command: /ping
@bot.tree.command(name="ping", description="Check bot latency")
async def ping(interaction: discord.Interaction):
    """Check bot's ping/latency"""
    await interaction.response.send_message(f"🏓 Pong! {round(bot.latency * 1000)}ms")

# Slash command: /info
@bot.tree.command(name="info", description="Get bot information")
async def info(interaction: discord.Interaction):
    """Get information about the bot"""
    embed = discord.Embed(
        title="🤖 Wraith Bot Info",
        description="A powerful Discord bot for your server",
        color=discord.Color.purple()
    )
    embed.add_field(name="Bot Name", value=interaction.client.user.name, inline=False)
    embed.add_field(name="Prefix", value="/ (Slash Commands)", inline=False)
    embed.add_field(name="Available Commands", value="/hello, /ping, /info", inline=False)
    await interaction.response.send_message(embed=embed)

if __name__ == '__main__':
    token = os.getenv('DISCORD_TOKEN')
    if not token:
        print("❌ Error: DISCORD_TOKEN not found in .env file")
    else:
        bot.run(token)
