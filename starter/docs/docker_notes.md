# Docker Notes

## Docker Compose

The command docker compose up -d starts all services from the compose file in the background. The command docker compose down stops and removes them. The command docker compose logs -f followed by a service name streams the log of that service.

## Volumes

Data written inside a container disappears when the container is removed. A named volume keeps the data on the host. A bind mount maps an existing host folder into the container.

## Ports used in the course

The Airflow web interface listens on port 8080. The Kafka broker listens on port 9092. The FastAPI service of the assistant listens on port 8000. A mapping such as 8000:8000 connects a port of the host to a port of the container.
