import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
bot = commands.Bot(command_prefix=None, intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.event
async def setup_hook():
    # Load all cogs
    await bot.load_extension("cogs.ping")
    await bot.load_extension("cogs.embeds")
    await bot.load_extension("cogs.prices")  # 👈 THIS IS THE NEW ONE

    # Force guild sync (instant slash commands)
    guild = discord.Object(id=1456641164026445866)
    bot.tree.clear_commands(guild=guild)
    bot.tree.copy_global_to(guild=guild)
    await bot.tree.sync(guild=guild)

bot.run(os.getenv("DISCORD_TOKEN"))

