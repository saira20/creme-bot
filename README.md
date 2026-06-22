# 🌹 Creme's Discord Bot

A Python Discord bot that talks to my locally hosted API, [`saira-api`](https://github.com/saira20/saira-api/tree/master). The API is a personal collection of endpoints for things I love to follow and keep track of — quotes, weather, whatever I feel like adding next. Writing my own API gives me the creative freedom to bring any content I care about to my fingertips, across any app I use.


<div align="center">
  <img src="https://i.pinimg.com/1200x/a9/9a/c4/a99ac47e5d1c90db5928f938710558b0.jpg" width="200" style="border-radius: 50%"/>
  
  <br/>

  > *"I am fucking crazy. But I am free."*
  > 
  > — Lana Del Rey, *Ride*

</div>


<div align="center">
  <img src="https://i.pinimg.com/736x/be/b5/cc/beb5cc1d4b8a8c3dae28ab23114baade.jpg" width="200" style="border-radius: 50%"/>
  
  <br/>

  > *"We were born to be free."*
  > 
  > — Lana Del Rey, *Art Deco*

</div>

---


## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- A Discord bot token — [create one here](https://discord.com/developers/applications)
- `saira-api` running locally (for now because I am poor)

<!-- ### Installation

```bash
pip install discord.py httpx
```

### Run

```bash
# Terminal 1 — start your API
python saira_api.py

# Terminal 2 — start the bot
python bot.py
``` -->

---

## 📡 Endpoints

| Command | Method | Endpoint | Description |
|---|---|---|---|
| `!test` | `GET` | `/` | Sends a `Hello World!` message |
| `!ask-name <name>` | `POST` | `/ask-name` | Greets you by name |
| `!quote` | `GET` | `/daily-notes-quote-of-the-day` | Sends quote of the day from my favourite website |

> More coming soon. ✨

---

## ⚙️ Configuration

Copy the example env file and fill in your values:

```bash
cp .env-example .env
```

Then open `.env` and fill in:

```env
DISCORD_TOKEN=your_bot_token_here
API_BASE=http://localhost:8080
```


In `bot.py`, the `COMMANDS` dict maps Discord commands to API endpoints. Adding a new one is a single line:

```python
COMMANDS = {
    "!ask-name": ("POST", "/ask-name"),
    "!quote": ("GET", f"/{get_env_var("QUOTE")}"),   # just add lines like this where "QUOTE" is an env variable set under .env
}
```

---

## 🔧 Discord Setup

1. Go to [discord.com/developers/applications](https://discord.com/developers/applications)
2. Create a new app → **Bot** tab → copy your token
3. Under **Privileged Gateway Intents**, enable **Message Content Intent**
4. Invite the bot to your server via **OAuth2 → URL Generator**

---

<div align="center">

*Built with love and existential dread* 🌹

</div>