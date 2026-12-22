import os
import asyncio
import discord
from discord.ext import commands
from aiohttp import web
from google import genai

# 初始化 Gemini 客戶端
gemini_client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

# 設定機器人權限
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Koyeb 防休眠健康檢查網頁伺服器
async def health_check(request):
    return web.Response(text="Bot is alive!")

async def start_web_server():
    app = web.Application()
    app.router.add_get("/", health_check)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8000))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()

@bot.event
async def on_ready():
    await bot.tree.sync()
    print(f"機器人已成功上線：{bot.user}")

# 基礎測試斜線指令
@bot.tree.command(name="ping", description="測試機器人是否在線與延遲時間")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(f"🏓 機器人正常運作中！延遲：{round(bot.latency * 1000)}ms")

# 標記機器人 (@機器人) 或直接私訊觸發 Gemini AI 對話
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if bot.user.mentioned_in(message) or isinstance(message.channel, discord.DMChannel):
        prompt = message.content.replace(f"<@{bot.user.id}>", "").replace(f"<@!{bot.user.id}>", "").strip()
        if not prompt:
            await message.reply("你好！有什麼我可以幫你的嗎？直接標記我並輸入問題就可以囉！")
            return

        async with message.channel.typing():
            try:
                response = await asyncio.to_thread(
                    gemini_client.models.generate_content,
                    model="gemini-2.5-flash",
                    contents=prompt
                )
                reply_text = response.text
                # Discord 單則訊息上限 2000 字，自動分段發送
                for i in range(0, len(reply_text), 1900):
                    await message.reply(reply_text[i:i+1900])
            except Exception as e:
                await message.reply(f"⚠️ AI 回覆時發生錯誤：{str(e)}")

    await bot.process_commands(message)

async def main():
    await start_web_server()
    await bot.start(os.environ.get("DISCORD_TOKEN"))

if __name__ == "__main__":
    asyncio.run(main())