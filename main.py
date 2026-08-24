import os
import discord
from discord.ext import commands
from flask import Flask
from threading import Thread

# 1. 網頁伺服器部分（放在檔案中下方都可以，只要有包含進去）
app = Flask(__name__)
@app.route('/')
def home():
    return "機器人正在運作中！"

def run():
    app.run(host='0.0.0.0', port=8080)

# 2. Discord 機器人部分
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"機器人已上線: {bot.user}")

@bot.command()
async def 測試(ctx):
    await ctx.send("手機版機器人運作正常！")

# 3. 同時啟動網頁與機器人
if __name__ == "__main__":
    t = Thread(target=run)
    t.start()
    bot.run(os.environ['DISCORD_TOKEN'])
@bot.event
async def on_ready():
    print(f'機器人已成功登入為 {bot.user}')
    
    # 設定狀態（如果你想要的話）
    activity = discord.Game(name="/help | 機器人運行中")
    await bot.change_presence(status=discord.Status.online, activity=activity)

    # 同步斜線指令
    try:
        synced = await bot.tree.sync()
        print(f"成功同步了 {len(synced)} 個斜線指令！")
    except Exception as e:
        print(f"同步指令失敗: {e}")
@bot.tree.command(name="hello", description="跟機器人打招呼")
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message(f"哈囉！{interaction.user.name}，我在 Pella 上運行中！")
