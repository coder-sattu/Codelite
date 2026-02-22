from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User
from logger_config import logger, log_file_path, log_with_ip, log_system_info, log_system_summary, get_system_info
from datetime import datetime
import os
import sys

# Add ML directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'ML'))

# Import ML security system
try:
    from ip_blocker import IPBlocker
    ip_blocker = IPBlocker()
    ml_security_enabled = True
    print("🤖 ML Security System Enabled")
except Exception as e:
    print(f"⚠️  ML Security System Disabled: {e}")
    ip_blocker = None
    ml_security_enabled = False

app = Flask(__name__)

# Configure CORS to allow all origins
CORS(app, resources={r"/*": {"origins": "*"}})

# ────────────────────────────────────────────────
#            CHANGED: MySQL instead of SQLite
# ────────────────────────────────────────────────

# Option A: Hard-coded (replace with your real values)
# app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://your_username:your_password@localhost:3306/your_database_name'

# Option B: Recommended → use environment variable (best for security)
# export DATABASE_URL="mysql+pymysql://user:pass@host:3306/dbname"
# app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
#     'DATABASE_URL',
#     'mysql+pymysql://hackuser:password123@192.168.1.120:3306/Hackathon'
# )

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

# ────────────────────────────────────────────────
#          The rest of your code stays IDENTICAL
# ────────────────────────────────────────────────

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    log_with_ip("Health check accessed")
    return jsonify({"status": "running"})

@app.route('/system/info', methods=['GET'])
def system_info():
    """Get real-time system information"""
    try:
        system_data = get_system_info()
        
        if 'error' in system_data:
            return jsonify({"error": system_data['error']}), 500
            
        return jsonify(system_data)
    except Exception as e:
        log_with_ip(f"System info request error: {str(e)}", "error")
        return jsonify({"error": "Failed to get system information"}), 500

@app.route('/system/summary', methods=['GET'])
def system_summary():
    """Get system summary"""
    try:
        system_data = get_system_info()
        
        if 'error' in system_data:
            return jsonify({"error": system_data['error']}), 500
            
        summary = {
            'cpu_percent': system_data['cpu']['cpu_percent'],
            'memory_percent': system_data['memory']['percent'],
            'disk_percent': system_data['disk']['percent'],
            'hostname': system_data['hostname'],
            'timestamp': system_data['timestamp']
        }
        
        return jsonify(summary)
    except Exception as e:
        log_with_ip(f"System summary request error: {str(e)}", "error")
        return jsonify({"error": "Failed to get system summary"}), 500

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
    """Authenticate user login with ML security analysis"""
    try:
        data = request.get_json()
        
        # Validate input
        if not data or not data.get('email') or not data.get('password'):
            log_with_ip("Login attempt with missing fields", "error")
            return jsonify({"error": "Email and password are required"}), 400
        
        email = data['email'].strip().lower()
        password = data['password']
        
        log_with_ip(f"Login attempt for email: {email}")
        
        # ML Security Check
        if ml_security_enabled and ip_blocker:
            security_check = ip_blocker.check_login_attempt(email, password)
            
            if security_check.get('blocked'):
                log_with_ip(f"ACCESS BLOCKED: {security_check.get('reason')}", "warning")
                return jsonify({
                    "error": security_check.get('reason'),
                    "blocked": True,
                    "ip_address": security_check.get('ip_address'),
                    "threat_level": security_check.get('threat_level'),
                    "unblock_time": security_check.get('unblock_time')
                }), 403
        
        # Find user
        user = User.query.filter_by(email=email).first()
        
        if not user:
            log_with_ip(f"Login failed - email not found: {email}", "warning")
            # Record failed attempt
            if ml_security_enabled and ip_blocker:
                ip_blocker.record_login_result(email, success=False, threat_level='medium')
            return jsonify({"error": "Invalid email or password"}), 401
        
        # Check password
        if not check_password_hash(user.password_hash, password):
            log_with_ip(f"Login failed - wrong password for: {email}", "warning")
            # Record failed attempt
            if ml_security_enabled and ip_blocker:
                ip_blocker.record_login_result(email, success=False, threat_level='medium')
            return jsonify({"error": "Invalid email or password"}), 401
        
        # Successful login
        log_with_ip(f"Login successful for: {email}")
        
        # Record successful attempt
        if ml_security_enabled and ip_blocker:
            ip_blocker.record_login_result(email, success=True, threat_level='low')
        
        return jsonify({
            "message": "Login successful",
            "user": user.to_dict()
        }), 200
        
    except Exception as e:
        log_with_ip(f"Login error: {str(e)}", "error")
        return jsonify({"error": "Login failed"}), 500

@app.route('/security/status', methods=['GET'])
def security_status():
    """Get ML security system status"""
    if not ml_security_enabled or not ip_blocker:
        return jsonify({"error": "ML Security system not available"}), 503
    
    blocked_ips = ip_blocker.get_blocked_ips()
    rules_status = ip_blocker.prompt_manager.get_rule_status()
    
    return jsonify({
        "ml_security_enabled": ml_security_enabled,
        "blocked_ips_count": len(blocked_ips),
        "blocked_ips": blocked_ips[:10],  # Show first 10
        "security_rules": rules_status,
        "database_status": "connected" if ip_blocker.db_manager.connection else "disconnected"
    })

@app.route('/security/unblock', methods=['POST'])
def unblock_ip():
    """Manually unblock an IP address"""
    if not ml_security_enabled or not ip_blocker:
        return jsonify({"error": "ML Security system not available"}), 503
    
    data = request.get_json()
    if not data or not data.get('ip_address'):
        return jsonify({"error": "IP address required"}), 400
    
    ip_address = data['ip_address']
    if ip_blocker.unblock_ip(ip_address):
        log_with_ip(f"IP {ip_address} manually unblocked")
        return jsonify({"message": "IP unblocked successfully"})
    else:
        return jsonify({"error": "Failed to unblock IP"}), 500

@app.route('/security/rules', methods=['GET', 'POST'])
def manage_security_rules():
    """Manage security rules"""
    if not ml_security_enabled or not ip_blocker:
        return jsonify({"error": "ML Security system not available"}), 503
    
    if request.method == 'GET':
        # Get current rules
        rules = ip_blocker.prompt_manager.get_rule_status()
        return jsonify(rules)
    
    elif request.method == 'POST':
        # Update rules
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data provided"}), 400
        
        updated_rules = []
        for rule_name, rule_config in data.items():
            if ip_blocker.prompt_manager.update_rule(rule_name, 'enabled', rule_config):
                updated_rules.append(rule_name)
        
        if updated_rules:
            log_with_ip(f"Security rules updated: {', '.join(updated_rules)}")
            return jsonify({"message": f"Updated {len(updated_rules)} rules"})
        else:
            return jsonify({"error": "No valid rules updated"}), 400

@app.route('/memory-leak', methods=['POST'])
def trigger_memory_leak():
    """Trigger memory leak simulation for testing"""
    try:
        data = request.get_json() or {}
        duration_minutes = data.get('duration', 2)  # Default 2 minutes
        threshold_mb = data.get('threshold', 200)   # Default 200MB
        increment_mb = data.get('increment', 8)    # Default 8MB per cycle
        
        log_with_ip(f"Memory leak simulation triggered | Duration: {duration_minutes}min | Threshold: {threshold_mb}MB")
        
        # Import and run memory leak function in background
        import threading
        import sys
        import os
        
        # Add parent directory to path
        sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        
        def run_memory_leak():
            try:
                from simple_memory_leak import create_memory_leak
                create_memory_leak(duration_minutes=duration_minutes, threshold_mb=threshold_mb, increment_mb=increment_mb)
                log_with_ip("Memory leak simulation completed")
            except Exception as e:
                log_with_ip(f"Memory leak simulation error: {e}")
        
        # Start in background thread
        leak_thread = threading.Thread(target=run_memory_leak, daemon=True)
        leak_thread.start()
        
        return jsonify({
            "message": "Memory leak simulation started",
            "parameters": {
                "duration_minutes": duration_minutes,
                "threshold_mb": threshold_mb,
                "increment_mb": increment_mb
            },
            "note": "Check application_logs.txt for memory monitoring logs"
        })
        
    except Exception as e:
        log_with_ip(f"Error triggering memory leak: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/memory-status', methods=['GET'])
def get_memory_status():
    """Get current memory usage status"""
    try:
        import psutil
        import os
        
        process = psutil.Process(os.getpid())
        mem_info = process.memory_info()
        system_mem = psutil.virtual_memory()
        
        return jsonify({
            "process_memory": {
                "usage_mb": round(mem_info.rss / (1024 * 1024), 2),
                "usage_percent": round(process.memory_percent(), 2),
                "vms_mb": round(mem_info.vms / (1024 * 1024), 2)
            },
            "system_memory": {
                "total_gb": round(system_mem.total / (1024**3), 2),
                "available_gb": round(system_mem.available / (1024**3), 2),
                "used_gb": round(system_mem.used / (1024**3), 2),
                "percent": system_mem.percent
            },
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        log_with_ip(f"Error getting memory status: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/production-crash', methods=['POST'])
def trigger_production_crash():
    """Trigger production crash simulation for testing"""
    try:
        data = request.get_json() or {}
        crash_after_cycles = data.get('cycles', 5)  # Default 5 cycles
        
        log_with_ip(f"Production crash simulation triggered | Crash after: {crash_after_cycles} cycles")
        
        # Import and run production crash function in background
        import threading
        import sys
        import os
        
        # Add parent directory to path
        sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        
        def run_production_crash():
            try:
                from production_crash import ProductionCrashSimulator
                simulator = ProductionCrashSimulator()
                simulator.crash_after_cycles = crash_after_cycles
                simulator.run_simulation()
                log_with_ip("Production crash simulation completed")
            except Exception as e:
                log_with_ip(f"Production crash simulation error: {e}")
        
        # Start in background thread
        crash_thread = threading.Thread(target=run_production_crash, daemon=True)
        crash_thread.start()
        
        return jsonify({
            "message": "Production crash simulation started",
            "parameters": {
                "crash_after_cycles": crash_after_cycles
            },
            "note": "Check application_logs.txt for detailed production crash logs"
        })
        
    except Exception as e:
        log_with_ip(f"Error triggering production crash: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    # Log system information on startup
    print("🖥️  Collecting system information...")
    log_system_info()
    
    # Log startup message
    log_with_ip(f"Flask server starting on port 5000 - Logs stored at: {log_file_path}")
    print("🚀 Flask server starting...")
    print(f"📝 Logs will be stored in: {log_file_path}")
    print("🌐 Server will be available at: http://localhost:5000")
    print(f"🗄  Using MySQL database: {app.config['SQLALCHEMY_DATABASE_URI'].split('://')[0] if '://' in app.config['SQLALCHEMY_DATABASE_URI'] else 'unknown'}")
    print("📍 IP addresses will be logged for all requests")
    print("🖥️  System monitoring enabled - CPU, RAM, and disk usage will be tracked")
    
    # Log system summary every 5 minutes (300 seconds)
    import threading
    import time
    
    def periodic_system_log():
        """Log system summary periodically"""
        while True:
            time.sleep(300)  # 5 minutes
            log_system_summary()
    
    # Start background thread for periodic logging
    system_monitor_thread = threading.Thread(target=periodic_system_log, daemon=True)
    system_monitor_thread.start()
    print("📊 System monitoring thread started (logs every 5 minutes)")
    
    app.run(debug=True, host='0.0.0.0', port=5000)