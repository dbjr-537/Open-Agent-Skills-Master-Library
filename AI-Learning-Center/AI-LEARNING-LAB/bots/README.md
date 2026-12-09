# Messaging bot starter templates

This folder is a safe starting point for Telegram and Discord adapters. The
examples are intentionally provider-neutral: they show configuration and
security requirements without sending messages or requiring credentials.

## Telegram

1. Create a bot using Telegram's official BotFather workflow.
2. Store the token in an environment variable named `TELEGRAM_BOT_TOKEN`.
3. Use the official Bot API documentation: https://core.telegram.org/bots/api
4. Restrict commands to authorized user IDs where appropriate.
5. Add per-user rate limits, structured logs, and explicit consent before
   processing personal information.

## Discord

1. Create an application in the Discord Developer Portal.
2. Store the bot token in `DISCORD_BOT_TOKEN`; never place it in source code.
3. Follow official docs: https://discord.com/developers/docs/intro
4. Request only the gateway intents and permissions actually needed.
5. Validate server/channel authorization and rate-limit commands.

Do not commit real tokens, invite links with elevated permissions, user exports,
or private message logs. Rotate a token immediately if it is exposed.
