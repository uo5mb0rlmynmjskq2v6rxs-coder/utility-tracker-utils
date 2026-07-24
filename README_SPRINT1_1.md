# Utility Tracker — Sprint 1.1

Sprint 1.1 corrects the missing session dependency and improves the internal structure without changing the existing database schema.

Included changes:

- Adds `itsdangerous`, required by Starlette `SessionMiddleware`
- Restores complete SQLAlchemy relationships for bills, charges, and attachments
- Adds repository and service layers
- Cleans up authentication and CRUD routers
- Adds a consistent unauthorized redirect
- Adds a seven-day session lifetime
- Adds `rebuild.sh` and `smoke-test.sh`
- Adds a basic password-hashing test
- Preserves the existing Alembic revision and PostgreSQL data

## Upgrade

From the project directory:

```bash
cd /mnt/user/appdata/utility-tracker/compose
```

Back up the current files:

```bash
cp -a . ../compose-backup-$(date +%Y%m%d-%H%M%S)
```

Extract the ZIP into the current project directory and overwrite the Sprint 1 files.

Preserve your existing `.env`. Confirm that it contains:

```env
SECRET_KEY=<long random value>
ADMIN_USERNAME=admin
ADMIN_EMAIL=admin@example.local
ADMIN_PASSWORD=<administrator password>
SESSION_HTTPS_ONLY=false
```

Make the scripts executable and rebuild:

```bash
chmod +x scripts/*.sh
./scripts/rebuild.sh
./scripts/logs.sh
```

The rebuild is required because `requirements.txt` changed.

In another terminal, verify the health endpoint:

```bash
./scripts/smoke-test.sh
```

Expected output:

```json
{"status":"ok"}
```

Then open:

```text
http://YOUR_UNRAID_IP:8185
```

## Git checkpoint

After testing:

```bash
git add .
git commit -m "Upgrade core application to Sprint 1.1"
git push
```

Do not commit `.env`.
