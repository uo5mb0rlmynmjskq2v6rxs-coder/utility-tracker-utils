#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
docker compose --env-file .env down
docker compose --env-file .env build --no-cache
docker compose --env-file .env up -d
