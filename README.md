# About
This exists to practice Authentication and Authorization Hands on Practice.  
This repo also used as boilerplate for developing other applications.
This repos can guide you and it will expands your domain knowledge.

## Technology stack
1. FastAPI for Backend
2. PostgreSQL/Mysql for Persistent storage
3. JWT for Authentication tokens
4. Argon2 for Password hashing
5. SQLAlchemy for Database interaction
6. UUID

## We are going to build Authentication Lifecycle
1. User registration : ``POST /auth/register``
 Validate Input -> Password Hash -> Store user

2. User Login : ``POST /auth/login``
Verify Credentials -> Role Based JWT Token issue

3. Token verification : ``GET /auth/me``
Extract JWT -> Verify Signature -> Expire | Identify user

4. Authorization 

5. Token Refresh : ``/auth/refresh``
Token rotation and Token revocation

6. Security and failure handling
- Invlalid Tokens | Expired Tokens | Duplicate Tokens
- Database failure
- Revoked Tokens

## Architecture
Client -> FastAPI -> Auth -> SQLAlechemy -> Database


## Development roadmap
```txt
Module	What we'll learn
M1	User model and registration
M2	Password hashing and verification
M3	JWT creation and decoding
M4	Authentication dependencies
M5	Role-based authorization
M6	Refresh tokens and rotation
M7	Security vulnerabilities
M8	Testing and production readiness
```

## File Structure

Version 1
```txt
fastapi-us.../
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── main.py
│   ├── schemas.py
│   └── security.py
├── .env
├── .env.example
├── .gitignore
├── database_queries.sql
├── README.md
└── requirements.txt
```

Version 2 :
```txt
project/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── dependencies.py
│   └── routers.py
│
├── alembic/
├── .env
├── .env.example
├── .gitignore
├── alembic.ini
└── requirements.txt
```


### M1 : User model and registration 
*First Guess it by yourself then compare

| Field | Type | Constraint |
|-------|------|------------|
| id | UUID | Primary key |
| username | VARCHAR(50) | Unique, not null |
| email | VARCHAR(255) | Unique, not null |
| hashed_password | TEXT | Not null |
| is_active | BOOLEAN | Default true |
| role | VARCHAR(20) | Default user |
| created_at | TIMESTAMP | Server-generated |

Note : This may change in production

### Answer This Queestion
Link : Not Available


### Database Schema
```sql

CREATE TABLE users (
    id UUID PRIMARY KEY,

    username VARCHAR(50) NOT NULL UNIQUE,

    email VARCHAR(255) NOT NULL UNIQUE,

    hashed_password TEXT NOT NULL,

    is_active BOOLEAN NOT NULL DEFAULT TRUE,

    role VARCHAR(20) NOT NULL DEFAULT 'user',

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT valid_user_role
        CHECK (role IN ('user', 'admin'))
);
```

