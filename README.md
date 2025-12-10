# Hackathon Todo Full-Stack Web Application

A modern, multi-user todo application built with Next.js, FastAPI, and Neon PostgreSQL in a Docker-compose monorepo structure.

## Project Overview

This project represents a transformation from the Phase-1 console todo app into a modern full-stack, multi-user web platform built using Claude Code + Spec-Kit-Plus. The application follows spec-driven development workflow across frontend, backend, database, auth, and deployment.

This is now a fully featured multi-user task management application with:
- Complete CRUD functionality for tasks
- Secure authentication with JWT tokens
- Task sharing and collaboration between users
- Responsive web interface
- Role-based access controls (viewer, editor, admin)
- Comprehensive API endpoints

## Tech Stack

- **Frontend**: Next.js 16+ (App Router), TypeScript, Tailwind CSS
- **Backend**: Python FastAPI
- **Database**: Neon Serverless PostgreSQL
- **ORM**: SQLModel
- **Authentication**: Better Auth (JWT enabled)
- **Infrastructure**: Docker-compose monorepo structure
- **Spec-Driven**: Claude Code + GitHub Spec-Kit-Plus

## Features

### Core Functionality
- **Multi-User Task Management**: Each user has their own task list with full CRUD capabilities
- **User Authentication**: Secure signup, login, and session management with JWT tokens
- **Task Sharing**: Users can share tasks with other users and assign roles (viewer, editor, admin)
- **Responsive UI**: Works seamlessly across desktop, tablet, and mobile devices

### API Endpoints
- **Authentication Endpoints**:
  - `POST /auth/signup` - Create new user account
  - `POST /auth/signin` - User login
  - `POST /auth/signout` - User logout
- **Task Management Endpoints**:
  - `GET /api/{user_id}/tasks` - Retrieve all tasks for a user
  - `POST /api/{user_id}/tasks` - Create a new task
  - `GET /api/{user_id}/tasks/{id}` - Get a specific task
  - `PUT /api/{user_id}/tasks/{id}` - Update a task
  - `DELETE /api/{user_id}/tasks/{id}` - Delete a task
  - `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle task completion status
- **Task Sharing Endpoints**:
  - `POST /api/{user_id}/tasks/{id}/share` - Share a task with another user
  - `DELETE /api/{user_id}/tasks/{id}/share/{collaborator_user_id}` - Remove a collaborator from a task

### Security Features
- JWT token-based authentication
- User isolation - users can only access their own tasks (unless shared)
- Role-based access control for shared tasks
- Encrypted password storage
- Rate limiting protection (planned)

## Project Structure

```
hackathon-todo/
├── .spec-kit/config.yaml
├── specs/
│   ├── overview.md
│   ├── architecture.md
│   └── features/
│       ├── api/
│       ├── database/
│       ├── ui/
│       ├── frontend/ (Next.js)
│       └── backend/ (FastAPI)
├── frontend/ (Next.js)
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── services/
│   ├── package.json
│   └── tailwind.config.js
├── backend/ (FastAPI)
│   ├── src/
│   │   ├── models/
│   │   ├── services/
│   │   └── api/
│   ├── requirements.txt
│   └── alembic.ini (for migrations)
├── docker-compose.yml
└── CLAUDE.md
```

## Development Workflow

This project follows a spec-driven development workflow:

1. **Specifications First**: All development begins with updating specs before coding
2. **Planning**: Generate implementation plans based on updated specs
3. **Tasks**: Break plans into testable tasks
4. **Implementation**: Follow the red-green-refactor cycle
5. **Testing**: Run comprehensive tests before committing changes

## Quick Start

### Prerequisites

- Docker and Docker-compose installed
- Node.js 18+ for frontend development
- Python 3.10+ for backend development

### Setup Instructions

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Set up the development environment:

   **For Unix-like systems:**
   ```bash
   ./setup/setup.sh
   ```

   **For Windows:**
   ```cmd
   setup\setup.bat
   ```

3. Configure environment variables:
   ```bash
   cp .env.example .env
   ```

   Update the `.env` file:
   ```bash
   # Backend settings
   DATABASE_URL="postgresql://postgres:postgres@localhost:5432/todo_db"
   BETTER_AUTH_SECRET="your-super-secret-key-change-in-production"

   # Frontend settings
   NEXT_PUBLIC_API_URL="http://localhost:8000"
   NEXT_PUBLIC_BETTER_AUTH_URL="http://localhost:8000"
   ```

4. Start the development environment with Docker-compose:
   ```bash
   docker-compose up --build
   ```

5. Initialize the database (if needed):
   ```bash
   docker-compose exec backend python -m alembic upgrade head
   ```

### Running the Application

The application runs in containers:
- Frontend: Next.js server on http://localhost:3000
- Backend: FastAPI server on http://localhost:8000
- Database: PostgreSQL on port 5432

## Usage

### Creating an Account
1. Navigate to http://localhost:3000/signup
2. Enter your email and password
3. Click "Sign Up"

### Logging In
1. Navigate to http://localhost:3000/signin
2. Enter your email and password
3. Click "Sign In"

### Managing Tasks
1. Once logged in, you'll see your task list
2. Use the "Create Task" button to add new tasks
3. Click on tasks to view and edit details
4. Check the box next to tasks to mark them as complete
5. Use the "Share" button to collaborate with other users

### Sharing Tasks
1. Select a task to view its details
2. Click the "Share Task" section
3. Enter the user ID of the person you want to share with
4. Select the appropriate role (Viewer, Editor, Admin)
5. Both users will now be able to see and interact with the task based on their role

## Running Tests

### Backend Tests:
```bash
cd backend
python -m pytest tests/
```

### Frontend Tests:
```bash
cd frontend
npm run test
```

## Troubleshooting

### Common Issues

1. **Docker not found:**
   - Ensure Docker and Docker-compose are installed and in your PATH
   - Verify with `docker --version` and `docker-compose --version`

2. **Port already in use:**
   - Check if ports 3000, 8000, or 5432 are already in use
   - Stop other services using these ports or modify docker-compose.yml

3. **Database connection errors:**
   - Ensure PostgreSQL is properly configured in environment variables
   - Verify the database is accessible from the backend container

4. **Authentication issues:**
   - Ensure `BETTER_AUTH_SECRET` is consistent between frontend and backend
   - Check that JWT tokens are being properly stored and sent with API requests

### Error Codes

Setup scripts return the following error codes:
- `0` - Success
- `1` - Docker not found
- `2` - Docker daemon not running
- `3` - Environment creation failed
- `4` - Dependencies installation failed
- `5` - Database initialization failed

## Contributing

The development follows the Hackathon Todo Full-Stack Web Application Constitution:

1. **Spec-Driven Development**: All changes require updating specs before coding
2. **Full-Stack Integration**: Maintain seamless integration between frontend, backend, and database
3. **Multi-User Security**: Enforce task ownership and authentication checks
4. **Test-First Development**: Implement TDD with Red-Green-Refactor cycle
5. **Performance & Scalability**: Ensure efficient queries and API responses
6. **Monorepo Organization**: Maintain clean separation of concerns

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Update specifications in `/specs/` before coding
4. Generate plan and tasks using Spec-Kit-Plus commands
5. Make your changes in the virtual environment
6. Test your changes
7. Commit your changes (`git commit -m 'Add amazing feature'`)
8. Push to the branch (`git push origin feature/amazing-feature`)
9. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.