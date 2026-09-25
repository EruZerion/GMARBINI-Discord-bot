import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

TOKEN = "MTU1Mjc3NzM0MDQ4Mjg3OTUyOQ.Gy3ozA.yWpkskXsFQY1QQt5U0fEwGNqs1x1TTK3-1m1iM"

@bot.event
async def on_ready():
    print(f"✅ GMARBINI Active: {bot.user.name}")
    print("👉 Ketik '!send_rules' di channel #rules-info untuk mengeksekusi.")

@bot.command()
@commands.has_permissions(administrator=True)
async def send_rules(ctx):
    await ctx.message.delete()

    embed = discord.Embed(
        title="🏛️ ZENITH GENESIS SOCIETY [ZGSX] — SERVER PROTOCOLS & CODEX",
        description=(
            "Salam sejahtera. Saya **GMARBINI**, representatif dari **Siryuz Servant**.\n"
            "Selamat datang di **Zenith Genesis Society [ZGSX]**. Server ini dirancang sebagai ruang berkumpul, "
            "berdiskusi, dan berkreasi yang santai namun tetap saling menghormati. "
            "Untuk menjaga kenyamanan bersama tanpa membatasi kebebasan berekspresi, berikut adalah kode etik yang berlaku:\n\n"
            "──────────── **[ BASIC RULES & ETHICS ]** ────────────"
        ),
        color=0x00E5FF
    )

    embed.add_field(
        name="1. Saling Menghormati & Etika Berinteraksi",
        value=(
            "• Bersikaplah sopan dan gunakan tata bahasa yang wajar.\n"
            "• Dilarang keras melakukan tindakan *harassment*, *hate speech*, diskriminasi SARA, maupun provokasi berlebihan.\n"
            "• Beda pendapat itu wajar, namun jaga perdebatan tetap dingin dan berbobot tanpa menyerang pribadi (*no ad hominem*)."
        ),
        inline=False
    )

    embed.add_field(
        name="2. Penggunaan Channel Sesuai Topik",
        value=(
            "• Manfaatkan channel hobi & minat yang tersedia sesuai peruntukannya.\n"
            "• Diskusi seputar Monster Hunter, Gacha, Coding, Anime, dll. dapat dilakukan di channel kategori masing-masing agar obrolan utama tetap teratur.\n"
            "• Gunakan channel `#bot-commands` untuk mengeksekusi perintah bot."
        ),
        inline=False
    )

    embed.add_field(
        name="3. Konten Sensitif & Media (NSFW/Spam)",
        value=(
            "• Dilarang membagikan konten NSFW, gore, atau materi yang melanggar hukum.\n"
            "• Hindari melakukan *spamming* dalam bentuk pesan berulang, pemakaian Emoji masif, maupun *mass ping* (`@everyone` / `@here`).\n"
            "• Kirimkan *link* atau file sesuai dengan konteks obrolan."
        ),
        inline=False
    )

    embed.add_field(
        name="4. Promosi & Transaksi",
        value=(
            "• Dilarang melakukan promosi tak terdistribusi (*self-promotion*) atau membagikan link undangan server lain tanpa izin dari **Tavern Staff** / **Guild Master**.\n"
            "• Segala bentuk transaksi RMT (Real Money Trading) atau jual-beli akun adalah tanggung jawab pribadi."
        ),
        inline=False
    )

    embed.add_field(
        name="5. Moderasi & Otoritas",
        value=(
            "• Keputusan **Tavern Staff** dan **Guild Master** berdasar pada menjaga ketertiban umum.\n"
            "• Jika terjadi kendala, perselisihan, atau terdapat user yang mengganggu, silakan laporkan ke tim Staf."
        ),
        inline=False
    )

    embed.set_footer(
        text="Zenith Genesis Society [ZGSX] • Siryuz Servant Protocol",
        icon_url=bot.user.avatar.url if bot.user.avatar else None
    )

    await ctx.send(embed=embed)
    print("✨ Rules berhasil terkirim!")

#bot.run(TOKEN)