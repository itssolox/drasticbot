# Telegram bot on Render

Push the contents of this folder to the repository for the bot's Render Web Service. The included `render.yaml` configures a Starter Web Service as a Blueprint.

- Build command `pip install -r requirements.txt`
- Start command `python -u render_bot.py`
- Health check path `/healthz`. Render supplies `PORT` automatically.
- Under **Environment → Add from .env**, paste the contents of the private sibling file `release/render-bot-secrets.env`. Keep it outside the repository.

Use the same D1 Worker URL, D1 Worker token, supplier encryption key and admin IDs as the website. If you rotated a token, use the current value from the relevant provider. The bot discovers the storefront URL from D1. Leave `STORE_URL` unset unless you need to override it.

Stop the previous Telegram bot before starting this worker. After Render logs `Bot is running.`, test the Telegram **Buy** button and request a fresh sign-in code from the website.

Render Free Web Services can spin down after idle periods. Use an always-on plan if the bot needs to respond continuously.
