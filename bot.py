import discord
import httpx
from utils import  get_env_var
import os

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

COMMANDS = {
    "!test": ("GET", "/"),
    "!quote": ("GET", f"/{get_env_var("QUOTE")}"),         # maps command → your API endpoint
    "!weather": ("GET", "/weather"),   # add more as you build them
    "!ask-name": ("POST", "/ask-name"),
}

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    parts = message.content.strip().split(maxsplit=1)
    command = parts[0]
    arg = parts[1] if len(parts) > 1 else None

    if command not in COMMANDS:
        return

    method, endpoint = COMMANDS[command]

    async with httpx.AsyncClient() as http:
        try:
            if method == "GET":
                r = await http.get(f"{get_env_var("API_BASE")}{endpoint}", timeout=5)
            elif method == "POST":
                if arg is None:
                    await message.channel.send("Usage: `!ask <your name>`")
                    return
                r = await http.post(
                    f"{get_env_var("API_BASE")}{endpoint}",
                    json={"query": arg},
                    timeout=5
                )
            await message.channel.send(r.json().get("response", r.text))
        except Exception as e:
            await message.channel.send(f"⚠️ API error: {e}")

client.run(get_env_var("TOKEN"))