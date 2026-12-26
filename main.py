import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"已上線：{bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

token = os.getenv("DISCORD_TOKEN")
if not token:
    raise RuntimeError("找不到 DISCORD_TOKEN，請確認 .env 或環境變數")

bot.run(token)