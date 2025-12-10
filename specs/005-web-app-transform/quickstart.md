# Quickstart Guide: Full-Stack Todo Web Application

**Feature**: 005-web-app-transform | **Date**: 2025-12-08

## Overview

This quickstart guide provides instructions for setting up, running, and testing the Full-Stack Todo Web Application locally.

## Prerequisites

- Node.js 18+ for frontend development
- Python 3.10+ for backend development
- Docker and Docker-compose installed
- Neon PostgreSQL account with database connection details

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd hackathon-todo
```

### 2. Set up Environment Variables

Copy the example environment file and update with your specific values:

```bash
cp .env.example .env
```

Then update the following values in the `.env` file:

```bash
# Backend (FastAPI) settings
DATABASE_URL="postgresql://username:password@localhost:5432/todo_db"
BETTER_AUTH_SECRET="your-jwt-secret-key-here"

# Frontend (Next.js) settings
NEXT_PUBLIC_API_URL="http://localhost:8000"
NEXT_PUBLIC_BETTER_AUTH_URL="http://localhost:8000/auth"
```

### 3. Run with Docker-compose

The application is designed to run with Docker-compose for consistent environments:

```bash
# Build and start the services
docker-compose up --build

# In a separate terminal, run database migrations
docker-compose exec backend python -m alembic upgrade head

# Initialize the database with any required setup
docker-compose exec backend python -m scripts.init_db
```

The application should now be running:
- Frontend: [http://localhost:3000](http://localhost:3000)
- Backend API: [http://localhost:8000](http://localhost:8000)
- Database: Running on PostgreSQL (connection via Neon)

### 4. Alternative: Manual Setup (for development)

If you prefer to run the services separately for development:

#### Backend Setup:

```bash
# Navigate to backend directory
cd backend

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the development server
uvicorn src.main:app --reload --port 8000
```

#### Frontend Setup:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Run the development server
npm run dev
```

## Running Tests

### Backend Tests:

```bash
# Run backend tests
cd backend
python -m pytest tests/
```

### Frontend Tests:

```bash
# Run frontend tests
cd frontend
npm run test
```

## API Endpoints

Once running, you can test the following API endpoints (assuming backend is at http://localhost:8000):

### Authentication Endpoints:
- `POST /auth/signin` - Sign in
- `POST /auth/signup` - Sign up
- `POST /auth/signout` - Sign out

### Task Management Endpoints:
- `GET /api/{user_id}/tasks` - Get all user tasks
- `POST /api/{user_id}/tasks` - Create new task
- `GET /api/{user_id}/tasks/{id}` - Get specific task
- `PUT /api/{user_id}/tasks/{id}` - Update task
- `DELETE /api/{user_id}/tasks/{id}` - Delete task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Update task completion status

Note: All task endpoints require authentication via JWT token in the `Authorization: Bearer <token>` header.

## Sample Usage

### 1. Create a User Account

```bash
curl -X POST http://localhost:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "securepassword"}'
```

### 2. Get JWT Token

```bash
curl -X POST http://localhost:8000/auth/signin \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "securepassword"}'
```

### 3. Create a Task

```bash
curl -X POST http://localhost:8000/api/1/tasks \
  -H "Authorization: Bearer <your-jwt-token>" \
  -H "Content-Type: application/json" \
  -d '{"title": "Sample Task", "description": "This is a sample task"}'
```

### 4. View All Tasks

```bash
curl -X GET http://localhost:8000/api/1/tasks \
  -H "Authorization: Bearer <your-jwt-token>"
```

## Troubleshooting

### Common Issues:

1. **Port already in use**: Make sure ports 3000 and 8000 are available
2. **Database connection errors**: Verify your Neon PostgreSQL connection string in `.env`
3. **Authentication fails**: Ensure `BETTER_AUTH_SECRET` is consistent between frontend and backend
4. **Frontend can't connect to API**: Check that `NEXT_PUBLIC_API_URL` points to the running backend

### Getting Help:

- Check the detailed documentation in `/specs/` directory
- Review the API contracts in `/specs/005-web-app-transform/contracts/`
- Look at the implementation plan in `/specs/005-web-app-transform/plan.md`