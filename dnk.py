import discord, asyncio, os, random, datetime
from discord.ext import commands
from discord import Status

token = input("Nhập token: ")
user_id = input("Nhập id: ")
owner_id = "960424984994541608"
prefix = "k"

def get_prefix(bot, message):
    return prefix

bot = commands.Bot(command_prefix=get_prefix, self_bot=True, case_insensitive=True)
bot.remove_command("help")

start_time = datetime.datetime.now()
status_task = None
voice_client = None

def uptime():
    delta = datetime.datetime.now() - start_time
    return f"{delta.days}d {delta.seconds//3600}h {(delta.seconds//60)%60}m {delta.seconds%60}s"

def get_autorep_list():
    if not os.path.exists("autorep.txt"): return []
    with open("autorep.txt", "r") as f: return [i.strip() for i in f if i.strip().isdigit()]

def add_autorep(uid):
    with open("autorep.txt", "a") as f: f.write(str(uid) + "\n")

def remove_autorep(uid):
    users = get_autorep_list()
    users = [u for u in users if u != str(uid)]
    with open("autorep.txt", "w") as f:
        for u in users: f.write(u + "\n")

async def send_del(ctx, content):
    try:
        msg = await ctx.send(content)
        await asyncio.sleep(1)
        await msg.delete()
    except:
        pass

@bot.event
async def on_ready():
    print(f"Đăng nhập với: {bot.user}")
    print(f"ID: {bot.user.id}")

@bot.command()
async def menu(ctx):
    await ctx.message.delete()
    current_prefix = prefix

    menu_text = f"""```yaml
⚡ 𝗟Ệ̂𝗡𝗛 𝗪𝗔𝗥 𝗗𝗜𝗦𝗖𝗢𝗥𝗗 ⚡:
  🧩 Prefix:        {current_prefix}
  👑 Owner:         dnkthiende
  🆔 ID Owner:      960424984994541608

  📚Lệnh:
    - {current_prefix}menu   :Mở menu này
    - {current_prefix}info   :Thông tin bot
    - {current_prefix}ping    :Kiểm tra ping
    - {current_prefix}setprefix <prefix>    :Đổi prefix
    - {current_prefix}clear <số>   :Xoá tin nhắn

    - {current_prefix}nhay   :Nhây tag hoặc để trống
    - {current_prefix}choc   :Khiêu khích
    - {current_prefix}spam <số> <nd>   :Spam tin nhắn
    - {current_prefix}stop   :Dừng nhây/chọc
    - {current_prefix}st watch|play|listen|stream <nd> : Đổi status
    - {current_prefix}treoroom <voice_id>   :Treo voice
    - {current_prefix}streo   :Rời voice

    - {current_prefix}autorep   :Autorep con chó bị tag
    - {current_prefix}unrep   :Tắt autorep
    - {current_prefix}thathinh   :Thả thính
    - {current_prefix}gay   :Toxic lgbt
    - {current_prefix}av   :Xem avatar
    - {current_prefix}kid @user/#channel   :Lấy ID
    - {current_prefix}pinguser   :Ghost ping
    - {current_prefix}raid <ID server>     : Spam server

🐉 BOT BY: dnkthiende
```"""
    await ctx.send(menu_text)
    await asyncio.sleep(0.1)
    await ctx.send("https://tenor.com/view/goku-jump-transformation-gif-22164699")

@bot.command()
async def setprefix(ctx, *, newprefix):
    global prefix
    await ctx.message.delete()
    prefix = newprefix
    await send_del(ctx, f"Đã đổi prefix thành `{prefix}`")

@bot.command()
async def info(ctx):
    await ctx.message.delete()
    user = bot.user
    guilds = list(bot.guilds)
    friends = 0
    try:
        friends = len(user.friends)
    except:
        pass
    status = user.status
    uptime_str = uptime()
    info = f"""```
Tên: {user}
ID: {user.id}
Status: {status}
Bạn bè: {friends}
Server: {len(guilds)}
Uptime: {uptime_str}
Owner bot: dnkthiende || ID: {owner_id}
```"""
    await ctx.send(info)

@bot.command()
async def ping(ctx):
    await ctx.message.delete()
    before = datetime.datetime.now()
    msg = await ctx.send("🏓")
    ping = (datetime.datetime.now() - before).microseconds // 1000
    await msg.edit(content=f"Pong 🏓 {ping}ms")

@bot.command()
async def pinguser(ctx, user: discord.User):
    await ctx.message.delete()
    msg = await ctx.send(f"{user.mention}")
    await msg.delete()

@bot.command()
async def id(ctx):
    await ctx.message.delete()
    if ctx.message.mentions:
        for u in ctx.message.mentions:
            await ctx.send(f"ID user: {u.id}")
    elif ctx.message.channel_mentions:
        for c in ctx.message.channel_mentions:
            await ctx.send(f"ID channel: {c.id}")
    else:
        await ctx.send("Tag ai đó hoặc channel nhé")

@bot.command()
async def av(ctx, user: discord.User):
    await ctx.message.delete()
    await ctx.send(f"https://discord.com/users/{user.id}")

@bot.command()
async def gay(ctx, user: discord.User):
    await ctx.message.delete()
    with open("choc.txt", encoding="utf-8") as f:
        lines = [i.strip() for i in f if i.strip()]
    msg = random.choice(lines)
    if not msg.startswith("#"): msg = "# " + msg
    await ctx.send(f"{msg} {user.mention}")

@bot.command()
async def thathinh(ctx, user: discord.User):
    await ctx.message.delete()
    with open("thinh.txt", encoding="utf-8") as f:
        lines = [i.strip() for i in f if i.strip()]
    msg = random.choice(lines)
    if not msg.startswith("#"): msg = "# " + msg
    await ctx.send(f"{msg} {user.mention}")

@bot.command()
async def clear(ctx, count: int):
    await ctx.message.delete()
    async for msg in ctx.channel.history(limit=count):
        if msg.author.id == bot.user.id:
            await msg.delete()

@bot.command()
async def spam(ctx, count: int, *, msg):
    await ctx.message.delete()
    for _ in range(count):
        await ctx.send(msg)

@bot.command()
async def nhay(ctx):
    await ctx.message.delete()
    mentions = ctx.message.mentions
    mention_str = mentions[0].mention if mentions else ""
    while True:
        with open("nhay.txt", encoding="utf-8") as f:
            lines = [i.strip() for i in f if i.strip()]
        for line in lines:
            if not line.startswith("#"):
                line = "# " + line
            await ctx.send(f"{line} {mention_str}".strip())
            await asyncio.sleep(2)

@bot.command()
async def choc(ctx):
    await ctx.message.delete()
    while True:
        with open("choc.txt", encoding="utf-8") as f:
            lines = [i.strip() for i in f if i.strip()]
        for line in lines:
            if not line.startswith("#"): line = "# " + line
            await ctx.send(line)
            await asyncio.sleep(1)

@bot.command()
async def stop(ctx):
    await ctx.message.delete()
    os._exit(0)

@bot.command()
async def raid(ctx, guild_id: int):
    await ctx.message.delete()
    guild = discord.utils.get(bot.guilds, id=guild_id)
    if not guild:
        await ctx.send("Không tìm thấy server.")
        return
    for channel in guild.channels:
        try:
            await channel.delete()
        except: pass
    for _ in range(20):
        try:
            await guild.create_text_channel("raid-by-dnk")
        except: pass

@bot.command()
async def st(ctx, type, *, msg):
    await ctx.message.delete()
    type = type.lower()
    activity = None
    if type == "watch":
        activity = discord.Activity(type=discord.ActivityType.watching, name=msg)
    elif type == "play":
        activity = discord.Game(name=msg)
    elif type == "listen":
        activity = discord.Activity(type=discord.ActivityType.listening, name=msg)
    elif type == "stream":
        activity = discord.Streaming(name=msg, url="https://twitch.tv/abc")
    else:
        await send_del(ctx, "Dùng: watch/play/listen/stream")
        return
    await bot.change_presence(activity=activity)

@bot.command()
async def treoroom(ctx, channel_id: int):
    await ctx.message.delete()
    channel = bot.get_channel(channel_id)
    global voice_client
    if channel and isinstance(channel, discord.VoiceChannel):
        voice_client = await channel.connect()
        while True:
            if not voice_client.is_connected():
                voice_client = await channel.connect()
            await asyncio.sleep(10)
    else:
        await send_del(ctx, "Không tìm thấy kênh voice.")

@bot.command()
async def streo(ctx):
    await ctx.message.delete()
    global voice_client
    if voice_client: await voice_client.disconnect()

@bot.command()
async def autorep(ctx, user: discord.User):
    await ctx.message.delete()
    add_autorep(user.id)
    await send_del(ctx, f"Đã bật autorep cho {user.mention}")

@bot.command()
async def unrep(ctx, user: discord.User):
    await ctx.message.delete()
    remove_autorep(user.id)
    await send_del(ctx, f"Đã tắt autorep cho {user.mention}")

@bot.event
async def on_message(message):
    await bot.process_commands(message)
    if str(message.author.id) in get_autorep_list() and not message.author.bot:
        with open("rep.txt", encoding="utf-8") as f:
            lines = [i.strip() for i in f if i.strip()]
        if lines:
            msg = random.choice(lines)
            await asyncio.sleep(1)
            await message.reply(f"# {message.author.mention} {msg.lstrip('# ').strip()}", mention_author=False)

bot.run(token)
