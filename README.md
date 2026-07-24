# utility-tracker-utils

This starter stack runs:

- A minimal FastAPI web application
- PostgreSQL 17
- Persistent PostgreSQL data under `/mnt/user/appdata/utility-tracker/postgres`
- Persistent bill storage under `/mnt/user/UtilityBills`
- Web access on port `8185` by default

## 1. Prepare Unraid shares and folders

From an Unraid terminal:

```bash
mkdir -p /mnt/user/appdata/utility-tracker/postgres
mkdir -p /mnt/user/UtilityBills/{electricity,water,temporary,backups}
```

Recommended share settings:

- `appdata`: Primary storage on an SSD/cache pool
- `UtilityBills`: Array storage or cache followed by mover, depending on preference

## 2. Copy the project

Copy the complete `utility-tracker-phase1` folder to:

```text
/mnt/user/appdata/utility-tracker/compose/
```

The final path should contain:

```text
/mnt/user/appdata/utility-tracker/compose/compose.yaml
/mnt/user/appdata/utility-tracker/compose/app/Dockerfile
```

## 3. Configure environment variables

Make a working `.env` file:

```bash
cd /mnt/user/appdata/utility-tracker/compose
cp .env.example .env
nano .env
```

Replace the placeholder database password with a long random password.

Do not put spaces around the `=` characters.

## 4. Add the stack in Docker Compose Manager

1. Open the Unraid **Docker** tab.
2. Open **Compose Manager**.
3. Add a new stack named `utility-tracker`.
4. Point it to this project's `compose.yaml`, or paste/import the Compose content according to the plugin version.
5. Select **Compose Up**.

The first launch builds the FastAPI image locally.

## 5. Verify the application

Open:

```text
http://YOUR-UNRAID-IP:8185
```

You should see:

- Application: Running
- PostgreSQL: Connected
- Bill storage: `/data/bills`

Health endpoint:

```text
http://YOUR-UNRAID-IP:8185/health
```

Expected response:

```json
{"status":"ok"}
```

## 6. Useful commands

Run these from the project directory if the Compose CLI is available:

```bash
docker compose ps
docker compose logs -f
docker compose up -d --build
docker compose down
```

Do not use `docker compose down -v`; database storage uses an Unraid bind mount, but avoiding `-v` is still a safer operational habit.

## Troubleshooting

### Port 8185 is already occupied

Change this in `.env`:

```text
APP_PORT=8186
```

Then redeploy the stack.

### Database remains unavailable

Review:

```bash
docker logs utility-tracker-db
docker logs utility-tracker-app
```

Verify `.env` exists in the same directory as `compose.yaml`.

### Permission error on a mounted directory

From the Unraid terminal:

```bash
mkdir -p /mnt/user/appdata/utility-tracker/postgres
mkdir -p /mnt/user/UtilityBills
chmod -R u+rwX,g+rwX /mnt/user/appdata/utility-tracker
chmod -R u+rwX,g+rwX /mnt/user/UtilityBills
```

Avoid applying permissive `chmod 777` recursively unless diagnosing a temporary permissions problem.
