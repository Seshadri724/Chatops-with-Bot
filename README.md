# ChatOps Telegram Bot

[![DevOps](https://img.shields.io/badge/DevOps-Advanced-blue.svg)](https://devops.com)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An advanced, security-conscious ChatOps bot designed to manage Kubernetes clusters and trigger CI/CD pipelines directly from Telegram. This project demonstrates proficiency in **Bot Frameworks (PTB)**, **Kubernetes API**, **Asynchronous Python**, and **Security Best Practices** for DevOps automation.

## 🚀 Key Features

- **🛡️ Secure Access Control**: Whitelist-based chat ID filtering ensure that only authorized personnel can execute commands.
- **☸️ Kubernetes Integration**:
    - `/status`: Real-time visibility into pods, deployments, and cluster health.
    - `/scale <deployment> <replicas>`: Direct scaling of deployments via the Kubernetes API.
- **⚙️ Automated Deployments**:
    - `/deploy <app>`: Triggers deployment pipelines/scripts with real-time feedback.
- **✨ Rich Interactive Experience**: Uses Markdown formatting for clean, structured responses (tables, status icons, logs).
- **📋 Auditable Logging**: Every command and its execution status is logged locally for auditing.

## 📁 System Architecture

```mermaid
graph TD
    User([Authorized User]) -->|Telegram| Bot[ChatOps Bot Service]
    Bot --> Security{Security Middleware}
    Security -->|Authorized| Commands[Command Handlers]
    Security -->|Denied| Log[Log Unauthorized Access]
    
    subgraph "Integrations"
    Commands -->|K8s API| Cluster[Kubernetes Cluster]
    Commands -->|Shell/Webhook| Deploy[CI/CD Pipelines]
    end
    
    Cluster -->|Status| Bot
    Deploy -->|Logs| Bot
```

## 🛠️ Tech Stack

- **Core**: [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) (v20+ Async)
- **Infrastructure**: [Kubernetes Python Client](https://github.com/kubernetes-client/python)
- **Environment Management**: `python-dotenv`
- **Security**: Chat ID ACL (Access Control List) Middleware

## ⚙️ Setup & Installation

### 1. Prerequisites
- Python 3.10+
- A Telegram Bot Token from [@BotFather](https://t.me/botfather)
- A working `kubeconfig` or being inside a Kubernetes cluster with RBAC permissions.

### 2. Installation
```bash
git clone https://github.com/yourusername/chatops-bot.git
cd chatops-bot
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file from the provided template:
```bash
cp .env.example .env
```
Fill in the following variables:
- `TELEGRAM_TOKEN`: Your bot token.
- `ALLOWED_CHAT_IDS`: Comma-separated list of Telegram Chat IDs.

### 4. Running the Bot
```bash
python src/main.py
```

## 🛡️ Security Considerations

- **Chat Whitelisting**: The bot explicitly filters every update by Chat ID before it reaches any handler.
- **Environment Variables**: Sensitive tokens are never hardcoded and are loaded via `.env`.
- **Command Validation**: Input is sanitized and validated (e.g., ensuring replica counts are numeric).

## 🔮 Future Improvements

- [ ] Support for **RBAC**: Different levels of access (e.g., Read-only vs. Read-Write).
- [ ] Integration with **Jenkins/GitHub Actions** via webhooks.
- [ ] Graphical dashboards using the `matplotlib` integration.
- [ ] MFA verification for critical actions like deletion.

---
*Created for a DevOps Engineer Portfolio. Designed with performance, security, and user experience in mind.*
