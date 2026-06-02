# Juggle Energy | Real-time Battery Monitoring System

This project is a full-stack IoT dashboard designed to monitor battery telemetry data (Voltage, Temperature) in real-time using MQTT, Django (Channels/Daphne), and React.

## 🚀 Quick Start with Docker

The entire infrastructure (Database, Redis, MQTT Worker, and Backend) is containerized for easy deployment.

### 1. Prerequisites
- Docker & Docker Compose installed.
- Access to an MQTT Broker (Credentials should be placed in `.env`).

### 2. Environment Setup
Create a `.env` file in the `/backend` directory with the following variables:
```env
MQTT_BROKER=your_broker_address
MQTT_PORT=1883
MQTT_USER=your_username
MQTT_PASS=your_password
MQTT_TOPIC=batteries/+/telemetry