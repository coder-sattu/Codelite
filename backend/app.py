from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User
from logger_config import logger, log_file_path, log_with_ip
import os
import pymysql
from datetime import datetime

# Configure PyMySQL to work with SQLAlchemy
pymysql.install_as_MySQLdb()

app = Flask(__name__)

# Configure CORS to allow all origins
CORS(app, resources={r"/*": {"origins": "*"}})

# Database configuration - using MySQL credentials from app_mysql.py
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://hackuser:password123@192.168.1.120:3306/Hackathon'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
    "pool_pre_ping": True,           # helps detect broken connections
    "pool_recycle": 3600,            # recycle connections after 1 hour
}

# Initialize database
db.init_app(app)

# Create tables
with app.app_context():
    db.create_all()

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    log_with_ip("Health check accessed")
    return jsonify({"status": "running"})

@app.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.get_json()
        
        # Validate input
        if not data or not data.get('email') or not data.get('password'):
            log_with_ip("Registration attempt with missing fields", "error")
            return jsonify({"error": "Email and password are required"}), 400
        
        email = data['email'].strip().lower()
        password = data['password']
        
        # Check if user already exists
        if User.query.filter_by(email=email).first():
            log_with_ip(f"Registration attempt with existing email: {email}", "warning")
            return jsonify({"error": "Email already registered"}), 400
        
        # Create new user
        password_hash = generate_password_hash(password)
        new_user = User(
            email=email,
            password_hash=password_hash,
            created_at=datetime.utcnow()
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        log_with_ip(f"New user registered: {email}")
        return jsonify({
            "message": "User registered successfully",
            "user": new_user.to_dict()
        }), 201
        
    except Exception as e:
        log_with_ip(f"Registration error: {str(e)}", "error")
        db.session.rollback()
        return jsonify({"error": "Registration failed"}), 500

@app.route('/login', methods=['POST'])
def login():
    """Authenticate user login"""
    try:
        data = request.get_json()
        
        # Validate input
        if not data or not data.get('email') or not data.get('password'):
            log_with_ip("Login attempt with missing fields", "error")
            return jsonify({"error": "Email and password are required"}), 400
        
        email = data['email'].strip().lower()
        password = data['password']
        
        log_with_ip(f"Login attempt for email: {email}")
        
        # Find user
        user = User.query.filter_by(email=email).first()
        
        if not user:
            log_with_ip(f"Login failed - email not found: {email}", "warning")
            return jsonify({"error": "Invalid email or password"}), 401
        
        # Check password
        if not check_password_hash(user.password_hash, password):
            log_with_ip(f"Login failed - wrong password for: {email}", "warning")
            return jsonify({"error": "Invalid email or password"}), 401
        
        log_with_ip(f"Login successful for: {email}")
        return jsonify({
            "message": "Login successful",
            "user": user.to_dict()
        }), 200
        
    except Exception as e:
        log_with_ip(f"Login error: {str(e)}", "error")
        return jsonify({"error": "Login failed"}), 500

if __name__ == '__main__':
    log_with_ip(f"Flask server starting on port 5000 - Logs stored at: {log_file_path}")
    app.run(debug=True, host='0.0.0.0', port=5000)
