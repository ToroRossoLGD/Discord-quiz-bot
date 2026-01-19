import discord
from discord.ext import commands
import mysql.connector
import random
import os
import asyncio

TOKEN = os.getenv('DISCORD_TOKEN')
DB_HOST = os.getenv('DB_HOST', 'db')
DB_USER = os.getenv('DB_USER', 'root')
DB_PASS = os.getenv('DB_PASS', 'rootpass')
DB_NAME = os.getenv('DB_NAME', 'quizbot')

import time

for i in range(10):  
    try:
        db_conn = mysql.connector.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASS,
            database=DB_NAME
        )
        print("✅ MySQL konekcija uspešna!")
        break
    except mysql.connector.Error as err:
        print(f"❌ Povezivanje nije uspelo ({err}), pokušavam ponovo...")
        time.sleep(5)
else:
    print("❌ Nije moguće povezati se na MySQL posle više pokušaja.")
    exit(1)

cursor = db_conn.cursor(dictionary=True)


intents = discord.Intents.default()
intents.message_content = True
intents.reactions = True
intents.members = True  

bot = commands.Bot(command_prefix='!', intents=intents, partials = ["MESSAGE", "CHANNEL", "REACTION"])



active_quizzes = {}  
EMOJI_MAP = {
    "1️⃣": 0,
    "2️⃣": 1,
    "3️⃣": 2,
    "4️⃣": 3
}

@bot.event
async def on_ready():
    print(f'Bot je online kao {bot.user}')

async def odrzi_rundu(ctx, user_ids, broj_pitanja=40):
    cursor.execute("SELECT * FROM questions ORDER BY RAND() LIMIT %s", (broj_pitanja,))
    pitanja = cursor.fetchall()
    random.shuffle(pitanja)

    for i, q in enumerate(pitanja, start=1):
        options = [q['option1'], q['option2'], q['option3'], q['option4']]
        random.shuffle(options)
        correct_index = options.index(q[f'option{q["correct_option"]}'])

        msg = f"**Pitanje {i}/{broj_pitanja}:** {q['question_text']}\n"
        

        for idx, opt in enumerate(options):
            msg += f"{idx+1}. {opt}\n"
        msg += "\nOdgovorite reakcijom(1-4). Imate 15 sekundi!"
        for user_id in user_ids:
            try:
                user = await bot.fetch_user(user_id) 
            except discord.Forbidden:
                    await ctx.send(f"<@{user_id}> nema otvorene DM poruke. Preskačemo ih.")
            except Exception as e:
                print(f"DM greška za {user_id}: {e}")



        def check(m):
            return (
        isinstance(m.channel, discord.DMChannel)
        and m.author.id in user_ids
        and m.content.isdigit()
        and 1 <= int(m.content) <= 4
            )


        answers = {}
        timeout = 20

        dm_messages = {}


        for user_id in user_ids:
            user = await bot.fetch_user(user_id)
            if not user:
                continue
            try:
                dm = await user.send(msg)
                dm_messages[user_id] = dm
                for emoji in EMOJI_MAP.keys():
                    await dm.add_reaction(emoji)
            except discord.Forbidden:
                await ctx.send(f"<@{user_id}> nema otvorene DM poruke.")

        def reaction_check(reaction, user):
            return (
                user.id in user_ids
                and reaction.message.id == dm_messages.get(user.id).id
                and str(reaction.emoji) in EMOJI_MAP
                and user.id not in answers
            )

        start = asyncio.get_event_loop().time()

        while (asyncio.get_event_loop().time() - start) < timeout:
            try:
                reaction, user = await bot.wait_for(
                    "reaction_add",
                    timeout=timeout - (asyncio.get_event_loop().time() - start),
                    check=reaction_check
                )
                answers[user.id] = EMOJI_MAP[str(reaction.emoji)]
            except asyncio.TimeoutError:
                break


        for user_id in user_ids:
            if user_id in answers and answers[user_id] == correct_index:
                cursor.execute("SELECT points FROM scores WHERE user_id=%s", (str(user_id),))
                user = cursor.fetchone()
                if user:
                    cursor.execute("UPDATE scores SET points = points + 1 WHERE user_id=%s", (str(user_id),))
                else:
                    cursor.execute("INSERT INTO scores (user_id, points) VALUES (%s, 1)", (str(user_id),))
                db_conn.commit()
                await ctx.send(f"<@{user_id}> Tačan odgovor!")
            else:
                await ctx.send(f"<@{user_id}> Netačan odgovor! Tačan odgovor je: {correct_index+1}. {options[correct_index]}")

    await ctx.send("Runda je završena! Evo trenutnog leaderboard-a:")
    await prikazi_leaderboard(ctx)

async def prikazi_leaderboard(ctx):
    cursor.execute("SELECT user_id, points FROM scores ORDER BY points DESC LIMIT 10")
    top = cursor.fetchall()
    msg = "**Leaderboard:**\n"
    for i, user in enumerate(top, start=1):
        msg += f"{i}. <@{user['user_id']}> - {user['points']} poena\n"
    await ctx.send(msg)

@bot.command()
async def startquiz(ctx):
    cursor.execute("DELETE FROM scores")
    db_conn.commit()
    if ctx.channel.id in active_quizzes:
        await ctx.send("Kviz je već aktivan u ovom kanalu!")
        return

    await ctx.send("Kviz počinje! Upisivanjem bilo čega se prijavljujete za kviz. Imate 10 sekundi!")

    user_ids = set()
    start = asyncio.get_event_loop().time()
    while (asyncio.get_event_loop().time() - start) < 10:
        try:
            msg = await bot.wait_for('message', check=lambda m: m.channel==ctx.channel and not m.author.bot, timeout=10 - (asyncio.get_event_loop().time() - start))
            user_ids.add(msg.author.id)
            user_ids.discard(bot.user.id)
        except asyncio.TimeoutError:
            break

    if not user_ids:
        await ctx.send("Niko se nije prijavio. Kviz otkazan.")
        return

    task = bot.loop.create_task(odrzi_rundu(ctx, user_ids, broj_pitanja=40))
    active_quizzes[ctx.channel.id] = task
    await task
    del active_quizzes[ctx.channel.id]

@bot.command()
async def poeni(ctx):
    cursor.execute("SELECT points FROM scores WHERE user_id=%s", (str(ctx.author.id),))
    user = cursor.fetchone()
    points = user['points'] if user else 0
    await ctx.send(f"{ctx.author.mention}, imaš {points} poena.")

@bot.command()
async def leaderboard(ctx):
    await prikazi_leaderboard(ctx)

bot.run(TOKEN)
