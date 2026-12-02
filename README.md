# Docker Container Monitoring & Email Alert System

A Python-based Docker monitoring project that detects when running containers stop and sends email notifications through Gmail SMTP.

## Features

- Monitors running Docker containers every 5 seconds
- Detects when a previously running container stops
- Sends email alerts when a container stops
- Uses environment variables to protect email credentials
- Runs inside a lightweight Python Docker image

## Technologies Used

- Python 3.12
- Docker
- Docker SDK for Python
- Gmail SMTP

## Project Structure

```text
docker-email-alert/
├── Dockerfile
├── monitor.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Configuration

Configure these environment variables:

- `SENDER_EMAIL` — Gmail sender address
- `APP_PASSWORD` — Gmail App Password
- `RECEIVER_EMAIL` — Alert recipient address

Keep credentials in a local `.env` file. Never commit `.env` to GitHub.

## Build the Docker Image

```bash
docker build -t docker-email-monitor .
```

## Run the Container

The monitor needs access to the Docker daemon. On macOS with Docker Desktop, the socket path can vary. Configure the appropriate Docker socket mount for your environment and pass the three environment variables securely.

## How It Works

1. Connects to the Docker daemon.
2. Records the currently running containers.
3. Checks the running containers every five seconds.
4. Detects containers that have stopped.
5. Sends an email notification.

## Learning Outcomes

- Docker container monitoring
- Python automation
- Docker SDK integration
- SMTP email notifications
- Environment-variable-based configuration