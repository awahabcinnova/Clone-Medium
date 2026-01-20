# FastAPI Blog Application

A production-ready FastAPI blog application with user authentication, blog posting, comments, and a complete follower system.

## Features

### User Management
- **Registration & Authentication**: User registration with secure password hashing (PBKDF2)
- **JWT Tokens**: Access and refresh tokens for stateless authentication
- **User Profiles**: Complete user profiles with followers/following counts
- **Account Management**: Update profile, change password, delete account

### Blog Posting
- **Create Posts**: Users can create blog posts in draft, published, or scheduled states
- **Post Status**: Draft, Published, and Scheduled posts
- **Scheduled Publishing**: Posts can be scheduled to publish at a specific date/time
- **Home Feed**: Published posts displayed on home feed
- **Post Views**: Track post views with view counter

### Comments System
- **Post Comments**: Add comments to blog posts
- **Nested Comments**: Reply to comments with parent-child relationships
- **Comment Management**: Edit and delete comments
- **User Comments**: Get all comments from a user

### Follower System
- **Follow/Unfollow**: Users can follow and unfollow other users
- **Follower Counts**: Accurate follower and following counts
- **Prevent Self-Follow**: Users cannot follow themselves
- **Prevent Duplicates**: Cannot follow the same user twice
- **Atomic Operations**: Thread-safe concurrent updates
- **Follower Lists**: Get followers and following lists with pagination

## Project Structure

```
.
├── app/
│   ├── api/
│   │   ├── dependencies.py          # JWT dependency
│   │   └── v1/
│   │       ├── __init__.py
│   │       └── endpoints/
│   │           ├── auth.py          # Authentication endpoints
│   │           ├── users.py         # User management endpoints
│   │           ├── posts.py         # Blog post endpoints
│   │           ├── comments.py      # Comment endpoints
│   │           └── follows.py       # Follow system endpoints
│   ├── core/
│   │   ├── config.py                # Configuration settings
│   │   └── security.py              # Password hashing & JWT
│   ├── db/
│   │   └── database.py              # Database connection & session
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py                  # User model
│   │   ├── post.py                  # Post model
│   │   ├── comment.py               # Comment model
│   │   └── follow.py                # Follow relationship model
│   ├── schemas/
│   │   ├── user.py                  # User Pydantic schemas
│   │   ├── post.py                  # Post Pydantic schemas
│   │   ├── comment.py               # Comment Pydantic schemas
│   │   ├── follow.py                # Follow Pydantic schemas
│   │   └── common.py                # Common schemas
│   ├── services/
│   │   ├── user_service.py          # User business logic
│   │   ├── post_service.py          # Post business logic
│   │   ├── comment_service.py       # Comment business logic
│   │   └── follow_service.py        # Follow business logic
│   └── utils/
├── migrations/                      # Database migration files
├── tests/                           # Unit and integration tests
├── main.py                          # FastAPI application entry point
├── init_db.py                       # Database initialization script
├── requirements.txt                 # Project dependencies
├── .env                             # Environment variables
└── README.md                        # This file

```

## Setup & Installation

### Prerequisites
- Python 3.10+
- PostgreSQL (required)
- pip or conda

### 1. Clone and Setup

```bash
# Clone the repository
git clone <repository-url>
cd blog-app

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file in the root directory:

```env
# Database (PostgreSQL required)
DATABASE_URL=postgresql://user:password@localhost:5432/blog_app

# JWT
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7

# App Settings
DEBUG=True
APP_NAME=BlogApp
APP_VERSION=1.0.0

# CORS
CORS_ORIGINS=["http://localhost:3000", "http://localhost:8000"]
```

### 3. Initialize Database

```bash
python init_db.py
```

### 4. Run the Application

```bash
# Development
python main.py

# Or with uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`
- API Docs: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/login` - Login user

### Users
- `GET /api/v1/users/me` - Get current user
- `PUT /api/v1/users/me` - Update current user
- `DELETE /api/v1/users/me` - Delete current user
- `GET /api/v1/users` - List all users
- `GET /api/v1/users/{user_id}` - Get specific user

### Posts
- `POST /api/v1/posts` - Create post
- `GET /api/v1/posts/home` - Get home feed (published posts)
- `GET /api/v1/posts/{post_id}` - Get specific post
- `GET /api/v1/posts/user/{author_id}` - Get user's posts
- `PUT /api/v1/posts/{post_id}` - Update post
- `DELETE /api/v1/posts/{post_id}` - Delete post
- `GET /api/v1/posts/drafts` - Get user's drafts
- `GET /api/v1/posts/scheduled` - Get user's scheduled posts

### Comments
- `POST /api/v1/comments` - Create comment
- `GET /api/v1/comments/post/{post_id}` - Get post comments
- `GET /api/v1/comments/{comment_id}/replies` - Get comment replies
- `PUT /api/v1/comments/{comment_id}` - Update comment
- `DELETE /api/v1/comments/{comment_id}` - Delete comment

### Follows
- `POST /api/v1/follows/{user_id}` - Follow user
- `DELETE /api/v1/follows/{user_id}` - Unfollow user
- `GET /api/v1/follows/{user_id}/followers` - Get user's followers
- `GET /api/v1/follows/{user_id}/following` - Get user's following list
- `GET /api/v1/follows/{user_id}/is-following/{target_user_id}` - Check if following

## Database Schema

### Users Table
- Columns: id, username, email, hashed_password, full_name, bio, profile_image_url, is_active, is_verified, followers_count, following_count, created_at, updated_at, last_login
- Indexes: username, email, is_active

### Posts Table
- Columns: id, title, content, excerpt, featured_image_url, status (DRAFT/PUBLISHED/SCHEDULED), author_id, scheduled_publish_time, views_count, created_at, updated_at, published_at
- Indexes: author_id, status, created_at, combined status+created_at

### Comments Table
- Columns: id, content, author_id, post_id, parent_id (for nested comments), created_at, updated_at
- Indexes: post_id, author_id, parent_id

### Follows Table
- Columns: id, follower_id, followed_id, created_at
- Constraints: Cannot follow self, unique follow relationship
- Indexes: follower_id, followed_id, combined follower+followed

## Key Features

### Security
- **Password Hashing**: PBKDF2-SHA256 hashing algorithm
- **JWT Authentication**: Secure token-based authentication
- **CORS**: Configurable CORS settings
- **SQL Injection Prevention**: SQLAlchemy ORM prevents SQL injection
- **Input Validation**: Pydantic schemas validate all inputs

### Concurrency Safety
- **Atomic Follow Operations**: Uses `with_for_update()` for row-level locking
- **Transaction Management**: Proper transaction handling for data consistency
- **Database Constraints**: Unique and check constraints at database level

### Performance
- **Indexing**: Strategic database indexes for fast queries
- **Pagination**: All list endpoints support pagination
- **Query Optimization**: Efficient database queries with filtering and sorting

### User Experience
- **Pagination**: All lists support skip/limit pagination
- **Timestamps**: Automatic created_at, updated_at timestamps
- **View Counting**: Posts track view count
- **Follow Counts**: Real-time follower/following counts

## Testing

Run tests with pytest:

```bash
pytest tests/ -v
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Write tests for new features
4. Submit a pull request

## License

MIT License - See LICENSE file for details

## Support

For issues and questions, please open an GitHub issue.
