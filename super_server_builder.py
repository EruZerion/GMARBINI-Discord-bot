import discord
from discord.ext import commands
import asyncio

# Setup Intents (Izin Akses Bot ke Server Discord)
intents = discord.Intents.default()
intents.guilds = True
intents.messages = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# -------------------------------------------------------------
# 1. DATABASE STRUKTUR SERVER NON-HOBI (CORE & INFORMATION HUB)
# -------------------------------------------------------------
CORE_STRUCTURE = {
    "📌 ─── GATHERING HUB ───": [
        ("👋︱welcome", "text"),
        ("📜︱rules-info", "text"),
        ("📢︱announcements", "text"),
        ("🔮︱select-roles", "text"),
        ("🗺️︱server-directory", "text")
    ],
    "💬 ─── MAIN TAVERN ───": [
        ("💬︱obrolan-santai", "text"),
        ("🎮︱general-gaming", "text"),
        ("📸︱gallery-media", "text"),
        ("🤖︱bot-commands", "text"),
        ("🎭︱memes-and-random", "text")
    ],
    "🎙️ ─── DYNAMIC VOICE HUB ───": [
        ("☕︱General Lounge #1", "voice"),
        ("☕︱General Lounge #2", "voice"),
        ("🎮︱Gaming Squad Room", "voice")
    ],
    "🛡️ ─── SYSTEM & LOGS ───": [
        ("📜︱server-logs", "text"),
        ("⚙️︱bot-control", "text")
    ]
}

# -------------------------------------------------------------
# 2. DATABASE STRUKTUR 20 MEGA-KATEGORI HOBI
# -------------------------------------------------------------
HOBBY_MASTER = {
    "⚔️ ─── HUNTING & ACTION REALM ───": {"prefix": "mh", "vname": "MH Hunting Room"},
    "🎰 ─── STRATEGY & GACHA ZONE ───": {"prefix": "gacha", "vname": "Gacha Lounge"},
    "🌸 ─── ANIME & MANGA LAB ───": {"prefix": "anime", "vname": "Anime & Watch Lounge"},
    "🎙️ ─── VTUBER & STREAMING ───": {"prefix": "vtuber", "vname": "VTuber Stream Room"},
    "💻 ─── TECH & DEV LAB ───": {"prefix": "tech", "vname": "Dev & Tech Lounge"},
    "📸 ─── CREATIVE & MEDIA ───": {"prefix": "creative", "vname": "Creative Jamming Room"},
    "🎵 ─── MUSIC & AUDIO ───": {"prefix": "music", "vname": "Listening Room"},
    "🏎️ ─── AUTOMOTIVE & RIDE ───": {"prefix": "automotive", "vname": "Garage & Ride Voice"},
    "⚽ ─── SPORTS & RECREATION ───": {"prefix": "sports", "vname": "Sports Lounge"},
    "🎱 ─── LEISURE & BOARD GAMES ───": {"prefix": "leisure", "vname": "Billiard & Card Room"},
    "☕ ─── LIFESTYLE & CULINARY ───": {"prefix": "culinary", "vname": "Culinary Hangout"},
    "📚 ─── STUDY & SELF GROWTH ───": {"prefix": "study", "vname": "Quiet Study Room"},
    "💃 ─── COSPLAY & FASHION ───": {"prefix": "cosplay", "vname": "Cosplay Prep Lounge"},
    "🧸 ─── HOBBY COLLECTIBLES ───": {"prefix": "collectibles", "vname": "Builders Lounge"},
    "🏋️ ─── FITNESS & HEALTH ───": {"prefix": "fitness", "vname": "Workout Session Voice"},
    "✈️ ─── TRAVEL & EXPLORATION ───": {"prefix": "travel", "vname": "Travel Planning Lounge"},
    "🎪 ─── EVENT & POP HUNTER ───": {"prefix": "event", "vname": "Event Coordination Room"},
    "🐾 ─── PETS & ANIMAL CARE ───": {"prefix": "pets", "vname": "Pet Lovers Lounge"},
    "🎥 ─── MOVIES & SHOWS ───": {"prefix": "movies", "vname": "Movie Watch Room"},
    "🛋️ ─── ROOM SETUP & DIY ───": {"prefix": "diy", "vname": "DIY Workshop Voice"}
}

@bot.event
async def on_ready():
    print(f"✅ Bot Berhasil Login Sebagai: {bot.user.name}")
    print("Ketik '!build_super_server' di server Discord untuk memulai perakitan.")

@bot.command()
@commands.has_permissions(administrator=True)
async def build_super_server(ctx):
    guild = ctx.guild
    new_server_name = "Zenith Genesis Society [ZGSX]"

    await ctx.send(f"🚀 **MEMULAI PROSES PERAKITAN SUPER SERVER: {new_server_name}**")
    
    # ---------------------------------------------------------
    # TAHAP 1: UBAH NAMA SERVER & HAPUS SEMUA CHANNEL LAMA (AUTO-NUKE)
    # ---------------------------------------------------------
    try:
        await guild.edit(name=new_server_name)
        await ctx.send("📝 Nama server berhasil diubah!")
    except Exception as e:
        print(f"Gagal ubah nama server: {e}")

    await ctx.send("🧹 **Menghapus seluruh channel lama... (Mohon tunggu)**")
    for channel in guild.channels:
        try:
            await channel.delete()
            await asyncio.sleep(0.2) # Jeda singkat agar tidak terkena Rate Limit Discord
        except Exception as e:
            print(f"Gagal menghapus {channel.name}: {e}")

    # ---------------------------------------------------------
    # TAHAP 2: GENERATE CORE & INFORMATION CHANNELS
    # ---------------------------------------------------------
    for cat_name, channels in CORE_STRUCTURE.items():
        category = await guild.create_category(cat_name)
        for ch_name, ch_type in channels:
            if ch_type == "text":
                await guild.create_text_channel(ch_name, category=category)
            elif ch_type == "voice":
                await guild.create_voice_channel(ch_name, category=category, user_limit=0)
            await asyncio.sleep(0.2)

    # ---------------------------------------------------------
    # TAHAP 3: GENERATE 20 MEGA-KATEGORI HOBI (COMPLETE ECOSYSTEM)
    # ---------------------------------------------------------
    for cat_name, data in HOBBY_MASTER.items():
        category = await guild.create_category(cat_name)
        p = data["prefix"]
        v_name = data["vname"]

        # Text Channels (Chat, Database, Showcase)
        await guild.create_text_channel(f"💬︱{p}-chat", category=category)
        await guild.create_text_channel(f"📂︱{p}-database", category=category)
        await guild.create_text_channel(f"🎯︱{p}-showcase", category=category)
        
        # Forum Channel (Jika server tidak mendukung forum, fallback ke text channel)
        try:
            await guild.create_forum(f"📌︱{p}-forum", category=category)
        except Exception:
            await guild.create_text_channel(f"📌︱{p}-forum-threads", category=category)

        # 2 Voice Channels (Unlimited Users)
        await guild.create_voice_channel(f"🔊 {v_name} #1", category=category, user_limit=0)
        await guild.create_voice_channel(f"🔊 {v_name} #2", category=category, user_limit=0)
        
        await asyncio.sleep(0.3)

    print("✨ PERAKITAN SUPER SERVER SELESAI DENGAN SEMPURNA!")

# MASUKKAN TOKEN BOT KAMU DI DALAM TANDA PETIK DI BAWAH INI
#bot.run("MTU1Mjc3NzM0MDQ4Mjg3OTUyOQ.Gy3ozA.yWpkskXsFQY1QQt5U0fEwGNqs1x1TTK3-1m1iM")