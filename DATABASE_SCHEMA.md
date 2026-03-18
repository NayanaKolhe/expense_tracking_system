# Database Schema (MySQL)

This project uses a MySQL database with two tables: `users` for authentication and `expenses` for expense data.

---

## Database configuration

The backend reads connection details from environment variables (with defaults):

- `DB_HOST` (default: `db_hostname`)
- `DB_USER` (default: `db_user`)
- `DB_PASSWORD` (default: `db_password`)
- `DB_NAME` (default: `expense_manager`)

Example (PowerShell):
```powershell
$env:DB_USER = "admin"
$env:DB_PASSWORD = "admin"
$env:DB_NAME = "expense_manager"
```

Example (macOS/Linux):
```bash
export DB_USER=admin
export DB_PASSWORD=admin
export DB_NAME=expense_manager
```

---

## Schema: `users` table

```sql
CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(255) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  email VARCHAR(255) UNIQUE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Field descriptions

- `id` — unique identifier for each user
- `username` — unique username for login
- `password_hash` — hashed password (using bcrypt)
- `email` — optional email address
- `created_at` — timestamp when user was created

---

## Schema: `expenses` table

```sql
CREATE TABLE expenses (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  expense_date DATE NOT NULL,
  amount DECIMAL(10,2) NOT NULL,
  category VARCHAR(255) NOT NULL,
  notes TEXT,
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

### Field descriptions

- `id` — unique identifier for each expense row
- `user_id` — foreign key to users table (expenses belong to users)
- `expense_date` — the date of the expense (used for querying)
- `amount` — the numeric amount spent
- `category` — the expense category (e.g., `Food`, `Rent`, `Shopping`)
- `notes` — optional details for the expense

---

## Sample data

First, create a user:

```sql
INSERT INTO users (username, password_hash, email) VALUES
('demo_user', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj8lRZbVQqG', 'demo@example.com');
-- Password is 'password' hashed with bcrypt
```

Then add expenses for that user (assuming user_id = 1):

```sql
INSERT INTO expenses (user_id, expense_date, amount, category, notes) VALUES
(1, '2026-02-15', 10.00, 'Shopping', 'Bought potatoes'),
(1, '2026-02-15', 35.50, 'Food', 'Dinner with friends'),
(1, '2026-02-16', 1200.00, 'Rent', 'Monthly apartment rent'),
(1, '2026-02-17', 42.75, 'Entertainment', 'Concert tickets');
```

You can query sample data:

```sql
SELECT * FROM expenses WHERE user_id = 1 AND expense_date = '2024-08-15';
```
