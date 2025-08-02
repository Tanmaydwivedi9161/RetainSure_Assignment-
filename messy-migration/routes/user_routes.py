from flask import Blueprint, request, jsonify
from models import user_model
from utils.validators import validate_email, hash_password, check_password

user_bp = Blueprint('user_routes', __name__)

@user_bp.route('/')
def home():
    return "User Management System", 200

@user_bp.route('/users', methods=['GET'])
def get_users():
    users = user_model.get_all_users()
    return jsonify([dict(u) for u in users]), 200

@user_bp.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = user_model.get_user_by_id(user_id)
    if user:
        return jsonify(dict(user)), 200
    return jsonify({"error": "User not found"}), 404

@user_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    password = data.get('password')

    if not all([name, email, password]):
        return jsonify({"error": "Missing fields"}), 400

    if not validate_email(email):
        return jsonify({"error": "Invalid email"}), 400

    hashed = hash_password(password)
    user_model.create_user(name, email, hashed)
    return jsonify({"message": "User created successfully"}), 201

@user_bp.route('/user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')

    if not all([name, email]):
        return jsonify({"error": "Missing fields"}), 400

    user_model.update_user(user_id, name, email)
    return jsonify({"message": "User updated"}), 200

@user_bp.route('/user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user_model.delete_user(user_id)
    return jsonify({"message": f"User {user_id} deleted"}), 200

@user_bp.route('/search', methods=['GET'])
def search_users():
    name = request.args.get('name')
    if not name:
        return jsonify({"error": "Please provide a name"}), 400

    users = user_model.search_users_by_name(name)
    return jsonify([dict(u) for u in users]), 200

@user_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"error": "Missing credentials"}), 400

    user = user_model.login_user(email, password)
    if user and check_password(user["password"], password):
        return jsonify({"status": "success", "user_id": user["id"]}), 200
    return jsonify({"status": "failed"}), 401
