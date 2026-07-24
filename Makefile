COMPOSE=docker compose --env-file .env

up:
	$(COMPOSE) up -d --build

down:
	$(COMPOSE) down

restart:
	$(COMPOSE) down
	$(COMPOSE) up -d --build

logs:
	$(COMPOSE) logs -f

ps:
	$(COMPOSE) ps

shell:
	docker exec -it utility-tracker-app /bin/bash

db:
	docker exec -it utility-tracker-db psql -U utilitytracker -d utilitytracker

rebuild:
	$(COMPOSE) build --no-cache
	$(COMPOSE) up -d

clean:
	$(COMPOSE) down
	docker image prune -f
