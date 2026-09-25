import discord
from discord.ext import commands
import asyncio
from keep_alive import keep_alive  # Memanggil server Flask agar Render tidak sleep

# -------------------------------------------------------------
# 1. SETUP INTENTS & BOT CLIENT (SHARED TO ALL MODULES)
# -------------------------------------------------------------
intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

TOKEN = "MTU1Mjc3NzM0MDQ4Mjg3OTUyOQ.Gy3ozA.yWpkskXsFQY1QQt5U0fEwGNqs1x1TTK3-1m1iM"

# -------------------------------------------------------------
# 2. IMPORT FITUR DARI FILE-FILE LAIN (LINKING ALL SCRIPTS)
# -------------------------------------------------------------
# Import View dan fungsi dari deploy_roles.py
try:
    from deploy_roles import UnifiedRoleView, send_roles
    # Registrasi command !send_roles ke bot utama
    bot.add_command(send_roles)
    print("✅ Module 'deploy_roles' berhasil terhubung!")
except Exception as e:
    print(f"⚠️ Gagal menghubungkan deploy_roles: {e}")

# Import command dari deploy_rules.py
try:
    from deploy_rules import send_rules
    bot.add_command(send_rules)
    print("✅ Module 'deploy_rules' berhasil terhubung!")
except Exception as e:
    print(f"⚠️ Gagal menghubungkan deploy_rules: {e}")

# Import command dari role_and_channel_locker_2.py
try:
    from role_and_channel_locker_2 import setup_roles_and_locks
    bot.add_command(setup_roles_and_locks)
    print("✅ Module 'role_and_channel_locker_2' berhasil terhubung!")
except Exception as e:
    print(f"⚠️ Gagal menghubungkan role_and_channel_locker_2: {e}")

# Import command dari super_server_builder.py
try:
    from super_server_builder import build_super_server
    bot.add_command(build_super_server)
    print("✅ Module 'super_server_builder' berhasil terhubung!")
except Exception as e:
    print(f"⚠️ Gagal menghubungkan super_server_builder: {e}")

# -------------------------------------------------------------
# 3. EVENT ON_READY (REGISTER VIEWS & STATUS)
# -------------------------------------------------------------
@bot.event
async def on_ready():
    print("=" * 50)
    print(f"🤖 BOT UTAMA GMARBINI ACTIVE: {bot.user.name}")
    print(f"🆔 BOT ID: {bot.user.id}")
    print("=" * 50)
    
    # Mendaftarkan View Button agar interaksi tombol role tetap aktif walau bot restart
    try:
        bot.add_view(UnifiedRoleView())
        print("⚡ UnifiedRoleView (Button Listener) berhasil dirawat/didaftarkan!")
    except NameError:
        pass

    # Status Aktivitas Bot
    await bot.change_presence(
        activity=discord.Game(name="Servant of ZGSX | !build_super_server")
    )

# -------------------------------------------------------------
# 4. RUN KEEP_ALIVE SERVER & START BOT
# -------------------------------------------------------------
if __name__ == "__main__":
    keep_alive()  # Menjalankan Web Server pemancing UptimeRobot
    bot.run(TOKEN)