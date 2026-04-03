import subprocess
import os
from telegram import Update
from telegram.ext import ContextTypes
from config import logger

# Path to the deployment script
SCRIPTS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "scripts")
DEPLOY_SCRIPT = os.path.join(SCRIPTS_DIR, "deploy.sh")

async def deploy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Triggers a deployment by running the deployment script."""
    if len(context.args) < 1:
        await update.message.reply_text("❌ Usage: `/deploy <app_name>`")
        return

    app_name = context.args[0]
    
    # Notify user that deployment has started
    status_message = await update.message.reply_markdown(f"🚀 **Starting deployment for `{app_name}`...**")

    # In a real scenario, you might use an async task queue or a webhook.
    # For this project, we'll simulate it by running a shell script.
    try:
        # Pass the app name to the script
        result = subprocess.run(
            ["bash", DEPLOY_SCRIPT, app_name],
            capture_output=True,
            text=True,
            timeout=30 # Safety timeout
        )

        if result.returncode == 0:
            response = (
                f"✅ **Deployment successful for `{app_name}`!**\n\n"
                f"📝 **Logs:**\n```\n{result.stdout}\n```"
            )
        else:
            response = (
                f"❌ **Deployment failed for `{app_name}`.**\n\n"
                f"📝 **Error:**\n```\n{result.stderr}\n```"
            )
        
        # In a real bot, we might update the message instead of sending a new one
        await context.bot.edit_message_text(
            chat_id=update.effective_chat.id,
            message_id=status_message.message_id,
            text=response,
            parse_mode="Markdown"
        )
    except subprocess.TimeoutExpired:
        await context.bot.edit_message_text(
            chat_id=update.effective_chat.id,
            message_id=status_message.message_id,
            text=f"⏳ **Deployment for `{app_name}` timed out.**",
            parse_mode="Markdown"
        )
    except Exception as e:
        logger.error(f"Error during deployment: {e}")
        await context.bot.edit_message_text(
            chat_id=update.effective_chat.id,
            message_id=status_message.message_id,
            text=f"❌ **Error during deployment:** {e}",
            parse_mode="Markdown"
        )
