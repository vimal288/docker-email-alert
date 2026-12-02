
import docker
import smtplib
import os
import time
from email.message import EmailMessage

# Gmail configuration
SENDER_EMAIL = os.environ["SENDER_EMAIL"]
APP_PASSWORD = os.environ["APP_PASSWORD"]
RECEIVER_EMAIL = os.environ["RECEIVER_EMAIL"]

# Connect to Docker
client = docker.from_env()

# Track running containers
previously_running = {
    container.id: container.name
    for container in client.containers.list()
}

def send_email(container_name):
    msg = EmailMessage()
    msg["Subject"] = f"Docker Alert: {container_name} stopped"
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL
    msg.set_content(
        f"Alert! Docker container '{container_name}' has stopped."
    )

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.send_message(msg)

    print(f"Email notification sent for {container_name}")

print("Docker monitoring started...")

while True:
    try:
        current_running = {
            container.id: container.name
            for container in client.containers.list()
        }

        for container_id, container_name in previously_running.items():
            if container_id not in current_running:
                print(f"Container stopped: {container_name}")
                send_email(container_name)

        previously_running = current_running

    except Exception as error:
        print(f"Monitoring error: {error}")

    time.sleep(5)

