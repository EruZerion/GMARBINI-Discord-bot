import discord
from discord.ext import commands
import asyncio

intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# -------------------------------------------------------------
# 1. KONFIGURASI HAK AKSES (PERMISSIONS)
# -------------------------------------------------------------
# Access total untuk Owner & Bot Utama (GMARBINI)
ADMIN_PERMS = discord.Permissions(administrator=True)

# Access moderasi untuk Staff (Kick, Ban, Mute, Hapus Chat - TANPA ADMIN)
STAFF_PERMS = discord.Permissions(
    view_channel=True, send_messages=True, manage_messages=True,
    kick_members=True, ban_members=True, moderate_members=True,
    manage_threads=True, mute_members=True, deafen_members=True,
    move_members=True, read_message_history=True, attach_files=True, embed_links=True
)

# Access member standar (Chat, Voice, Media - DILARANG @everyone)
MEMBER_PERMS = discord.Permissions(
    view_channel=True, send_messages=True, read_message_history=True,
    attach_files=True, embed_links=True, use_external_emojis=True,
    add_reactions=True, connect=True, speak=True, use_voice_activation=True,
    mention_everyone=False
)

# Access Role Pemisah / Pembatas
DIVIDER_PERMS = discord.Permissions(view_channel=True, read_message_history=True)

# -------------------------------------------------------------
# 2. DAFTAR ROLE TERSTRUKTUR (BAWAH KE ATAS)
# -------------------------------------------------------------
ROLES_TO_CREATE = [
    # 1. MEMBER BASE
    {"name": "🌀 Society Citizen", "color": 0x95A5A6, "hoist": True, "mention": False, "perms": MEMBER_PERMS},
    {"name": "════ COMMUNITY ═════", "color": 0x2C2F33, "hoist": False, "mention": False, "perms": DIVIDER_PERMS},

    # 2. 20 HOBBY ROLES
    {"name": "🛋️ Room Setup & DIY", "color": 0x95A5A6, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "🎥 Cinephile & Movie Buff", "color": 0xC0392B, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "🐾 Pet Lover", "color": 0xF39C12, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "🎪 Event & Pop Hunter", "color": 0x8E44AD, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "✈️ Traveler & Explorer", "color": 0x2980B9, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "🏋️ Fitness & Gym", "color": 0x27AE60, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "🧸 Modelers & Builder", "color": 0x7F8C8D, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "💃 Cosplayer & Fashion", "color": 0xEA4C89, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "📚 Scholar & Self-Growth", "color": 0x34495E, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "☕ Culinary & Lifestyle", "color": 0xE74C3C, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "🎱 Leisure & Board Gamer", "color": 0x16A085, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "⚽ Sports Enthusiast", "color": 0x2ECC71, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "🏎️ Petrolhead & Rider", "color": 0xD35400, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "🎵 Audiophile & Musician", "color": 0x1F8B4C, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "📸 Creative & Media", "color": 0x9B59B6, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "💻 Dev & Tech Specialist", "color": 0x3498DB, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "🎙️ VTuber & Streamer", "color": 0x1ABC9C, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "🌸 Anime Otaku", "color": 0xFF69B4, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "🎰 Gacha Strategist", "color": 0xF1C40F, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "⚔️ Hunter & Action Gamer", "color": 0xE67E22, "hoist": False, "mention": True, "perms": MEMBER_PERMS},
    {"name": "════ HOBBY INTERESTS ═══", "color": 0x2C2F33, "hoist": False, "mention": False, "perms": DIVIDER_PERMS},

    # 3. SPECIAL & VIP
    {"name": "⭐ Genesis Elite", "color": 0xE91E63, "hoist": True, "mention": True, "perms": MEMBER_PERMS},
    {"name": "════ VIP & SPECIAL ════", "color": 0x2C2F33, "hoist": False, "mention": False, "perms": DIVIDER_PERMS},

    # 4. STAFF, SPECIAL BOT, & MANAGEMENT
    {"name": "🤖 Automaton", "color": 0x7289DA, "hoist": True, "mention": False, "perms": MEMBER_PERMS},
    {"name": "🛡️ Tavern Staff", "color": 0xE74C3C, "hoist": True, "mention": True, "perms": STAFF_PERMS},
    {"name": "⚜️ Siryuz Servant", "color": 0x00E5FF, "hoist": True, "mention": True, "perms": ADMIN_PERMS}, # Special Bot GMARBINI
    {"name": "👑 Guild Master", "color": 0xFFD700, "hoist": True, "mention": True, "perms": ADMIN_PERMS}
]

@bot.event
async def on_ready():
    print(f"✅ Bot Configurator Active: {bot.user.name}")
    print("Ketik '!setup_roles_and_locks' di Discord untuk eksekusi.")

@bot.command()
@commands.has_permissions(administrator=True)
async def setup_roles_and_locks(ctx):
    guild = ctx.guild

    await ctx.send("🧹 **[1/3] Membersihkan role bawaan/lama... (Channel tidak akan disentuh)**")
    for role in guild.roles:
        if role.name != "@everyone" and not role.managed and role < guild.me.top_role:
            try:
                await role.delete()
                await asyncio.sleep(0.15)
            except Exception as e:
                print(f"Gagal hapus role: {e}")

    await ctx.send("👑 **[2/3] Membangun Hirarki Role lengkap dengan Hak Akses...**")
    role_map = {}
    for rdata in ROLES_TO_CREATE:
        try:
            role_obj = await guild.create_role(
                name=rdata["name"],
                color=discord.Color(rdata["color"]),
                hoist=rdata["hoist"],
                mentionable=rdata["mention"],
                permissions=rdata["perms"]
            )
            role_map[rdata["name"]] = role_obj
            await asyncio.sleep(0.2)
        except Exception as e:
            print(f"Gagal membuat role {rdata['name']}: {e}")

    # Set Default Permissions untuk @everyone
    await guild.default_role.edit(permissions=discord.Permissions(
        view_channel=True, read_message_history=True, send_messages=True, connect=True, speak=True, mention_everyone=False
    ))

    await ctx.send("🔒 **[3/3] Menerapkan Sistem Gembok (Read-Only) pada Channel Informasi...**")

    # PERMISSION OVERWRITE UNTUK CHANNEL YANG DIGEMBOK
    read_only_rules = {
        guild.default_role: discord.PermissionOverwrite(send_messages=False, add_reactions=True),
        role_map.get("🌀 Society Citizen"): discord.PermissionOverwrite(send_messages=False, add_reactions=True),
        role_map.get("🛡️ Tavern Staff"): discord.PermissionOverwrite(send_messages=True, embed_links=True, attach_files=True, mention_everyone=True),
        role_map.get("⚜️ Siryuz Servant"): discord.PermissionOverwrite(send_messages=True, embed_links=True, attach_files=True),
        role_map.get("👑 Guild Master"): discord.PermissionOverwrite(send_messages=True, embed_links=True, attach_files=True)
    }
    
    clean_rules = {k: v for k, v in read_only_rules.items() if k is not None}

    # Kata kunci nama channel yang otomatis dikunci/digembok dari member biasa
    target_keywords = ["welcome", "rules", "announcement", "directory", "select-roles", "pengumuman", "info"]

    locked_count = 0
    for ch in guild.text_channels:
        if any(key in ch.name.lower() for key in target_keywords):
            await ch.edit(overwrites=clean_rules)
            locked_count += 1
            print(f"🔒 Channel {ch.name} berhasil dikunci!")
            await asyncio.sleep(0.2)

    await ctx.send(f"✨ **SELESAI!** {len(role_map)} Role telah dibuat & {locked_count} Channel Informasi telah digembok (Read-Only)!")

#bot.run("MTU1Mjc3NzM0MDQ4Mjg3OTUyOQ.Gy3ozA.yWpkskXsFQY1QQt5U0fEwGNqs1x1TTK3-1m1iM")