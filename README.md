# TaskManager API

REST API для управління задачами та проектами з авторизацією.

## Tech Stack
- FastAPI
- PostgreSQL
- SQLAlchemy + Alembic
- Docker

## Features
- Реєстрація та авторизація через cookie
- CRUD проектів
- CRUD задач з прив'язкою до проектів

## Getting Started

### Prerequisites
- Docker
- Docker Compose

### Installation
git clone https://github.com/ImL1ghT404/TaskManagerAPI
cd TaskManager
cp .env.example .env
docker compose up --build

## Environment Variables
DATABASE_URL=postgresql+psycopg://user:password@db:5432/dbname
POSTGRES_USER=user
POSTGRES_PASSWORD=password
POSTGRES_DB=dbname

## API Endpoints
Format: Method | Endpoint | Description

### Auth
POST | /registration | Реєстрація 
POST | /login | Логін 

### Projects
GET | /projects | Всі проекти 
GET | /projects/{project_id} | Конкретний проект 
GET | /projects/{project_id}/tasks | Отримати всі задачі з конкретного проекту
GET | /projects/{project_id}/tasks/{task_id} | Отримати конкретну задачу з конкретного проекту
POST | /projects | Створити проект 
PATCH | /projects | Оновити проект 
DELETE | /projects | Видалити проект 

### Tasks
GET | /tasks | Всі задачі 
POST | /tasks | Створити 
GET | /tasks/{id} | Одна задача 
PATCH | /tasks/{id} | Оновити 
DELETE | /tasks | Видалити 

## Testing
pytest backend/tests

## Project Structure
TaskManager/
├── alembic.ini
├── backend
│   ├── app
│   │   ├── models
│   │   ├── routers
│   │   ├── services
│   │   └── sheme
│   ├── config.py
│   ├── main.py
│   └── tests
├── docker-compose.yaml
├── Dockerfile
├── migrations
├── README.md
└── requirements.txt