import asyncio
import sys
from telegram import Update
from telegram.ext import (
    ApplicationBuilder, 
    CommandHandler, 
    ContextTypes
)

# Move up a directory to import from config and handlers
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import TELEGRAM_TOKEN, logger, validate_config
from src.utils.security import AUTHORIZED_FILTER
from src.handlers.kubernetes import status, scale
from src.handlers.deploy import deploy

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Greets the user and explains the bot."""
    message = (
        "👋 **Welcome to the DevOps ChatOps Bot!**\n\n"
        "I am your interface for managing infrastructure and deployments.\n"
        "Use /help to see all available commands."
    )
    await update.message.reply_markdown(message)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Lists all available commands."""
    message = (
        "📋 **Available Commands:**\n\n"
        "**Kubernetes:**\n"
        "🔹 `/status` - Get current cluster/pod status\n"
        "🔹 `/scale <deploy> <count>` - Scale a deployment\n\n"
        "**Deployments:**\n"
        "🔹 `/deploy <app>` - Trigger a deployment pipeline\n\n"
        "**Security:**\n"
        "Only authorized users can execute these commands."
    )
    await update.message.reply_markdown(message)

async def main():
    """Main entry point to start the bot."""
    if not validate_config():
        return

    logger.info("Bot is starting...")

    # Build the application
    application = ApplicationBuilder().token(TELEGRAM_TOKEN).build()

    # Add foundational handlers with security filters
    application.add_handler(CommandHandler("start", start, filters=AUTHORIZED_FILTER))
    application.add_handler(CommandHandler("help", help_command, filters=AUTHORIZED_FILTER))

    # Add Kubernetes handlers
    application.add_handler(CommandHandler("status", status, filters=AUTHORIZED_FILTER))
    application.add_handler(CommandHandler("scale", scale, filters=AUTHORIZED_FILTER))

    # Add Deployment handlers
    application.add_handler(CommandHandler("deploy", deploy, filters=AUTHORIZED_FILTER))

    # Run the bot until the user presses Ctrl-C
    application.run_polling()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logger.info("Bot stopped.")
