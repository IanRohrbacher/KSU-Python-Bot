#https://discordapp.com/channels/1154151807937957958/1154151808525144107/1308597638681071636

import nextcord
import random
import asyncio
from nextcord.ext import commands

description = "bot"
intents = nextcord.Intents.default()
intents.members = True
intents.message_content = True
intents.presences = True

prefix = "*"

bot = commands.Bot(command_prefix=prefix, description=description, intents=intents)

@bot.event
async def on_message(message):
    if("a" in message.content):
        await message.add_reaction('\U0001F480')
    await bot.process_commands(message)

@bot.event
async def on_ready():
    await bot.change_presence(activity=nextcord.Game(name='\U0001F617'))
    print("Bot is Active")

@bot.command(help="ping")
async def ping(ctx):
    await ctx.send("pong?")

@bot.command(help="random text")
async def text(ctx):
    RESPONSES = [
        "Random Sauce",
        "Epic!",
        "n o",
        '\U0001F49C'
    ]
    msg = random.choice(RESPONSES)
    await ctx.send(msg)

@bot.command(help="who is online?")
async def scan(ctx):
    msg = "Members Online:\n```"
    for member in ctx.guild.members:
        if(member.status == nextcord.Status.online):
            msg += str(member)+"\n"
    msg += '```'
    await ctx.send(msg)

print('Starting Bot')
file = open('token.txt', 'r')
TOKEN = file.read()
bot.run(TOKEN)


