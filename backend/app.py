from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os
import json
import datetime
import psutil

# Add parent directory to path to import existing modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

app = Flask(__name__)
CORS(app)

# Global variables to store analysis results
latest_analysis = {
    "timestamp": None,
    "issues": [],
    "metrics": {},
    "status": "No analysis run yet"
}

# Import existing AI agent
try:
    from ai_agent import AIAgent
    ai_agent = AIAgent()
except ImportError:
    print("Warning: AI agent not found, using mock responses")
    ai_agent = None

@app.route('/api/run-log-analysis', methods=['POST'])
def run_log_analysis():
    """Run comprehensive log analysis"""
    try:
        # Import and run the comprehensive log test
        from comprehensive_log_test import run_comprehensive_test
        
        # Run the analysis
        results = run_comprehensive_test()
        
        # Store results
        latest_analysis.update({
            "timestamp": datetime.datetime.now().isoformat(),
            "issues": results.get("issues", []),
            "metrics": results.get("metrics", {}),
            "status": "Analysis completed successfully"
        })
        
        return jsonify({
            "success": True,
            "message": "Log analysis completed",
            "results": latest_analysis
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e),
            "message": "Failed to run log analysis"
        }), 500

@app.route('/api/latest-analysis', methods=['GET'])
def get_latest_analysis():
    """Get the latest analysis results"""
    return jsonify(latest_analysis)

@app.route('/api/chatbot', methods=['POST'])
def chatbot():
    """AI chatbot endpoint"""
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        
        if ai_agent:
            # Use existing AI agent for responses
            response = ai_agent.process_message(user_message)
        else:
            # Mock responses for testing
            response = generate_mock_response(user_message)
        
        return jsonify({
            "success": True,
            "response": response,
            "timestamp": datetime.datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e),
            "message": "Failed to process chatbot request"
        }), 500

@app.route('/api/system-status', methods=['GET'])
def get_system_status():
    """Get current system status"""
    try:
        # Get system metrics
        cpu_percent = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        system_status = {
            "timestamp": datetime.datetime.now().isoformat(),
            "cpu": {
                "usage_percent": cpu_percent,
                "status": "healthy" if cpu_percent < 80 else "warning"
            },
            "memory": {
                "usage_percent": memory.percent,
                "available_gb": round(memory.available / (1024**3), 2),
                "status": "healthy" if memory.percent < 85 else "warning"
            },
            "disk": {
                "usage_percent": round((disk.used / disk.total) * 100, 2),
                "free_gb": round(disk.free / (1024**3), 2),
                "status": "healthy" if (disk.used / disk.total) < 0.9 else "warning"
            },
            "analysis_status": latest_analysis["status"],
            "last_analysis": latest_analysis["timestamp"]
        }
        
        return jsonify(system_status)
        
    except Exception as e:
        return jsonify({
            "error": str(e),
            "message": "Failed to get system status"
        }), 500

def generate_mock_response(message):
    """Generate mock responses for testing"""
    message_lower = message.lower()
    
    if 'memory leak' in message_lower:
        return "I detected a memory leak pattern in your logs. The issue appears to be in the authentication service where memory usage increases by 15MB per hour. I recommend restarting the service and implementing memory profiling to identify the root cause."
    
    elif 'database' in message_lower or 'db' in message_lower:
        return "Database analysis shows connection pool exhaustion. Current connections: 48/50. The system is automatically scaling the connection pool and implementing connection throttling to resolve this issue."
    
    elif 'crash' in message_lower:
        return "Crash analysis detected 3 service restarts in the last hour. The pattern suggests a resource exhaustion issue. I recommend checking memory usage and implementing health checks before service restart."
    
    elif 'network' in message_lower:
        return "Network analysis shows increased latency to external APIs. Average response time: 2.3s (normal: <500ms). The system is implementing circuit breakers and retry logic to handle this."
    
    elif 'disk' in message_lower:
        return "Disk usage is at 87% capacity. I recommend cleaning up log files and implementing automated log rotation to prevent disk full issues."
    
    else:
        return f"I understand you're asking about: '{message}'. Based on the latest log analysis, I found {len(latest_analysis['issues'])} issues that need attention. Would you like me to explain any specific issue in detail?"

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.datetime.now().isoformat(),
        "version": "1.0.0"
    })

if __name__ == '__main__':
    print("Starting Agentic AI Dashboard Backend...")
    print("Available endpoints:")
    print("  POST /api/run-log-analysis - Run comprehensive log analysis")
    print("  GET /api/latest-analysis - Get latest analysis results")
    print("  POST /api/chatbot - Chat with AI assistant")
    print("  GET /api/system-status - Get current system status")
    print("  GET /health - Health check")
    print("\nBackend running on http://localhost:5001")
    
    app.run(host='0.0.0.0', port=5001, debug=True)
