# Deployment Guide

## Prerequisites
- Docker Desktop
- Docker Compose

## Project Structure
- app.py: Flask application
- db.py: PostgreSQL connection pool
- Dockerfile: Application image configuration
- docker-compose.yml: Application and database services
- .env: Local environment variables

## Environment Configuration
Copy the example environment file:

    copy .env.example .env

Configure the database variables in .env.

Never commit the .env file.

## Start the Application

    docker compose up --build -d

## Check Services

    docker compose ps

## Application Endpoints
- http://localhost:3000/
- http://localhost:3000/healthz
- http://localhost:3000/db-check

## Stop the Application

    docker compose down

## Persistent Database Storage

PostgreSQL data is stored in the named Docker volume:

    postgres_data

The volume remains available after running docker compose down.

To remove containers and the database volume permanently:

    docker compose down -v

Warning: This deletes the database data.

## Troubleshooting

View application logs:

    docker compose logs app

View database logs:

    docker compose logs postgres