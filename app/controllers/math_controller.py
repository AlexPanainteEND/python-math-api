from flask import Blueprint, request, jsonify
from flask_httpauth import HTTPBasicAuth
from app.services.math_service import (
    calculate_power,
    calculate_fibonacci,
    calculate_factorial
)
from app.models.request_model import MathRequest
from app.db import db

math_bp = Blueprint('math', __name__, url_prefix='/api')

auth = HTTPBasicAuth()

# Simple test user
users = {
    "admin": "secret",
    "test": "1234"
}

@auth.verify_password
def verify_password(username, password):
    if username in users and users[username] == password:
        return username
    return None


@math_bp.route('/pow', methods=['POST'])
@auth.login_required
def power_route():
    data = request.get_json()
    base = data.get('base')
    exponent = data.get('exponent')

    try:
        if base is None or exponent is None:
            return jsonify({"error": "Fields 'base' and 'exponent' are required."}), 400

        if not isinstance(base, (int, float)) or not isinstance(exponent, (int, float)):
            return jsonify({"error": "Both 'base' and 'exponent' must be numbers."}), 400

        result = calculate_power(base, exponent)

        request_record = MathRequest(
            operation="power",
            input_data=str(data),
            result=str(result)
        )
        db.session.add(request_record)
        db.session.commit()

        return jsonify({"result": result}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@math_bp.route('/fib', methods=['POST'])
@auth.login_required
def fibonacci_route():
    data = request.get_json()
    n = data.get('n')

    try:
        if n is None:
            return jsonify({"error": "Field 'n' is required."}), 400

        if not isinstance(n, int):
            return jsonify({"error": "'n' must be an integer."}), 400

        if n < 0:
            return jsonify({"error": "'n' must be >= 0 for Fibonacci."}), 400

        result = calculate_fibonacci(n)

        request_record = MathRequest(
            operation="fibonacci",
            input_data=str(data),
            result=str(result)
        )
        db.session.add(request_record)
        db.session.commit()

        return jsonify({"result": result}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@math_bp.route('/factorial', methods=['POST'])
@auth.login_required
def factorial_route():
    data = request.get_json()
    n = data.get('n')

    try:
        if n is None:
            return jsonify({"error": "Field 'n' is required."}), 400

        if not isinstance(n, int):
            return jsonify({"error": "'n' must be an integer."}), 400

        if n < 0:
            return jsonify({"error": "'n' must be >= 0 for factorial."}), 400

        result = calculate_factorial(n)

        request_record = MathRequest(
            operation="factorial",
            input_data=str(data),
            result=str(result)
        )
        db.session.add(request_record)
        db.session.commit()

        return jsonify({"result": result}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@math_bp.route('/history', methods=['GET'])
@auth.login_required
def get_history():
    requests = MathRequest.query.all()
    result = [
        {
            "id": r.id,
            "operation": r.operation,
            "input_data": r.input_data,
            "result": r.result
        }
        for r in requests
    ]
    return jsonify(result), 200

@math_bp.route('/stats', methods=['GET'])
@auth.login_required
def get_stats():
    total = MathRequest.query.count()

    # Number of requests per operation
    operations = ["power", "fibonacci", "factorial"]
    by_operation = {
        op: MathRequest.query.filter_by(operation=op).count()
        for op in operations
    }

    return jsonify({
        "total_requests": total,
        "by_operation": by_operation
    }), 200


