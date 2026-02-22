import os
import json
import requests
from datetime import datetime
from typing import Dict, List, Optional
import logging
import urllib3

# Disable SSL warnings for development
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class AIAgent:
    """AI-powered problem solving agent using Groq API"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv('GROQ_API_KEY', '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')
        self.base_url = "https://api.groq.com/openai/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    def _call_groq_api(self, messages: List[Dict], model: str = "llama-3.3-70b-versatile") -> str:
        """Make API call to Groq"""
        try:
            payload = {
                "model": model,
                "messages": messages,
                "temperature": 0.7,
                "max_tokens": 1024
            }
            
            # Create session with retry strategy and SSL configuration
            session = requests.Session()
            retry_strategy = requests.adapters.Retry(
                total=3,
                backoff_factor=1,
                status_forcelist=[429, 500, 502, 503, 504],
            )
            adapter = requests.adapters.HTTPAdapter(max_retries=retry_strategy)
            session.mount("http://", adapter)
            session.mount("https://", adapter)
            
            # Make request with SSL verification disabled for development
            response = session.post(
                self.base_url, 
                headers=self.headers, 
                json=payload, 
                timeout=30,
                verify=False  # Disable SSL verification for development
            )
            response.raise_for_status()
            
            result = response.json()
            return result['choices'][0]['message']['content']
            
        except requests.exceptions.SSLError as e:
            logger.error(f"SSL Error: {e}")
            return "Error: SSL connection failed. Please check your network connection."
        except requests.exceptions.RequestException as e:
            logger.error(f"API call failed: {e}")
            return f"Error: Unable to connect to AI service - {str(e)}"
        except KeyError as e:
            logger.error(f"Unexpected API response format: {e}")
            return "Error: Invalid response from AI service"
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return f"Error: {str(e)}"
    
    def analyze_problem(self, problem_type: str, metrics: Dict, logs: List[str] = None) -> Dict:
        """Analyze system problem and provide solution"""
        
        system_prompt = """You are an expert DevOps AI agent specializing in cloud infrastructure problem diagnosis and resolution. 
        Analyze the provided system metrics and logs to identify problems and provide actionable solutions.
        
        For each problem, provide:
        1. Problem identification
        2. Root cause analysis
        3. Immediate remediation steps
        4. Long-term prevention recommendations
        
        Be specific, actionable, and prioritize system stability."""
        
        user_prompt = f"""
        Problem Type: {problem_type}
        
        Current System Metrics:
        - CPU Usage: {metrics.get('cpu_usage', 'N/A')}%
        - Memory Usage: {metrics.get('mem_usage', 'N/A')}%
        - GPU Usage: {metrics.get('gpu_usage', 'N/A')}%
        - Database Connections: {metrics.get('db_conns', 'N/A')}%
        - Restart Count: {metrics.get('restart_count', 'N/A')}
        - Idle Connections: {metrics.get('idle_conns', 'N/A')}
        
        Recent Logs:
        {chr(10).join([str(log) for log in (logs[-5:] if logs else ['No logs available']) if log is not None])}
        
        Timestamp: {datetime.now().isoformat()}
        
        Please analyze this situation and provide comprehensive problem analysis and solution.
        """
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        # Try AI analysis first
        ai_response = self._call_groq_api(messages)
        
        # Check if AI analysis failed
        if ai_response.startswith("Error:"):
            # Fallback to rule-based analysis
            ai_response = self._fallback_analysis(problem_type, metrics, logs)
        
        return {
            "problem_type": problem_type,
            "analysis": ai_response,
            "timestamp": datetime.now().isoformat(),
            "metrics": metrics,
            "severity": self._determine_severity(problem_type, metrics)
        }
    
    def _fallback_analysis(self, problem_type: str, metrics: Dict, logs: List[str] = None) -> str:
        """Fallback rule-based analysis when AI is unavailable"""
        
        if problem_type.lower() == "memory_leak":
            mem_usage = metrics.get('mem_usage', 0)
            return f"""**Problem Identification:**
Memory leak detected with usage at {mem_usage}%.

**Root Cause Analysis:**
Continuous memory growth indicates lack of garbage collection or memory leaks in applications.

**Immediate Remediation:**
1. Clear system caches and temporary files
2. Restart affected services
3. Monitor memory usage after restart

**Long-term Prevention:**
1. Implement memory monitoring alerts
2. Optimize application memory usage
3. Schedule regular service restarts"""
        
        elif problem_type.lower() == "crash_loop":
            restart_count = metrics.get('restart_count', 0)
            return f"""**Problem Identification:**
Crash loop detected with {restart_count} restarts.

**Root Cause Analysis:**
Service instability causing repeated restarts, possibly due to configuration issues or resource constraints.

**Immediate Remediation:**
1. Check system resources availability
2. Clear temporary files and caches
3. Reset service configurations
4. Implement gradual restart with backoff

**Long-term Prevention:**
1. Increase resource allocation
2. Improve error handling in services
3. Implement health checks"""
        
        elif problem_type.lower() == "db_saturation":
            db_conns = metrics.get('db_conns', 0)
            return f"""**Problem Identification:**
Database connection pool saturation at {db_conns}%.

**Root Cause Analysis:**
Too many active connections or idle connections not being properly released.

**Immediate Remediation:**
1. Kill idle database connections
2. Optimize connection pool settings
3. Clear database cache
4. Restart database service if needed

**Long-term Prevention:**
1. Implement connection timeout settings
2. Monitor connection pool usage
3. Optimize database queries"""
        
        else:
            return f"""**Problem Identification:**
{problem_type} issue detected.

**Root Cause Analysis:**
System anomaly requiring investigation.

**Immediate Remediation:**
1. Check system logs for errors
2. Monitor resource usage
3. Restart affected services if necessary

**Long-term Prevention:**
1. Implement comprehensive monitoring
2. Set up alerting for similar issues"""
    
    def _determine_severity(self, problem_type: str, metrics: Dict) -> str:
        """Determine problem severity based on metrics"""
        if problem_type.lower() == "memory_leak":
            mem_usage = metrics.get('mem_usage', 0)
            if mem_usage >= 90:
                return "CRITICAL"
            elif mem_usage >= 80:
                return "HIGH"
            elif mem_usage >= 70:
                return "MEDIUM"
            else:
                return "LOW"
        
        elif problem_type.lower() == "crash_loop":
            restart_count = metrics.get('restart_count', 0)
            if restart_count >= 10:
                return "CRITICAL"
            elif restart_count >= 7:
                return "HIGH"
            elif restart_count >= 5:
                return "MEDIUM"
            else:
                return "LOW"
        
        elif problem_type.lower() == "db_saturation":
            db_conns = metrics.get('db_conns', 0)
            if db_conns >= 98:
                return "CRITICAL"
            elif db_conns >= 95:
                return "HIGH"
            elif db_conns >= 90:
                return "MEDIUM"
            else:
                return "LOW"
        
        return "MEDIUM"
    
    def generate_system_health_report(self, metrics: Dict, incidents: List[Dict]) -> Dict:
        """Generate comprehensive system health report"""
        
        system_prompt = """You are a senior DevOps engineer providing a comprehensive system health report.
        Analyze the current metrics and incident history to provide:
        1. Overall system health assessment
        2. Performance analysis
        3. Risk assessment
        4. Recommendations for optimization
        5. Priority action items"""
        
        user_prompt = f"""
        Current System Metrics:
        - CPU Usage: {metrics.get('cpu_usage', 'N/A')}%
        - Memory Usage: {metrics.get('mem_usage', 'N/A')}%
        - GPU Usage: {metrics.get('gpu_usage', 'N/A')}%
        - Database Connections: {metrics.get('db_conns', 'N/A')}%
        - Restart Count: {metrics.get('restart_count', 'N/A')}
        
        Recent Incidents ({len(incidents)}):
        {json.dumps(incidents[-3:], indent=2) if incidents else 'No recent incidents'}
        
        Please provide a comprehensive system health report.
        """
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        ai_response = self._call_groq_api(messages)
        
        return {
            "health_report": ai_response,
            "timestamp": datetime.now().isoformat(),
            "metrics_summary": metrics,
            "incident_count": len(incidents)
        }
    
    def chat_with_user(self, user_message: str, metrics: Dict, incidents: List[Dict]) -> str:
        """Handle user chat interactions"""
        
        system_prompt = """You are a friendly and knowledgeable DevOps AI assistant. 
        You help users monitor and manage their cloud infrastructure.
        Be helpful, concise, and provide actionable insights.
        If users ask about system status, use the provided metrics and incidents."""
        
        context = f"""
        Current System Status:
        - CPU: {metrics.get('cpu_usage', 'N/A')}%
        - Memory: {metrics.get('mem_usage', 'N/A')}%
        - GPU: {metrics.get('gpu_usage', 'N/A')}%
        - DB Connections: {metrics.get('db_conns', 'N/A')}%
        - Restarts: {metrics.get('restart_count', 'N/A')}
        - Active Incidents: {len(incidents)}
        
        Recent Incidents: {json.dumps(incidents[-2:], indent=2) if incidents else 'None'}
        """
        
        user_prompt = f"{context}\n\nUser: {user_message}"
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
        
        # Try AI response first
        ai_response = self._call_groq_api(messages)
        
        # Check if AI response failed
        if ai_response.startswith("Error:"):
            # Fallback to rule-based responses
            ai_response = self._fallback_chat(user_message, metrics, incidents)
        
        return ai_response
    
    def _fallback_chat(self, user_message: str, metrics: Dict, incidents: List[Dict]) -> str:
        """Fallback rule-based chat when AI is unavailable"""
        
        message_lower = user_message.lower().strip()
        
        if any(word in message_lower for word in ['hello', 'hi', 'hey']):
            return f"Hello! 👋 I'm your DevOps AI assistant. Current system status: CPU {metrics.get('cpu_usage', 'N/A')}%, Memory {metrics.get('mem_usage', 'N/A')}%. How can I help you?"
        
        elif any(word in message_lower for word in ['status', 'health', 'how']):
            return f"""Current System Status:
📊 CPU: {metrics.get('cpu_usage', 'N/A')}%
💾 Memory: {metrics.get('mem_usage', 'N/A')}%
🎮 GPU: {metrics.get('gpu_usage', 'N/A')}%
🗄️ DB Connections: {metrics.get('db_conns', 'N/A')}%
🔄 Restarts: {metrics.get('restart_count', 'N/A')}
🚨 Active Incidents: {len(incidents)}

System is {'healthy' if metrics.get('mem_usage', 0) < 80 and metrics.get('restart_count', 0) < 5 and metrics.get('db_conns', 0) < 95 else 'showing alerts'}."""
        
        elif any(word in message_lower for word in ['incident', 'problem', 'issue']):
            if incidents:
                return f"I see {len(incidents)} active incident(s): {', '.join([i.get('incident_type', 'Unknown') for i in incidents])}. Would you like me to analyze any specific incident?"
            else:
                return "No active incidents detected. System is running smoothly!"
        
        elif any(word in message_lower for word in ['help', 'what', 'assist']):
            return """I can help you with:
📊 System status and health metrics
🚨 Incident analysis and resolution
💡 Performance recommendations
🔧 Automated problem solving

Try asking me about 'status', 'health', or 'incidents'!"""
        
        else:
            return f"I understand you're asking about: '{user_message}'. Current system is {'healthy' if metrics.get('mem_usage', 0) < 80 else 'showing memory pressure'} with {len(incidents)} active incidents. How can I assist you further?"
