📘 Student Management REST API

A production-style Student Management REST API built from scratch using
FastAPI, PostgreSQL, SQLAlchemy, and Alembic. This project demonstrates
clean API design, database migrations, environment-based configuration,
logging, and automated testing.

🚀 Features

CRUD operations for students

RESTful API design with proper HTTP verbs

API versioning (/api/v1)

PostgreSQL database with Alembic migrations

Environment-based configuration

Structured logging with log levels

Healthcheck endpoint

Unit tests using pytest

Makefile for easy local development

Postman collection included

🧱 Tech Stack

Backend: FastAPI

Database: PostgreSQL

ORM: SQLAlchemy

Migrations: Alembic

Validation: Pydantic (v2)

Testing: Pytest

Containerized DB: Docker

Tooling: Makefile, Postman

📂 Project Structure SRE_Project_Bootcamp/ │ ├── app/ │ ├── main.py │
├── database.py │ ├── models.py │ ├── schemas.py │ ├── routers/ │ │ └──
students.py │ └── core/ │ └── logging.py │ ├── alembic/ │ └── versions/
│ ├── tests/ │ └── test_students.py │ ├── alembic.ini ├──
requirements.txt ├── Makefile ├── postman_collection.json ├── .env └──
README.md

⚙️ Setup Instructions (Local) 1️⃣ Clone the repository git clone
`<your-github-repo-url>`{=html} cd SRE_Project_Bootcamp

2️⃣ Create & activate virtual environment python3 -m venv .venv source
.venv/bin/activate

3️⃣ Install dependencies make install

(or pip install -r requirements.txt)

4️⃣ Start PostgreSQL (Docker) docker run -d\
--name pg-test\
-e POSTGRES_USER=testuser\
-e POSTGRES_PASSWORD=testpass\
-e POSTGRES_DB=testdb\
-p 5432:5432\
postgres:16

5️⃣ Configure environment variables

Create a .env file:

DATABASE_URL=postgresql://testuser:testpass@localhost:5432/testdb

6️⃣ Run database migrations make migrate

7️⃣ Run the application make run

API will be available at:

http://127.0.0.1:8000

Swagger UI:

http://127.0.0.1:8000/docs

🧪 Running Tests make test

All tests are written using pytest and validate API behavior.

🔍 API Endpoints Healthcheck GET /healthcheck

Students API (v1) Method Endpoint Description POST /api/v1/students Add
a new student GET /api/v1/students Get all students GET
/api/v1/students/{id} Get student by ID PUT /api/v1/students/{id} Update
student DELETE /api/v1/students/{id} Delete student 🧾 Student Model {
"name": "John Doe", "rollno": "R1001", "email": "john.doe@mail.com",
"age": 21, "cgpa": 8.75, "department": "CSE", "yoad": 2022 }

email → unique

rollno → unique

cgpa → decimal value

📮 Postman Collection

A ready-to-use Postman collection is included:

postman_collection.json

Import it into Postman to test all endpoints quickly.

📊 Logging

Structured logs with timestamps and log levels

Uses INFO, WARNING, and ERROR levels

Helps in debugging and monitoring

✅ Project Requirements Checklist

✔ Add / Get / Update / Delete students ✔ API versioning ✔
Environment-based config ✔ Database migrations ✔ Logging with levels ✔
Healthcheck endpoint ✔ Unit tests ✔ Makefile ✔ Postman collection

👤 Author

Subrato Singh Backend / SRE Bootcamp Project

🏁 Final Note

This project was built from scratch to understand:

API design

Database schema evolution

Backend best practices

Testing & automation

It follows real-world backend engineering patterns, not tutorial
shortcuts.