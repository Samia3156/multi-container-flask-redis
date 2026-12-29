# Multi-Container Web Application with Persistent Storage

A containerized Python (Flask) web application integrated with a Redis database using Docker Compose and persistent Docker Volumes.

## Architecture
- **Web App (`web-app`):** Python Flask server tracking real-time page visits on port `5000`.
- **Database (`redis-db`):** Redis Alpine container isolated on an internal bridge network.
- **Persistence:** Named Docker Volume (`redis-data`) with AOF enabled so visitor counts survive container restarts and removals.

## How to Run
```bash
docker compose up -d --build
```
