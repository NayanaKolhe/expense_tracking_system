from flask import Flask, request, jsonify, abort
from datetime import date, datetime, timedelta
import db_helper
import jwt
import os
from functools import wraps
from flask_bcrypt import Bcrypt
from logging_setup import setup_logger
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

app = Flask(__name__)
logger = setup_logger('server_jwt')


def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = 'http://localhost:4200'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type,Authorization'
    response.headers['Access-Control-Allow-Methods'] = 'GET,POST,PUT,DELETE,OPTIONS'
    response.headers['Access-Control-Allow-Credentials'] = 'true'
    return response

app.after_request(add_cors_headers)

# JWT configuration
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
print(f"JWT_SECRET_KEY: {JWT_SECRET_KEY}")  # Debugging line to check if the secret key is loaded
if not JWT_SECRET_KEY:
    raise RuntimeError("JWT_SECRET_KEY environment variable is not set")
JWT_ALGORITHM = "HS256"
bcrypt = Bcrypt(app)


def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            abort(401, description="Token is missing")

        try:
            # Remove 'Bearer ' prefix if present
            if token.startswith('Bearer '):
                token = token[7:]
            payload = jwt.decode(token, JWT_SECRET_KEY, algorithms=[JWT_ALGORITHM])
            request.user_id = payload['user_id']
        except jwt.ExpiredSignatureError:
            abort(401, description="Token has expired")
        except jwt.InvalidTokenError:
            abort(401, description="Invalid token")

        return f(*args, **kwargs)
    return decorated


@app.route('/', methods=['GET'])
def index():
    return "Welcome to Expense Manager"


@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    if not data or 'username' not in data or 'password' not in data:
        abort(400, description="Username and password are required")

    username = data['username']
    password = data['password']
    email = data.get('email')

    # Check if user already exists
    existing_user = db_helper.get_user_by_username(username)
    if existing_user:
        abort(409, description="Username already exists")

    try:
        password_hash = bcrypt.generate_password_hash(password).decode('utf-8')
        user_id = db_helper.create_user(username, password_hash, email)
        return jsonify({"message": "User created successfully", "user_id": user_id}), 201
    except Exception:
        logger.exception("Error creating user")
        abort(500, description="Internal server error")


@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or 'username' not in data or 'password' not in data:
        abort(400, description="Username and password are required")

    username = data['username']
    password = data['password']

    user = db_helper.get_user_by_username(username)
    if not user:
        abort(401, description="Invalid credentials")

    # Verify password
    if not bcrypt.check_password_hash(user['password_hash'], password):
        abort(401, description="Invalid credentials")

    # Generate JWT token
    token_payload = {
        'user_id': user['id'],
        'username': user['username'],
        'exp': datetime.utcnow() + timedelta(hours=24)
    }
    token = jwt.encode(token_payload, JWT_SECRET_KEY, algorithm=JWT_ALGORITHM)

    return jsonify({
        "message": "Login successful",
        "token": token,
        "user": {
            "id": user['id'],
            "username": user['username'],
            "email": user.get('email')
        }
    })


@app.route('/expenses/<expense_date>', methods=['GET'])
@token_required
def get_expenses(expense_date):
    try:
        expense_date_obj = date.fromisoformat(expense_date)
    except ValueError:
        abort(400, description="Invalid date format. Use YYYY-MM-DD")

    try:
        expenses = db_helper.fetch_expenses_for_date(expense_date_obj, request.user_id)
    except Exception:
        logger.exception("Error fetching expenses for date")
        abort(500, description="Internal server error")

    return jsonify(expenses)


@app.route('/expenses/<expense_date>', methods=['POST'])
@token_required
def add_or_update_expense(expense_date):
    try:
        expense_date_obj = date.fromisoformat(expense_date)
    except ValueError:
        abort(400, description="Invalid date format. Use YYYY-MM-DD")

    data = request.get_json()
    if not data or not isinstance(data, list):
        abort(400, description="Request body must be a list of expenses")

    # Validate each expense
    for expense in data:
        if not all(key in expense for key in ['amount', 'category', 'notes']):
            abort(400, description="Each expense must have amount, category, and notes")
        if not isinstance(expense['amount'], (int, float)) or expense['amount'] <= 0:
            abort(400, description="Amount must be a positive number")

    try:
        db_helper.delete_expenses_for_date(expense_date_obj, request.user_id)
        for expense in data:
            db_helper.insert_expense(expense_date_obj, expense['amount'], expense['category'], expense['notes'], request.user_id)
    except Exception:
        logger.exception("Error saving expenses")
        abort(500, description="Internal server error")

    return jsonify({"message": "Expenses updated successfully"})


@app.route('/analytics', methods=['POST'])
@token_required
def get_analytics():
    data = request.get_json()
    if not data or 'start_date' not in data or 'end_date' not in data:
        abort(400, description="Request body must contain start_date and end_date")

    try:
        start_date = date.fromisoformat(data['start_date'])
        end_date = date.fromisoformat(data['end_date'])
    except ValueError:
        abort(400, description="Invalid date format. Use YYYY-MM-DD")

    try:
        data_result = db_helper.fetch_expense_summary(start_date, end_date, request.user_id)
    except Exception:
        logger.exception("Error fetching analytics")
        abort(500, description="Internal server error")

    total = sum([row['total'] for row in data_result])

    breakdown = {}
    for row in data_result:
        percentage = (row['total'] / total) * 100 if total != 0 else 0
        breakdown[row['category']] = {
            "total": row['total'],
            "percentage": percentage
        }

    return jsonify(breakdown)


@app.route('/expenses', methods=['GET'])
@token_required
def get_all_expenses():
    try:
        expenses = db_helper.fetch_all_expenses(request.user_id)
    except Exception:
        logger.exception("Error fetching all expenses")
        abort(500, description="Internal server error")
    return jsonify(expenses)


@app.route('/expenses', methods=['POST'])
@token_required
def create_expense():
    data = request.get_json()
    if not data or not all(k in data for k in ['date', 'amount', 'category', 'notes']):
        abort(400, description="Request body must contain date, amount, category, notes")

    try:
        expense_date = date.fromisoformat(data['date'])
    except ValueError:
        abort(400, description="Invalid date format. Use YYYY-MM-DD")

    try:
        amount = float(data['amount'])
    except (ValueError, TypeError):
        abort(400, description="Amount must be a number")

    if amount <= 0:
        abort(400, description="Amount must be a positive number")

    try:
        db_helper.insert_expense(expense_date, amount, data['category'], data['notes'], request.user_id)
    except Exception:
        logger.exception("Error creating expense")
        abort(500, description="Internal server error")

    return jsonify({"message": "Expense added successfully"}), 201


@app.route('/expenses/<int:expense_id>', methods=['PUT'])
@token_required
def update_expense(expense_id):
    data = request.get_json()
    if not data or not all(k in data for k in ['date', 'amount', 'category', 'notes']):
        abort(400, description="Request body must contain date, amount, category, notes")

    try:
        expense_date = date.fromisoformat(data['date'])
    except ValueError:
        abort(400, description="Invalid date format. Use YYYY-MM-DD")

    try:
        amount = float(data['amount'])
    except (ValueError, TypeError):
        abort(400, description="Amount must be a number")

    if amount <= 0:
        abort(400, description="Amount must be a positive number")

    try:
        if not db_helper.fetch_expense_by_id(expense_id, request.user_id):
            abort(404, description="Expense not found")
        db_helper.update_expense(expense_id, expense_date, amount, data['category'], data['notes'], request.user_id)
    except Exception:
        logger.exception("Error updating expense")
        abort(500, description="Internal server error")

    return jsonify({"message": "Expense updated successfully"})


@app.route('/expenses/<int:expense_id>', methods=['DELETE'])
@token_required
def delete_expense(expense_id):
    try:
        if not db_helper.fetch_expense_by_id(expense_id, request.user_id):
            abort(404, description="Expense not found")
        db_helper.delete_expense(expense_id, request.user_id)
    except Exception:
        logger.exception("Error deleting expense")
        abort(500, description="Internal server error")

    return jsonify({"message": "Expense deleted successfully"})


if __name__ == '__main__':
    app.run(debug=False, port=8080)
