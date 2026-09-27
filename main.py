import discord
from discord.ext import commands
import asyncio
import sys

# -------------------------------------------------------------
# 1. BOT CONFIGURATION & INTENTS
# -------------------------------------------------------------
intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.messages = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents, help_command=None)
TOKEN = "MTU1Mjc3NzM0MDQ4Mjg3OTUyOQ.Gy3ozA.yWpkskXsFQY1QQt5U0fEwGNqs1x1TTK3-1m1iM"

# -------------------------------------------------------------
# 2. MODULE LOADER (CORE DEPLOYER & ZENITH SYSTEM)
# -------------------------------------------------------------
@bot.event
async def setup_hook():
    print("\n⚙️  [SYSTEM] Memulai pemuatan modul internal...")

    # Load Module 1: ZGSX Core Deployer (Server Setup & Deployment)
    try:
        import zgsx_core_deployer
        # Mendaftarkan command dari core deployer jika menggunakan fungsi setup
        if hasattr(zgsx_core_deployer, "setup_core_commands"):
            await zgsx_core_deployer.setup_core_commands(bot)
        print("  ├─ 🟢 [CORE] Module 'zgsx_core_deployer' terhubung!")
    except Exception as e:
        print(f"  ├─ 🔴 [CORE ERROR] Gagal memuat zgsx_core_deployer: {e}")

    # Load Module 2: Zenith Features (RPG, Economy, Minigames & Utility)
    try:
        from zenith_features import setup_zenith_commands
        await setup_zenith_commands(bot)
        print("  └─ 🟢 [ZENITH] Module 'zenith_features' terhubung!")
    except Exception as e:
        print(f"  └─ 🔴 [ZENITH ERROR] Gagal memuat zenith_features: {e}")


# -------------------------------------------------------------
# 3. STARTUP BANNER & SYSTEM MONITOR
# -------------------------------------------------------------
def print_feature_overview():
    print("\n" + "─" * 60)
    print(" ✨ ZENITH GENESIS — FITUR TERBARU")
    print(" ⚔️  RPG      : !hunt [monster], !party, !contract, !explore, !king, !monster <nama>")
    print("               !leaderboard [hr|wealth|hunts|achievements|titles|crowns|overall]")
    print("               !achievements [system] [halaman] — 50 achievement per sistem")
    print("               !use Potion|Mega Potion|Max Potion|Regen Potion — Regen: 5 HP × 5 ronde")
    print(" 🛡️  Gear     : !craft_equipment search, !equip, !upgrade, !meal, !camp, !quest_board")
    print(" 💰 Ekonomi  : !shop [kategori], !buy, !mine, !bank, !deposit, !withdraw, !give, !rob")
    print(" 🍜 Warung   : !warung recipes/shop/buy/cook/menu/orders, !order, !eat")
    print(" 🏪 Market   : !auction_start <nama item> <harga>, !bid <jumlah>, !booth")
    print(" 🐾 Pet      : !adopt_pet, !feed_pet, !pet_profile, !pet_feed, !pet_groom, !pet_play, !pet_pat")
    print(" 🎨 Simulasi : !garage, !pc, !cafe, !fishfarm, !gym, !workbench")
    print(" 🖥️  Sistem   : !sysadmin status/start/resolve • alerts on/off (admin)")
    print(" 🎲 Games    : !slots, !minesweeper, !drag_race, !billiard, !rps, !coinflip")
    print(" 📜 Lainnya  : !recipes, !cook, !quiz, !title (50k–300k), !zprofile, !cmd")
    print(" 👑 Creator  : !puja, !setoran, !doapencipta, !puja_auto (1 jam/server opt-in)")
    print(" 💡 Gunakan !cmd di Discord untuk panduan argumen lengkap.")
    print(f" 📌 {len(bot.commands)} command tersedia.")
    print("─" * 60 + "\n")


@bot.event
async def on_ready():
    bot.help_command = None

    print("\n" + "=" * 60)
    print("  ███████╗ ██████╗  ███████╗ ██╗  ██╗")
    print("  ╚══███╔╝██╔════╝  ██╔════╝ ╚██╗██╔╝")
    print("    ███╔╝ ██║  ███╗ ███████╗  ╚███╔╝ ")
    print("   ███╔╝  ██║   ██║ ╚════██║  ██╔██╗ ")
    print("  ███████╗╚██████╔╝ ███████║ ██╔╝ ██╗")
    print("  ╚══════╝ ╚═════╝  ╚══════╝ ╚═╝  ╚═╝")
    print("   --- ZENITH GENESIS SOCIETY EXECUTIVE SYSTEM ---")
    print("=" * 60)
    print(f" 🤖 BOT STATUS   : ONLINE & OPERATIONAL")
    print(f" 👤 BOT IDENTITY : {bot.user.name} (ID: {bot.user.id})")
    print(f" 🌐 SERVERS      : Active in {len(bot.guilds)} Guild(s)")
    print("═"*60)
    print(" 📌 ADMIN DEPLOYMENT COMMANDS:")
    print("   ├─ !build_super_server    : Rakit Struktur Kategori & Channel")
    print("   ├─ !setup_roles_and_locks : Buat Hirarki Role & Gembok Info")
    print("   ├─ !send_rules            : Deploy Protocol Embed (Rules)")
    print("   └─ !send_roles            : Deploy Self-Role Button Form")
    print_feature_overview()


# -------------------------------------------------------------
# 4. RUN BOT
# -------------------------------------------------------------
if __name__ == "__main__":
    bot.run(TOKEN)