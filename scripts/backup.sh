#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; source .env; set +a
mkdir -p backups
f="backups/utilitytracker_$(date +%Y%m%d_%H%M%S).dump"
docker exec utility-tracker-db pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" -Fc > "$f"
echo "Created $f"
