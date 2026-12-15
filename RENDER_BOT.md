# Telegram bot on Render

Push the contents of this folder to a separate repository and create a Render Background Worker. The included `render.yaml` also configures a Starter Background Worker as a Blueprint.

- Build command `pip install -r requirements.txt`
- Start command `python -u render_bot.py`
- Under **Environment → Add from .env**, paste the contents of the private sibling file `release/render-bot-secrets.env`. Keep it outside the repository.

Use the same D1 Worker URL, D1 Worker token, supplier encryption key and admin IDs as the website. If you rotated a token, use the current value from the relevant provider. The bot discovers the storefront URL from D1. Leave `STORE_URL` unset unless you need to override it.

Stop the previous Telegram bot before starting this worker. After Render logs `Bot is running.`, test the Telegram **Buy** button and request a fresh sign-in code from the website.
