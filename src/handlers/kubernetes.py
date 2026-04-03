from kubernetes import client, config
from telegram import Update
from telegram.ext import ContextTypes
from config import K8S_NAMESPACE, logger

# Initialize Kubernetes client
try:
    config.load_kube_config()
    v1 = client.CoreV1Api()
    apps_v1 = client.AppsV1Api()
except Exception as e:
    logger.error(f"Error loading Kubernetes configuration: {e}")
    # Fallback to mock for local development if needed
    v1 = None
    apps_v1 = None

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Fetches and displays the status of pods in the namespace."""
    if not v1:
        await update.message.reply_text("❌ Kubernetes API not configured correctly.")
        return

    try:
        pods = v1.list_namespaced_pod(K8S_NAMESPACE)
        response = f"📦 **Pod Status ({K8S_NAMESPACE})**\n\n"
        
        if not pods.items:
            response += "No pods found in the namespace."
        else:
            for pod in pods.items:
                status_icon = "🟢" if pod.status.phase == "Running" else "🟡"
                response += f"{status_icon} `{pod.metadata.name}`\n"
        
        await update.message.reply_markdown(response)
    except Exception as e:
        logger.error(f"Error fetching pod status: {e}")
        await update.message.reply_text(f"❌ Error fetching status: {e}")

async def scale(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Scales a specific deployment."""
    if not apps_v1:
        await update.message.reply_text("❌ Kubernetes API not configured correctly.")
        return

    # Check for arguments
    if len(context.args) < 2:
        await update.message.reply_text("❌ Usage: `/scale <deployment_name> <replicas>`")
        return

    deployment_name = context.args[0]
    try:
        replicas = int(context.args[1])
    except ValueError:
        await update.message.reply_text("❌ Error: Replicas must be an integer.")
        return

    try:
        # Patch the deployment with new replicas
        body = {"spec": {"replicas": replicas}}
        apps_v1.patch_namespaced_deployment_scale(
            name=deployment_name, 
            namespace=K8S_NAMESPACE, 
            body=body
        )
        await update.message.reply_markdown(f"✅ Scaled `{deployment_name}` to `{replicas}` replicas.")
    except Exception as e:
        logger.error(f"Error scaling deployment: {e}")
        await update.message.reply_text(f"❌ Error scaling deployment: {e}")
