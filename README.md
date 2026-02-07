# Authentication API with FastAPI & JWT

A secure authentication system built with FastAPI, SQLAlchemy, and JWT tokens. Features user registration, login, and protected endpoints with Argon2 password hashing.

## Features

- **User Registration** - Create new user accounts with hashed passwords
- **User Login** - Authenticate and receive JWT access tokens
- **Protected Routes** - Secure endpoints requiring valid JWT tokens
- **Argon2 Hashing** - Industry-standard password hashing
- **MySQL Database** - Persistent user storage with SQLAlchemy ORM
- **Auto Database Creation** - Automatically creates database if it doesn't exist

## Tech Stack

- **FastAPI** - Modern, fast web framework
- **SQLAlchemy** - SQL toolkit and ORM
- **MySQL** - Database
- **PyMySQL** - MySQL driver
- **Passlib** - Password hashing (Argon2)
- **python-jose** - JWT token handling
- **Pydantic** - Data validation

## Installation

### Clone the Repository
```
git clone https://github.com/ssayan9k/fastapi-jwt-authentication.git
cd fastapi-jwt-authentication.git
```


### Create Virtual Environment

Windows:
```
python -m venv venv
venv\Scripts\activate
```

macOS / Linux:
```
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```
pip install -r requirements.txt
```

---

## Run the Project

```
uvicorn main:app --reload
```

Open in browser:

- App: http://127.0.0.1:8000
- Swagger Docs: http://127.0.0.1:8000/docs

---


## API Endpoints

### 1. Register User
**POST** `/auth/register`

Create a new user account.

**Request Body:**
```json
{
  "username": "john_doe",
  "password": "securepassword123"
}
```

**Response:**
```json
{
  "id": 1,
  "username": "john_doe",
  "hashed_password": "$argon2id$v=19$m=65536..."
}
```

### 2. Login
**POST** `/auth/login`

Authenticate and receive JWT token.

**Request Body (form-data):**
- `username`: your_username
- `password`: your_password

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 3. Protected Endpoint
**GET** `/users/protected_endpoints`

Access protected resources (requires authentication).

**Headers:**
```
Authorization: Bearer <your_access_token>
```

**Response:**
```json
{
  "user": {
    "username": "john_doe"
  }
}
```

## Project Structure

```
.
├── main.py              # Application entry point
├── auth.py              # Authentication routes and logic
├── database.py          # Database configuration and connection
├── models.py            # SQLAlchemy models
├── schema.py            # Pydantic schemas
└── README.md           # Documentation
```

## Security Configuration

- **Secret Key**: Change the `SECRET_KEY` in `auth.py` for production
- **Token Expiration**: Default is 30 minutes (configurable via `ACCESS_TOKEN_EXPIRE_MINUTES`)
- **Algorithm**: HS256 for JWT encoding
- **Password Hashing**: Argon2 (recommended by OWASP)

## Usage Example

### Register a new user
```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"username":"testuser","password":"testpass123"}'
```

### Login
```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=testpass123"
```

### Access protected route
```bash
curl -X GET "http://localhost:8000/users/protected_endpoints" \
  -H "Authorization: Bearer <your_token_here>"
```

## Interactive Documentation

FastAPI provides automatic interactive documentation:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Database Schema

### Users Table
| Column | Type | Constraints |
|--------|------|-------------|
| id | Integer | Primary Key |
| username | String(255) | Unique |
| hashed_password | String(255) | - |

## Security Notes

⚠️ **Before deploying to production:**

1. Generate a new SECRET_KEY:
```python
import secrets
print(secrets.token_hex(32))
```

2. Use environment variables for sensitive data
3. Enable HTTPS/TLS
4. Implement rate limiting
5. Add refresh token mechanism
6. Consider adding email verification
7. Implement proper error logging

## License

This project is open source and available for educational purposes.


## Author
Sayan Sarkar Backend & AI Engineer