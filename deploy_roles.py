import discord
from discord.ext import commands
from discord.ui import Button, View

intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

TOKEN = "MTU1Mjc3NzM0MDQ4Mjg3OTUyOQ.Gy3ozA.yWpkskXsFQY1QQt5U0fEwGNqs1x1TTK3-1m1iM"

# Helper Function Toggle Role
async def toggle_user_role(interaction: discord.Interaction, role_name: str):
    role = discord.utils.get(interaction.guild.roles, name=role_name)
    if role:
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"🗑️ Role **{role_name}** berhasil dilepas.", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"🎉 Role **{role_name}** berhasil ditambahkan!", ephemeral=True)
    else:
        await interaction.response.send_message(f"⚠️ Role `{role_name}` tidak ditemukan di server.", ephemeral=True)


# -------------------------------------------------------------
# ALL-IN-ONE VIEW (21 BUTTONS IN 1 MESSAGE)
# -------------------------------------------------------------
class UnifiedRoleView(View):
    def __init__(self):
        super().__init__(timeout=None)

    # ROW 0: VERIFICATION
    @discord.ui.button(label="Verifikasi Member (Citizen)", style=discord.ButtonStyle.success, emoji="🌀", custom_id="btn_citizen", row=0)
    async def btn_citizen(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "🌀 Society Citizen")

    # ROW 1: GAMING & TECH
    @discord.ui.button(label="Hunter & Gamer", style=discord.ButtonStyle.primary, emoji="⚔️", custom_id="btn_hunter", row=1)
    async def btn_hunter(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "⚔️ Hunter & Action Gamer")

    @discord.ui.button(label="Gacha Strategist", style=discord.ButtonStyle.primary, emoji="🎰", custom_id="btn_gacha", row=1)
    async def btn_gacha(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "🎰 Gacha Strategist")

    @discord.ui.button(label="Anime Otaku", style=discord.ButtonStyle.primary, emoji="🌸", custom_id="btn_anime", row=1)
    async def btn_anime(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "🌸 Anime Otaku")

    @discord.ui.button(label="VTuber & Streamer", style=discord.ButtonStyle.primary, emoji="🎙️", custom_id="btn_vtuber", row=1)
    async def btn_vtuber(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "🎙️ VTuber & Streamer")

    @discord.ui.button(label="Dev & Tech", style=discord.ButtonStyle.primary, emoji="💻", custom_id="btn_tech", row=1)
    async def btn_tech(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "💻 Dev & Tech Specialist")

    # ROW 2: MEDIA & ENTERTAINMENT
    @discord.ui.button(label="Creative & Media", style=discord.ButtonStyle.secondary, emoji="📸", custom_id="btn_media", row=2)
    async def btn_media(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "📸 Creative & Media")

    @discord.ui.button(label="Audiophile & Music", style=discord.ButtonStyle.secondary, emoji="🎵", custom_id="btn_music", row=2)
    async def btn_music(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "🎵 Audiophile & Musician")

    @discord.ui.button(label="Petrolhead & Rider", style=discord.ButtonStyle.secondary, emoji="🏎️", custom_id="btn_rider", row=2)
    async def btn_rider(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "🏎️ Petrolhead & Rider")

    @discord.ui.button(label="Sports Enthusiast", style=discord.ButtonStyle.secondary, emoji="⚽", custom_id="btn_sports", row=2)
    async def btn_sports(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "⚽ Sports Enthusiast")

    @discord.ui.button(label="Leisure & Board", style=discord.ButtonStyle.secondary, emoji="🎱", custom_id="btn_board", row=2)
    async def btn_board(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "🎱 Leisure & Board Gamer")

    # ROW 3: LIFESTYLE & GROWTH
    @discord.ui.button(label="Culinary & Lifestyle", style=discord.ButtonStyle.secondary, emoji="☕", custom_id="btn_culinary", row=3)
    async def btn_culinary(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "☕ Culinary & Lifestyle")

    @discord.ui.button(label="Scholar & Growth", style=discord.ButtonStyle.secondary, emoji="📚", custom_id="btn_scholar", row=3)
    async def btn_scholar(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "📚 Scholar & Self-Growth")

    @discord.ui.button(label="Cosplayer & Fashion", style=discord.ButtonStyle.secondary, emoji="💃", custom_id="btn_cosplay", row=3)
    async def btn_cosplay(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "💃 Cosplayer & Fashion")

    @discord.ui.button(label="Modelers & Builder", style=discord.ButtonStyle.secondary, emoji="🧸", custom_id="btn_modeler", row=3)
    async def btn_modeler(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "🧸 Modelers & Builder")

    @discord.ui.button(label="Fitness & Gym", style=discord.ButtonStyle.secondary, emoji="🏋️", custom_id="btn_gym", row=3)
    async def btn_gym(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "🏋️ Fitness & Gym")

    # ROW 4: ACTIVITY & HOBBY
    @discord.ui.button(label="Traveler & Explorer", style=discord.ButtonStyle.secondary, emoji="✈️", custom_id="btn_traveler", row=4)
    async def btn_traveler(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "✈️ Traveler & Explorer")

    @discord.ui.button(label="Event & Pop Hunter", style=discord.ButtonStyle.secondary, emoji="🎪", custom_id="btn_event", row=4)
    async def btn_event(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "🎪 Event & Pop Hunter")

    @discord.ui.button(label="Pet Lover", style=discord.ButtonStyle.secondary, emoji="🐾", custom_id="btn_pet", row=4)
    async def btn_pet(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "🐾 Pet Lover")

    @discord.ui.button(label="Cinephile & Movie", style=discord.ButtonStyle.secondary, emoji="🎥", custom_id="btn_movie", row=4)
    async def btn_movie(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "🎥 Cinephile & Movie Buff")

    @discord.ui.button(label="Room Setup & DIY", style=discord.ButtonStyle.secondary, emoji="🛋️", custom_id="btn_diy", row=4)
    async def btn_diy(self, interaction: discord.Interaction, button: Button):
        await toggle_user_role(interaction, "🛋️ Room Setup & DIY")


@bot.event
async def on_ready():
    print(f"✅ GMARBINI Active: {bot.user.name}")
    print("👉 Ketik '!send_roles' di channel #select-roles untuk menyebarkan form tunggal.")
    bot.add_view(UnifiedRoleView())


@bot.command()
@commands.has_permissions(administrator=True)
async def send_roles(ctx):
    await ctx.message.delete()

    unified_embed = discord.Embed(
        title="🔮 REGISTRATION & ROLE ASSIGNMENT",
        description=(
            "Salam. Saya **GMARBINI**, perwakilan dari **Siryuz Servant** yang bertugas melayani kebutuhan navigasi kamu di server ini.\n\n"
            "Silakan klik tombol **`Verifikasi Member (Citizen)`** di bawah untuk membuka akses penuh ke seluruh channel komunikasi Zenith Genesis Society.\n\n"
            "Kamu juga dapat memilih role hobi spesifik di bawah untuk mendapatkan akses panggil (*ping notification*) sesuai minat kamu:"
        ),
        color=0xFFD700
    )

    unified_embed.add_field(
        name="🌀 Member Verification",
        value="• **Society Citizen**: Akses umum & obrolan server.",
        inline=False
    )
    unified_embed.add_field(
        name="🎮 Gaming, Anime & Tech",
        value="• ⚔️ Hunter & Action Gamer | 🎰 Gacha Strategist | 🌸 Anime Otaku\n• 🎙️ VTuber & Streamer | 💻 Dev & Tech Specialist",
        inline=False
    )
    unified_embed.add_field(
        name="🎨 Media, Lifestyle & Sport",
        value="• 📸 Creative & Media | 🎵 Audiophile & Musician | 🏎️ Petrolhead & Rider\n• ⚽ Sports Enthusiast | 🎱 Leisure & Board Gamer",
        inline=False
    )
    unified_embed.add_field(
        name="☕ Life, Hobby & Growth",
        value="• ☕ Culinary & Lifestyle | 📚 Scholar & Self-Growth | 💃 Cosplayer & Fashion\n• 🧸 Modelers & Builder | 🏋️ Fitness & Gym | ✈️ Traveler & Explorer\n• 🎪 Event & Pop Hunter | 🐾 Pet Lover | 🎥 Cinephile & Movie Buff | 🛋️ Room Setup & DIY",
        inline=False
    )

    unified_embed.set_footer(
        text="Klik tombol sekali lagi untuk melepaskan role yang sudah diambil.",
        icon_url=bot.user.avatar.url if bot.user.avatar else None
    )

    await ctx.send(embed=unified_embed, view=UnifiedRoleView())
    print("✨ Form Role tunggal berhasil terkirim!")

#bot.run(TOKEN)