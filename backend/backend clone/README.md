# Backend - FastAPI Server

<div align="center">

[![FastAPI](https://img.shields.io/badge/fastapi-%5E0.104.0-green.svg)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![PostgreSQL](https://img.shields.io/badge/postgresql-%5E13.0-blue.svg)](https://www.postgresql.org/)
[![Alembic](https://img.shields.io/badge/alembic-migration-orange.svg)](https://alembic.sqlalchemy.org/)

</div>

> FastAPI backend server for the Medium clone application with JWT authentication, PostgreSQL database, and comprehensive API endpoints.

## 🏗️ Architecture

```
backend/
├── app/                    # Main application package
│   ├── api/                # API endpoints
│   │   └── v1/             # API version 1
│   │       └── endpoints/  # Individual endpoint files
│   ├── core/               # Core configurations
│   ├── db/                 # Database connections
│   ├── models/             # SQLAlchemy models
│   ├── schemas/            # Pydantic schemas
│   ├── services/           # Business logic
│   └── utils/              # Utility functions
├── migrations/             # Database migration files
├── tests/                  # Unit and integration tests
├── main.py                 # Application entry point
└── requirements.txt        # Python dependencies
```

## 🚀 Features

- 🔐 **JWT Authentication**: Secure token-based authentication
- 🔄 **OAuth Integration**: Google OAuth support
- 🗃️ **PostgreSQL**: Robust database with SQLAlchemy ORM
- 🛡️ **Pydantic Validation**: Request/response validation
- 🧪 **Comprehensive Tests**: Unit and integration tests
- 📜 **Auto Documentation**: Interactive API docs (Swagger UI)

## 🛠 Technologies Used

- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) - High-performance web framework
- **Database**: [SQLAlchemy](https://www.sqlalchemy.org/) - SQL Toolkit and ORM
- **Authentication**: [PassLib](https://passlib.readthedocs.io/) - Password hashing
- **Environment**: [Pydantic Settings](https://pydantic-docs.helpmanual.io/) - Settings management
- **Testing**: [Pytest](https://docs.pytest.org/) - Testing framework

## 📋 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | User registration |
| POST | `/auth/login` | User login |
| GET | `/auth/profile` | Get user profile |
| GET | `/posts/` | Get all posts |
| POST | `/posts/` | Create new post |
| GET | `/posts/{id}` | Get specific post |
| PUT | `/posts/{id}` | Update post |
| DELETE | `/posts/{id}` | Delete post |
| GET | `/users/` | Get all users |
| GET | `/users/{id}` | Get specific user |
| POST | `/comments/` | Create comment |
| GET | `/follows/` | Get follows |
| POST | `/follows/` | Create follow |

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- PostgreSQL 13+

### Installation

```bash
# Navigate to backend directory
cd backend/backend clone

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env

# Configure your database settings in .env
DB_URL=postgresql://username:password@localhost/dbname

# Run database migrations
alembic upgrade head

# Start the development server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Environment Variables

Create a `.env` file with the following variables:

```env
# Database
DATABASE_URL=postgresql://username:password@localhost/dbname

# JWT
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# OAuth
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret

# Security
DEBUG=True
```

## 🧪 Running Tests

```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_posts.py
```

## 🛠️ Development

### Adding Migrations

```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head
```

### Adding New Dependencies

```bash
# Install new package
pip install package-name

# Update requirements.txt
pip freeze > requirements.txt
```

## 🚢 Deployment

For production deployment:

1. Set `DEBUG=False` in environment
2. Use a production WSGI server like Gunicorn
3. Set up a reverse proxy (nginx)
4. Configure SSL certificates

```bash
# Production server
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make changes and add tests
4. Run tests (`pytest`)
5. Commit changes (`git commit -m 'Add amazing feature'`)
6. Push to branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](../LICENSE) file for details.

---

<div align="center">

Built with ❤️ using FastAPI and PostgreSQL

</div>