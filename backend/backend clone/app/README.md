# App Package - FastAPI Application Core

<div align="center">

[![FastAPI](https://img.shields.io/badge/fastapi-%5E0.104.0-green.svg)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

</div>

> Core application package containing all FastAPI application modules, models, schemas, and business logic.

## 📁 Directory Structure

```
app/
├── api/                    # API endpoints and routers
│   ├── v1/                 # Version 1 of API
│   │   └── endpoints/      # Individual endpoint modules
│   └── dependencies.py     # API dependencies
├── core/                   # Core application configurations
│   ├── config.py           # Application settings
│   └── security.py         # Security utilities
├── db/                     # Database connections and utilities
│   └── database.py         # Database session management
├── models/                 # SQLAlchemy database models
│   ├── __init__.py         # Model imports
│   ├── user.py             # User model
│   ├── post.py             # Post model
│   ├── comment.py          # Comment model
│   └── follow.py           # Follow model
├── schemas/                # Pydantic schemas for validation
│   ├── __init__.py         # Schema imports
│   ├── user.py             # User schemas
│   ├── post.py             # Post schemas
│   ├── comment.py          # Comment schemas
│   └── follow.py           # Follow schemas
├── services/               # Business logic services
│   ├── user_service.py     # User business logic
│   ├── post_service.py     # Post business logic
│   ├── comment_service.py  # Comment business logic
│   └── follow_service.py   # Follow business logic
└── utils/                  # Utility functions
    └── __init__.py         # Utility imports
```

## 🚀 Key Components

### API Layer
- **Endpoints**: RESTful API endpoints organized by feature
- **Dependencies**: Security, authentication, and validation dependencies
- **Versioning**: API versioning for backward compatibility

### Core Module
- **Configuration**: Application settings and environment variables
- **Security**: Authentication, authorization, and encryption utilities

### Database Layer
- **Connections**: Database session management
- **Models**: SQLAlchemy ORM models defining database schema

### Schemas
- **Validation**: Pydantic schemas for request/response validation
- **Serialization**: Data serialization and deserialization

### Services
- **Business Logic**: Encapsulated business rules and operations
- **Data Processing**: Complex data transformations and processing

## 🏗️ Architecture Patterns

### Dependency Injection
```python
from app.api.dependencies import get_current_user

@app.get("/protected-endpoint")
async def protected_route(current_user: User = Depends(get_current_user)):
    return {"message": f"Hello {current_user.username}"}
```

### Model-View-Controller (MVC)
- **Models**: SQLAlchemy models representing database tables
- **Schemas**: Pydantic models for API request/response validation
- **Services**: Business logic separating concerns

### Repository Pattern
```python
from app.services.user_service import UserService

# In endpoints
users = await UserService.get_all_users(db)
user = await UserService.create_user(db, user_data)
```

## 🔐 Security Features

- **JWT Authentication**: Secure token-based authentication
- **Password Hashing**: bcrypt for secure password storage
- **OAuth Integration**: Google OAuth support
- **Rate Limiting**: Protection against abuse
- **Input Validation**: Comprehensive request validation

## 🧪 Testing Strategy

Each module includes comprehensive unit and integration tests:

- **Models**: Database schema and relationship tests
- **Schemas**: Validation and serialization tests
- **Services**: Business logic tests
- **API**: Endpoint and integration tests

## 🚢 Deployment Ready

- **Environment Configuration**: Production-ready settings
- **Database Migration**: Alembic integration for schema changes
- **Logging**: Comprehensive logging for monitoring
- **Error Handling**: Graceful error handling and reporting

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](../../LICENSE) file for details.

---

<div align="center">

Part of the Medium Clone Full Stack Application

</div>