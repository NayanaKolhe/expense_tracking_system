# Expense Manager — Backend API

Flask REST API with JWT authentication for managing personal expenses.

---

## Project Structure

```
backend/
├── server.py         # Main Flask app (JWT authentication)
├── db_helper.py      # MySQL database helper functions
├── logging_setup.py  # Logging configuration
├── .env              # Environment variables (do not commit)
└── server.log        # Application log file (auto-generated)
```

---

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment variables

Copy `.env` and fill in your values:

```bash
# JWT secret
JWT_SECRET_KEY=your-random-secret

# Database connection
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your-db-password
DB_NAME=expense_manager
```

Generate a secure secret: 
# 55e4c7f63d1947fadc51b38dcb400a7a862d456304442286a2fd5afdca906e20
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 3. Set up the MySQL database

Create the database and tables (see [DATABASE_SCHEMA.md](../DATABASE_SCHEMA.md) for full schema):

```sql
CREATE DATABASE expense_manager;

USE expense_manager;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    email VARCHAR(255)
);

CREATE TABLE expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    expense_date DATE NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    category VARCHAR(100) NOT NULL,
    notes TEXT,
    user_id INT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

### 4. Run the server

```bash
python backend/server.py
```

Server starts on `http://127.0.0.1:8080`.

---

## API Endpoints

### Authentication

| Method | Endpoint    | Auth | Description                              |
|--------|-------------|------|------------------------------------------|
| POST   | `/register` | No   | Register a new user                      |
| POST   | `/login`    | No   | Login and receive a JWT token            |

### Expenses

| Method | Endpoint                    | Auth | Description                              |
|--------|-----------------------------|------|------------------------------------------|
| GET    | `/expenses`                 | JWT  | Get all expenses for the logged-in user  |
| POST   | `/expenses`                 | JWT  | Create a single expense                  |
| GET    | `/expenses/<YYYY-MM-DD>`    | JWT  | Get all expenses for a specific date     |
| POST   | `/expenses/<YYYY-MM-DD>`    | JWT  | Replace all expenses for a specific date |
| PUT    | `/expenses/<id>`            | JWT  | Update a specific expense by ID          |
| DELETE | `/expenses/<id>`            | JWT  | Delete a specific expense by ID          |

### Analytics

| Method | Endpoint      | Auth | Description                                    |
|--------|---------------|------|------------------------------------------------|
| POST   | `/analytics`  | JWT  | Get category breakdown for a date range        |

---

## Request & Response Examples

### Register

```bash
curl -X POST http://127.0.0.1:8080/register \
  -H "Content-Type: application/json" \
  -d '{"username": "alice", "password": "secret123", "email": "alice@example.com"}'
```

```json
{"message": "User created successfully", "user_id": 1}
```

### Login

```bash
curl -X POST http://127.0.0.1:8080/login \
  -H "Content-Type: application/json" \
  -d '{"username": "alice", "password": "secret123"}'
```

```json
{
  "message": "Login successful",
  "token": "<JWT_TOKEN>",
  "user": {"id": 1, "username": "alice", "email": "alice@example.com"}
}
```

Use the returned token in the `Authorization` header for all protected endpoints:

```
Authorization: Bearer <JWT_TOKEN>
```

### Get expenses for a date

```bash
curl http://127.0.0.1:8080/expenses/2024-09-15 \
  -H "Authorization: Bearer <JWT_TOKEN>"
```

### Add/replace expenses for a date

```bash
curl -X POST http://127.0.0.1:8080/expenses/2024-09-15 \
  -H "Authorization: Bearer <JWT_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '[
    {"amount": 50.00, "category": "Food", "notes": "Lunch"},
    {"amount": 20.00, "category": "Transport", "notes": "Bus pass"}
  ]'
```

### Create a single expense

```bash
curl -X POST http://127.0.0.1:8080/expenses \
  -H "Authorization: Bearer <JWT_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"date": "2024-09-15", "amount": 50.00, "category": "Food", "notes": "Lunch"}'
```

### Get analytics

```bash
curl -X POST http://127.0.0.1:8080/analytics \
  -H "Authorization: Bearer <JWT_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"start_date": "2024-09-01", "end_date": "2024-09-30"}'
```

```json
{
  "Food":      {"total": 320.50, "percentage": 64.1},
  "Transport": {"total": 180.00, "percentage": 35.9}
}
```

---

## Request Body Reference

### `POST /expenses` and `PUT /expenses/<id>`

| Field      | Type   | Required | Description              |
|------------|--------|----------|--------------------------|
| `date`     | string | Yes      | Format: `YYYY-MM-DD`     |
| `amount`   | number | Yes      | Must be positive         |
| `category` | string | Yes      | Expense category label   |
| `notes`    | string | Yes      | Description or notes     |

### `POST /expenses/<YYYY-MM-DD>` (bulk replace)

Array of objects, each with:

| Field      | Type   | Required | Description              |
|------------|--------|----------|--------------------------|
| `amount`   | number | Yes      | Must be positive         |
| `category` | string | Yes      | Expense category label   |
| `notes`    | string | Yes      | Description or notes     |

### `POST /analytics`

| Field        | Type   | Required | Description          |
|--------------|--------|----------|----------------------|
| `start_date` | string | Yes      | Format: `YYYY-MM-DD` |
| `end_date`   | string | Yes      | Format: `YYYY-MM-DD` |

---

## Error Responses

| Status | Meaning                                      |
|--------|----------------------------------------------|
| 400    | Bad request — missing or invalid fields      |
| 401    | Unauthorized — missing, expired, or invalid token |
| 404    | Not found — expense ID does not exist        |
| 409    | Conflict — username already taken            |
| 500    | Internal server error (details logged to `server.log`) |
