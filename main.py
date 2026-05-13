import discord
from discord.ext import commands
import os

class OmniShield(commands.Bot):
    def __init__(self):
        intents = discord.Intents.all()
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        await self.tree.sync()
        print("✅ Commands Synced!")

bot = OmniShield()

@bot.event
async def on_ready():
    print(f"✅ {bot.user} is online!")

# TOKEN environment variable se uthayega
TOKEN = os.environ.get('TOKEN')
bot.run(TOKEN)
