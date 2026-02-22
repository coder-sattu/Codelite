from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import logging
from datetime import datetime
import sys
import os

# Add the dashboard directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'dashboard', 'Codelite'))

from ai_agent import AIAgent
from problem_solver import ProblemSolver
from anomaly_detection.engine import AnomalyDetectionEngine

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})  # Enable CORS for all origins

# Initialize components
ai_agent = AIAgent()
problem_solver = ProblemSolver()
anomaly_engine = AnomalyDetectionEngine()

# Store current state
current_metrics = {
    "cpu_usage": 35,
    "gpu_usage": 20,
    "mem_usage": 45,
    "restart_count": 1,
    "db_conns": 30,
    "idle_conns": 2,
}

current_incidents = []
system_logs = [
    "System started successfully",
    "All services initialized",
    "Monitoring active"
]

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    })

@app.route('/api/metrics', methods=['GET'])
def get_metrics():
    """Get current system metrics"""
    return jsonify({
        "metrics": current_metrics,
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/metrics', methods=['POST'])
def update_metrics():
    """Update system metrics"""
    global current_metrics
    try:
        new_metrics = request.json
        current_metrics.update(new_metrics)
        
        # Run anomaly detection
        logs = {"last_err": system_logs[-1] if system_logs else "No errors"}
        detection_result = anomaly_engine.run_diagnostics(current_metrics, logs)
        
        # Update incidents
        global current_incidents
        current_incidents = detection_result.get("incidents", [])
        
        return jsonify({
            "status": "success",
            "metrics": current_metrics,
            "detection_result": detection_result,
            "incidents": current_incidents
        })
        
    except Exception as e:
        logger.error(f"Error updating metrics: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/incidents', methods=['GET'])
def get_incidents():
    """Get current incidents"""
    return jsonify({
        "incidents": current_incidents,
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/analyze', methods=['POST'])
def analyze_problem():
    """Analyze problem using AI"""
    try:
        data = request.json
        problem_type = data.get('problem_type')
        metrics = data.get('metrics', current_metrics)
        logs = data.get('logs', system_logs)
        
        # Get AI analysis
        analysis = ai_agent.analyze_problem(problem_type, metrics, logs)
        
        return jsonify({
            "status": "success",
            "analysis": analysis
        })
        
    except Exception as e:
        logger.error(f"Error analyzing problem: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/solve', methods=['POST'])
def solve_problem():
    """Solve problem automatically"""
    try:
        data = request.json
        problem_type = data.get('problem_type')
        severity = data.get('severity', 'HIGH')
        
        # Get solution based on problem type
        if problem_type.lower() == "memory_leak":
            solution = problem_solver.solve_memory_leak(severity)
        elif problem_type.lower() == "crash_loop":
            solution = problem_solver.solve_crash_loop(severity)
        elif problem_type.lower() == "db_saturation":
            solution = problem_solver.solve_db_saturation(severity)
        else:
            solution = {
                "problem_type": problem_type,
                "error": "Unknown problem type",
                "actions_taken": [],
                "success": False
            }
        
        return jsonify({
            "status": "success",
            "solution": solution
        })
        
    except Exception as e:
        logger.error(f"Error solving problem: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/chat', methods=['POST'])
def chat_with_ai():
    """Chat with AI agent"""
    try:
        data = request.json
        user_message = data.get('message')
        
        if not user_message:
            return jsonify({"error": "Message is required"}), 400
        
        # Get AI response
        response = ai_agent.chat_with_user(user_message, current_metrics, current_incidents)
        
        return jsonify({
            "status": "success",
            "response": response,
            "timestamp": datetime.now().isoformat()
        })
        
    except Exception as e:
        logger.error(f"Error in chat: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/health-report', methods=['GET'])
def get_health_report():
    """Get comprehensive health report"""
    try:
        report = ai_agent.generate_system_health_report(current_metrics, current_incidents)
        return jsonify({
            "status": "success",
            "report": report
        })
        
    except Exception as e:
        logger.error(f"Error generating health report: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/logs', methods=['GET'])
def get_logs():
    """Get system logs"""
    return jsonify({
        "logs": system_logs[-50:],  # Return last 50 logs
        "timestamp": datetime.now().isoformat()
    })

@app.route('/api/logs', methods=['POST'])
def add_log():
    """Add a new log entry"""
    try:
        data = request.json
        log_message = data.get('message')
        
        if log_message:
            system_logs.append(f"[{datetime.now().strftime('%H:%M:%S')}] {log_message}")
            # Keep only last 100 logs
            if len(system_logs) > 100:
                system_logs.pop(0)
        
        return jsonify({
            "status": "success",
            "message": "Log added successfully"
        })
        
    except Exception as e:
        logger.error(f"Error adding log: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/api/trigger-incident', methods=['POST'])
def trigger_incident():
    """Trigger a test incident"""
    try:
        data = request.json
        incident_type = data.get('type')
        
        # Update metrics to trigger incident
        if incident_type == 'memory':
            current_metrics.update({
                "mem_usage": 85,
                "restart_count": 1,
                "db_conns": 30
            })
        elif incident_type == 'crash':
            current_metrics.update({
                "mem_usage": 50,
                "restart_count": 7,
                "db_conns": 30
            })
        elif incident_type == 'db':
            current_metrics.update({
                "mem_usage": 50,
                "restart_count": 1,
                "db_conns": 98
            })
        
        # Run detection
        logs = {"last_err": f"Test {incident_type} incident triggered"}
        detection_result = anomaly_engine.run_diagnostics(current_metrics, logs)
        current_incidents = detection_result.get("incidents", [])
        
        return jsonify({
            "status": "success",
            "incident_type": incident_type,
            "metrics": current_metrics,
            "incidents": current_incidents
        })
        
    except Exception as e:
        logger.error(f"Error triggering incident: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    logger.info("Starting AI-Powered Incident Response System API Server")
    app.run(host='0.0.0.0', port=5000, debug=True)
