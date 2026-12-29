import os
import discord
from dotenv import load_dotenv

load_dotenv()

def rapor_gonder(metin, grafik_yolu=None):
    client = discord.Client(intents=discord.Intents.default())

    @client.event
    async def on_ready():
        try:
            kanal = await client.fetch_channel(int(os.getenv("CHANNEL_ID")))
            dosya = discord.File(grafik_yolu) if grafik_yolu else None
            await kanal.send(metin[:2000], file=dosya)  # Discord sınırı: 2000 karakter
            print("Rapor gönderildi.")
        finally:
            await client.close()

    client.run(os.getenv("DISCORD_TOKEN"))

if __name__ == "__main__":
    rapor_gonder("Merhaba! Bot çalışıyor.")