# Digital Account Platform

A robust, event-driven digital banking platform built with Django, React, Kafka, and Prometheus.

## 🚀 Overview

The Digital Account Platform provides a secure and scalable foundation for managing digital accounts, processing transactions (deposits and transfers), and maintaining an immutable audit log via event streaming.

### Key Features
- **Account Management**: Secure user registration and authentication with automatic account number generation.
- **Transaction Engine**: Atomic processing of deposits and transfers with race condition prevention.
- **Event-Driven Auditing**: All transactions emit events to Kafka, consumed by a dedicated service to maintain a persistent audit trail.
- **Observability**: Built-in metrics export for Prometheus and visualization via Grafana.
- **Modern UI**: A premium glassmorphic dashboard built with React and Vite.

## 🏗 System Architecture

The project follows a **DTO-Service-Model (DOE)** architecture to ensure clean separation of concerns:

- **Frontend**: React (Vite) + Vanilla CSS (Glassmorphism).
- **Backend API**: Django REST Framework.
- **Services Layer**: Business logic encapsulated in dedicated services.
- **Event Bus**: Apache Kafka for asynchronous event processing.
- **Database**: PostgreSQL (Production) / SQLite (Local Dev).
- **Monitoring**: Prometheus (Metrics) & Grafana (Dashboards).

## 🛠 Getting Started

### Prerequisites
- Docker & Docker Compose
- Python 3.12+ (for local development)
- Node.js (for frontend development)

### One-Click Setup (Docker)
The easiest way to run the entire stack is via Docker Compose:

```bash
docker compose up --build
```

Access the services:
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000/api
- **Grafana**: http://localhost:3000
- **Prometheus**: http://localhost:9090

### Local Development

1. **Backend**:
   ```bash
   uv sync
   python manage.py migrate
   python manage.py runserver
   ```

2. **Frontend**:
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

## 🧪 Testing

Run the full test suite across all apps:
```bash
uv run python -m pytest
```

Simulate an API flow (ensure the server is running):
```bash
uv run python test_api_flow.py
```

## 📜 API Documentation

Details on API endpoints can be found in the **Help/Docs** section of the frontend dashboard once logged in.
