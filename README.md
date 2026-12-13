FastAPI User & Product Management API

A simple FastAPI application built to learn and demonstrate REST API development using FastAPI, Python, SQLAlchemy ORM, PostgreSQL, Pydantic validation, and custom JWT authentication.

The project follows a modular folder structure with separate models, schemas, controllers, routers, and core configurations.

🚀 Features
FastAPI application architecture
REST API development (GET, POST, PUT, DELETE)
User registration and login
Custom JWT authentication
Password hashing using bcrypt
Token verification and expiration
Protected API endpoints
User-specific product management
Pydantic request and response validation
SQLAlchemy ORM integration
PostgreSQL database integration
Dependency Injection using Depends()
Custom middleware
Global exception handling
Async endpoints
Background tasks
File uploads
Swagger UI and ReDoc API documentation (optional)
🛠️ Technologies Used
Python
FastAPI
Uvicorn
PostgreSQL
SQLAlchemy
Pydantic
Python-JOSE
Passlib
Bcrypt
Python Multipart
📁 Project Structure
text
fastapi_project/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   ├── security.py
│   │   └── dependencies.py
│   │
│   ├── database/
│   │   └── connection.py
│   │
│   ├── models/
│   │   ├── user.py
│   │   └── product.py
│   │
│   ├── schemas/
│   │   ├── user.py
│   │   └── product.py
│   │
│   ├── controllers/
│   │   ├── auth_controller.py
│   │   └── product_controller.py
│   │
│   ├── routers/
│   │   ├── auth_router.py
│   │   └── product_router.py
│   │
│   ├── middleware/
│   │   └── custom_middleware.py
│   │
│   └── uploads/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md

⚙️ Installation and Setup
1. Clone the repository
bash
git clone YOUR_REPOSITORY_URL
cd fastapi_project

2. Create virtual environment
bash
python -m venv myenv


Activate virtual environment.

Windows:

bash
myenv\Scripts\activate


Linux / macOS:

bash
source myenv/bin/activate

3. Install dependencies
bash
pip install -r requirements.txt

4. Configure PostgreSQL

Create a PostgreSQL database:

sql
CREATE DATABASE fastapi_db;


If using a separate PostgreSQL schema:

sql
CREATE SCHEMA fastapi;

5. Configure environment variables

Create a .env file in the project root.

env
APP_NAME=FastAPI User Product Management API

SECRET_KEY=your_long_random_secret_key

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=60

DATABASE_URL=postgresql://postgres:password@localhost:5432/fastapi_db


Update the database username and password according to your PostgreSQL configuration.

6. Run the application
bash
uvicorn app.main:app --reload


Application URL:

http://127.0.0.1:8000

🔐 Authentication

The application implements custom JWT-based authentication.

Registration

POST /auth/register

Request:

json
{
    "name": "Rahul",
    "email": "rahul@gmail.com",
    "password": "Rahul@123"
}

Login

POST /auth/login

Request:

json
{
    "email": "rahul@gmail.com",
    "password": "Rahul@123
