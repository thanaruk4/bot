import discord
from discord.ext import commands
import datetime
import os
from keep_alive import keep_alive

intents = discord.Intents.default()
intents.members = True
intents.voice_states = True
intents.message_content = True

bot = commands.Bot(command_prefix='/', intents=intents)

vc_join_times = {}
vc_total_times = {}

@bot.event
async def on_ready():
    print(f"✅ Bot Online as {bot.user}")
    bot.add_view(VCView())

@bot.event
async def on_voice_state_update(member, before, after):
    if before.channel is None and after.channel is not None:
        vc_join_times[member.id] = datetime.datetime.now()
        print(f"{member.name} เข้าห้องเสียง {after.channel.name}")

    elif before.channel is not None and after.channel is None:
        if member.id in vc_join_times:
            join_time = vc_join_times.pop(member.id)
            duration = (datetime.datetime.now() - join_time).total_seconds()
            vc_total_times[member.id] = vc_total_times.get(member.id, 0) + duration
            print(f"{member.name} ออกจากห้องเสียง {before.channel.name} (อยู่ไป {int(duration)} วินาที)")

    elif before.channel != after.channel:
        if member.id in vc_join_times:
            join_time = vc_join_times[member.id]
            duration = (datetime.datetime.now() - join_time).total_seconds()
            vc_total_times[member.id] = vc_total_times.get(member.id, 0) + duration
        vc_join_times[member.id] = datetime.datetime.now()
        print(f"{member.name} ย้ายจาก {before.channel.name} ไป {after.channel.name}")

class VCView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="เช็คเวลาตัวเอง", style=discord.ButtonStyle.primary, custom_id="vctime_button")
    async def show_vc_time(self, interaction: discord.Interaction, button: discord.ui.Button):
        member = interaction.user
        total_seconds = vc_total_times.get(member.id, 0)

        if member.id in vc_join_times:
            join_time = vc_join_times[member.id]
            total_seconds += (datetime.datetime.now() - join_time).total_seconds()

        hours, remainder = divmod(int(total_seconds), 3600)
        minutes, seconds = divmod(remainder, 60)

        await interaction.response.send_message(
            f"⏰ {member.display_name} คุณได้ใช้เวลากับพวกเรามา {hours} ชั่วโมง {minutes} นาที {seconds} วินาที",
            ephemeral=True
        )

@bot.command()
async def setup_vcbutton(ctx):
    embed = discord.Embed(
        title="ระบบเช็คเวลา",
        description="◟ คลิกเพื่อดูเวลาที่เราได้ใช้ด้วยกัน ◞",
        color=0x2ECC71
    )
    view = VCView()
    await ctx.send(embed=embed, view=view)

@bot.command()
@commands.has_permissions(administrator=True)
async def vctime(ctx, member: discord.Member):
    total_seconds = vc_total_times.get(member.id, 0)

    if member.id in vc_join_times:
        join_time = vc_join_times[member.id]
        total_seconds += (datetime.datetime.now() - join_time).total_seconds()

    hours, remainder = divmod(int(total_seconds), 3600)
    minutes, seconds = divmod(remainder, 60)

    await ctx.send(
        f"⏰ {member.display_name} คุณได้ใช้เวลากับพวกเรามา {hours} ชั่วโมง {minutes} นาที {seconds} วินาที"
    )

keep_alive()

discord_token = os.getenv("DISCORD_TOKEN")
if not discord_token:
    raise ValueError("DISCORD_TOKEN environment variable is not set. Please add your Discord bot token to the Secrets.")

bot.run(discord_token)
