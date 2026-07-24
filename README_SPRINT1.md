# Utility Tracker Sprint 1

Includes database migrations, login/logout, dashboard, property management, utility-account management, and Unraid helper scripts.

## Install

Back up the project first:

```bash
cd /mnt/user/appdata/utility-tracker/compose
cp -a . ../compose-backup-$(date +%Y%m%d-%H%M%S)
```

Extract this ZIP into the same directory. Keep your existing `.env`; compare it with `.env.example` and add:

```env
SECRET_KEY=<run: openssl rand -hex 32>
ADMIN_USERNAME=admin
ADMIN_EMAIL=admin@example.local
ADMIN_PASSWORD=<choose a password>
SESSION_HTTPS_ONLY=false
```

Then:

```bash
chmod +x scripts/*.sh
./scripts/up.sh
./scripts/logs.sh
```

Open `http://YOUR_UNRAID_IP:8185`.

After testing:

```bash
git checkout -b develop
git add .
git commit -m "Implement Sprint 1 core application"
git push -u origin develop
```

Do not commit `.env`.
