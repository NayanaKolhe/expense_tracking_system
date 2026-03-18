# Expense Management System

A full-stack expense tracking application with an Angular frontend and Flask REST API backend.

---

## Project Structure

```
project_resources/
├── backend/              # Flask REST API (JWT authentication)
├── angular_frontend/     # Angular web application
├── frontend/             # Streamlit app (legacy)
├── tests/                # Test cases
├── requirements.txt      # Python dependencies
└── .env                  # Environment variables (need to create. Reference /backend/READEME.md)
```

---

## Backend — Flask API

**Location:** `backend/`
**Runs on:** `http://localhost:8080`

### Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run the server
python backend/server.py
```

### Environment Variables (`.env` in project root)

```
JWT_SECRET_KEY=your-random-secret
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your-db-password
DB_NAME=expense_manager
```

### API Endpoints

| Method | Endpoint                 | Auth | Description                        |
|--------|--------------------------|------|------------------------------------|
| POST   | `/register`              | No   | Register a new user                |
| POST   | `/login`                 | No   | Login, returns JWT token           |
| GET    | `/expenses`              | JWT  | Get all expenses                   |
| POST   | `/expenses`              | JWT  | Create a single expense            |
| GET    | `/expenses/<YYYY-MM-DD>` | JWT  | Get expenses for a date            |
| POST   | `/expenses/<YYYY-MM-DD>` | JWT  | Replace all expenses for a date    |
| PUT    | `/expenses/<id>`         | JWT  | Update an expense                  |
| DELETE | `/expenses/<id>`         | JWT  | Delete an expense                  |
| POST   | `/analytics`             | JWT  | Category breakdown for a date range|

---

## Frontend — Angular App

**Location:** `angular_frontend/`
**Runs on:** `http://localhost:4200`

### Pages

| Page         | Route         | Description                        |
|--------------|---------------|------------------------------------|
| Login        | `/login`      | Login / Register                   |
| Dashboard    | `/dashboard`  | Overview of recent expenses        |
| Expenses     | `/expenses`   | View and manage all expenses       |
| Add Expense  | `/add-expense`| Add or update expenses by date     |
| Analytics    | `/analytics`  | Spending breakdown by category     |
| Report       | `/report`     | Expense report over a date range   |

### Setup & Run

```bash
cd angular_frontend
npm install
npm start
```

The Angular dev server proxies all `/api/*` requests to the Flask backend at `http://localhost:8080` via `proxy.conf.json`.

---

## Running the Full Stack

Open two terminals:

**Terminal 1 — Backend:**
```bash
python backend/server.py
```

**Terminal 2 — Frontend:**
```bash
cd angular_frontend
npm start
```

Then open `http://localhost:4200` in your browser.

---

## Database Setup

Create the MySQL database and tables — see [DATABASE_SCHEMA.md](./DATABASE_SCHEMA.md) for full schema and sample data.
