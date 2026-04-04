# Project Overview

## Purpose

The **Expense Management System** is a full‑stack application designed to help users track, categorize, and analyze their personal or business expenses. It provides a clean Angular web interface for interacting with a secure Flask REST API backend, enabling users to:

- Register and authenticate securely using JWT tokens.
- Create, read, update, and delete expense records.
- View analytics and reports that break down spending by category and date range.
- Generate printable reports for a selected period.

## Installation

### Prerequisites

- **Python 3.9+**
- **Node.js 14+** and **npm**
- **MySQL** (or compatible) database server
- **Git**

### Clone the Repository

```bash
git clone https://github.com/your-org/expense-management-system.git
cd expense-management-system
```

### Backend Setup (Flask)

1. Create a virtual environment and activate it:

   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

2. Install Python dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root (see **Environment Variables** below).

4. Initialise the database (see `DATABASE_SCHEMA.md` for the schema and sample data).

5. Run the server:

   ```bash
   python backend/server.py
   ```

   The API will be available at `http://localhost:8080`.

### Frontend Setup (Angular)

1. Navigate to the Angular project directory:

   ```bash
   cd angular_frontend
   ```

2. Install npm packages:

   ```bash
   npm install
   ```

3. Start the development server:

   ```bash
   npm start
   ```

   The UI will be served at `http://localhost:4200` and proxy API calls to the Flask backend via `proxy.conf.json`.

### Environment Variables

Create a `.env` file in the repository root with the following keys (replace values with your own):

```
JWT_SECRET_KEY=your-random-secret
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your-db-password
DB_NAME=expense_manager
```

## Usage Examples

### Register a New User (cURL)

```bash
curl -X POST http://localhost:8080/register \
     -H "Content-Type: application/json" \
     -d '{"username": "alice", "password": "password123"}'
```

### Login and Get JWT Token

```bash
TOKEN=$(curl -s -X POST http://localhost:8080/login \
     -H "Content-Type: application/json" \
     -d '{"username": "alice", "password": "password123"}' | jq -r .access_token)
```

### Add an Expense

```bash
curl -X POST http://localhost:8080/expenses \
     -H "Authorization: Bearer $TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"date": "2024-09-01", "category": "Food", "amount": 12.50, "description": "Lunch"}'
```

### Retrieve Expenses for a Specific Date

```bash
curl -X GET http://localhost:8080/expenses/2024-09-01 \
     -H "Authorization: Bearer $TOKEN"
```

### Get Analytics for a Date Range

```bash
curl -X POST http://localhost:8080/analytics \
     -H "Authorization: Bearer $TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"start_date": "2024-08-01", "end_date": "2024-08-31"}'
```

The Angular UI mirrors these endpoints, allowing you to manage expenses via a friendly web interface.

## Contribution Guidelines

We welcome contributions! Please follow these steps:

1. **Fork the repository** and clone your fork.
2. **Create a new branch** for your feature or bug‑fix:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Write code** and include tests where applicable.
4. **Run the test suite** to ensure nothing is broken:
   ```bash
   # Backend tests (if any)
   pytest
   # Frontend linting (optional)
   npm run lint
   ```
5. **Commit** your changes with a clear commit message.
6. **Push** to your fork and open a **Pull Request** against the `main` branch.
7. Ensure your PR description includes:
   - What the change does.
   - Any relevant issue numbers.
   - Instructions for testing the change.

### Code Style

- **Python**: Follow PEP 8. Use `black` and `flake8` for formatting and linting.
- **Angular/TypeScript**: Follow the Angular Style Guide. Use `npm run lint` before committing.

### Documentation

- Update the `README.md` or any relevant docs when adding new features.
- Keep the API documentation in sync with the code (see `backend/README.md`).

## License

This project is licensed under the MIT License – see the `LICENSE` file for details.
