"""Run the Telegram bot with a health endpoint for Render."""

import deployment


def main():
    deployment.role = "render-bot"
    required = (
        "TELEGRAM_API_ID",
        "TELEGRAM_API_HASH",
        "TELEGRAM_BOT_TOKEN",
        "D1_WORKER_URL",
        "D1_WORKER_TOKEN",
        "SUPPLIER_ENCRYPTION_KEY",
    )
    missing = [key for key in required if not deployment.setting(key).strip()]
    if missing:
        raise SystemExit("Missing environment variables: " + ", ".join(missing))
    import bot

    bot.run_bot()


if __name__ == "__main__":
    main()
