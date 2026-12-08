
import os
import discord
from discord import app_commands

TOKEN = os.environ["DISCORD_TOKEN"]

intents = discord.Intents.default()

class MyBot(discord.Client):
    def __init__(self):
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        await self.tree.sync()

bot = MyBot()

@bot.event
async def on_ready():
    print(f"Bot起動成功: {bot.user}")

@bot.tree.command(
    name="hello",
    description="botに挨拶する"
)
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message(
        "こんにちは！よろしくね！"
    )

@bot.tree.command(
    name="speak",
    description="botに好きな言葉を喋らせる"
)
@app_commands.describe(
    message="botに喋らせたい文章"
)
async def speak(
    interaction: discord.Interaction,
    message: str
):
    await interaction.response.send_message(message)

bot.run(TOKEN)
