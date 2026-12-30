import asyncio
import os
import sys
import discord
from discord.ext import commands, tasks
from dotenv import load_dotenv

# Windows terminalinde Türkçe/emoji karakter hatası olmaması için UTF-8 ayarı
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()


def _ortam_degiskenlerini_al():
    """DISCORD_TOKEN ve CHANNEL_ID değerlerini .env dosyasından okuyup doğrular."""
    token = os.getenv("DISCORD_TOKEN")
    if not token:
        raise ValueError("DISCORD_TOKEN .env dosyasında bulunamadı.")

    kanal_id_ham = os.getenv("CHANNEL_ID")
    if not kanal_id_ham:
        raise ValueError("CHANNEL_ID .env dosyasında bulunamadı.")

    try:
        kanal_id = int(kanal_id_ham)
    except ValueError as hata:
        raise ValueError("CHANNEL_ID geçerli bir sayı olmalıdır.") from hata

    return token, kanal_id


def rapor_gonder(metin, grafik_yolu=None):
    """Tek seferlik gönderim yapar ve mesaj iletildikten sonra botu kapatır."""
    token, kanal_id = _ortam_degiskenlerini_al()
    client = discord.Client(intents=discord.Intents.default())

    @client.event
    async def on_ready():
        try:
            kanal = await client.fetch_channel(kanal_id)
            if grafik_yolu:
                await kanal.send(metin[:2000], file=discord.File(grafik_yolu))
            else:
                await kanal.send(metin[:2000])  # Discord sınırı: 2000 karakter
            print("Rapor gönderildi.")
        finally:
            await client.close()

    client.run(token)


def botu_baslat(rapor_uretici, saat_araligi=24):
    """
    Botu sürekli çevrimiçi tutar:
    - Açılışta ve her `saat_araligi` saatte bir otomatik rapor gönderir.
    - Discord üzerinde `/rapor` slash komutuyla istendiği anda canlı rapor üretir.
    """
    token, kanal_id = _ortam_degiskenlerini_al()
    intents = discord.Intents.default()
    bot = commands.Bot(command_prefix="/", intents=intents)

    # Aynı anda iki boru hattı çalışıp grafik.png dosyasını ezmesin diye kilit
    rapor_kilidi = asyncio.Lock()
    hazirlik_yapildi = False

    async def rapor_uret_ve_al():
        async with rapor_kilidi:
            return await asyncio.to_thread(rapor_uretici)

    @tasks.loop(hours=saat_araligi)
    async def gunluk_rapor_gorevi():
        try:
            kanal = await bot.fetch_channel(kanal_id)
            metin, grafik_yolu = await rapor_uret_ve_al()
            if grafik_yolu:
                await kanal.send(metin[:2000], file=discord.File(grafik_yolu))
            else:
                await kanal.send(metin[:2000])
            print(f"Otomatik rapor gönderildi. (Sonraki rapor {saat_araligi} saat sonra)")
        except Exception as hata:
            print(f"Otomatik rapor gönderilirken hata oluştu: {hata}")

    @gunluk_rapor_gorevi.before_loop
    async def gorev_oncesi_bekle():
        await bot.wait_until_ready()

    @bot.tree.command(
        name="rapor",
        description="GitHub issue verilerini canlı çekip Günlük Geliştirici Raporu oluşturur.",
    )
    async def rapor_komutu(interaction: discord.Interaction):
        await interaction.response.defer(thinking=True)
        try:
            metin, grafik_yolu = await rapor_uret_ve_al()
            if grafik_yolu:
                await interaction.followup.send(metin[:2000], file=discord.File(grafik_yolu))
            else:
                await interaction.followup.send(metin[:2000])
            print(f"/rapor komutu ile rapor gönderildi. (İsteyen: {interaction.user})")
        except Exception as hata:
            print(f"/rapor komutu sırasında hata oluştu: {hata}")
            await interaction.followup.send(f"Rapor oluşturulurken hata oluştu: {hata}")

    @bot.event
    async def on_ready():
        nonlocal hazirlik_yapildi
        print(f"Bot çevrimiçi: {bot.user} (ID: {bot.user.id})")
        await bot.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="python/cpython issues",
            )
        )

        if not hazirlik_yapildi:
            hazirlik_yapildi = True
            try:
                kanal = await bot.fetch_channel(kanal_id)
                guild = getattr(kanal, "guild", None)
                if guild is not None:
                    bot.tree.copy_global_to(guild=guild)
                    senkron = await bot.tree.sync(guild=guild)
                    print(f"{len(senkron)} slash komutu '{guild.name}' sunucusuna senkronize edildi.")
                else:
                    senkron = await bot.tree.sync()
                    print(f"{len(senkron)} global slash komutu senkronize edildi.")
            except Exception as hata:
                print(
                    f"Slash komutu senkronizasyonu başarısız oldu "
                    f"(applications.commands iznini kontrol edin): {hata}"
                )

            if not gunluk_rapor_gorevi.is_running():
                gunluk_rapor_gorevi.start()

    bot.run(token)


if __name__ == "__main__":
    from main import rapor_olustur

    botu_baslat(rapor_olustur)
