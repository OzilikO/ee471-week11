# Agent setup

This folder documents the AI agent used in EE471 Week 12: how it is installed,
how it is isolated, and who can talk to it. It contains no keys or tokens.

| Part | Choice |
|---|---|
| Agent | Hermes Agent v1.0.3 |
| Sandbox | Separate WSL2 distribution (Ubuntu 24.04), no access to Windows files |
| Model | `meta/muse-ember-1.1:free` through OpenRouter |
| Messaging channel | Telegram bot, one allowed user |
| Web search | Firecrawl |
| Dangerous shell commands | Always need manual approval |

## Files

| File | Purpose | Location on the agent's machine |
|---|---|---|
| [config.yaml](config.yaml) | Settings changed from the Hermes defaults | `~/.hermes/config.yaml` |
| [env.example](env.example) | Names of the required secrets, without values | `~/.hermes/.env` |
| [wsl.conf](wsl.conf) | Isolates the distribution from Windows | `/etc/wsl.conf` |
| [../briefing.md](../briefing.md) | Weekday news briefing job | Hermes cron |
| [../digest.md](../digest.md) | Daily tech digest job | Hermes cron |

## Setup

1. Install a separate distribution (PowerShell):

   ```powershell
   wsl --install Ubuntu-24.04 --name ee471-agent --location D:\WSL\ee471-agent
   ```

2. Copy `wsl.conf` to `/etc/wsl.conf`, set the user name, then restart the
   distribution:

   ```powershell
   wsl --terminate ee471-agent
   wsl -d ee471-agent --cd ~
   ```

   `ls /mnt/c` should now show no Windows files, and `cmd.exe` should not run.

3. Install Hermes (inside the distribution):

   ```bash
   sudo timedatectl set-timezone Europe/Istanbul
   sudo apt update && sudo apt install -y git curl python3-venv python3-pip
   curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash -s -- \
     --skip-browser --skip-computer-use --skip-setup --no-gateway-service
   source ~/.bashrc
   ```

4. Apply the settings:

   ```bash
   hermes config set model.provider openrouter
   hermes config set model.default meta/muse-ember-1.1:free
   hermes config set approvals.mode manual
   ```

5. Add the values listed in `env.example` to `~/.hermes/.env`.

6. Check the setup and start the bot:

   ```bash
   hermes doctor
   hermes gateway run
   ```

7. Send `/sethome` to the bot in Telegram, so that scheduled jobs are delivered
   to that chat. Then create the jobs described in `briefing.md` and `digest.md`.

The gateway must keep running for the bot to answer and for jobs to start.

## Security

- **Sandbox:** the agent runs in its own WSL2 distribution. Windows drives are
  not mounted and Windows programs cannot be started from it.
- **Allow-list:** `TELEGRAM_ALLOWED_USERS` holds a single numeric user ID, so
  the bot accepts messages from one account only.
- **Approvals:** with `approvals.mode: manual`, Hermes asks in the chat before
  it runs a command it classifies as dangerous. Scheduled jobs cannot ask, so
  such commands are denied there (`cron_mode: deny`, the default).
- **Secrets:** keys are stored only in `~/.hermes/.env` on the agent's machine.
  This repository ignores `.env` files.
