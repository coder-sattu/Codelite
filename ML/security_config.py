import os
import requests
import json
from datetime import datetime

class SecurityConfig:
    """Security configuration and ML-based threat detection"""
    
    def __init__(self):
        self.groq_api_key = os.environ.get('GROQ_API_KEY', '')
        self.block_threshold = 5  # Block after 5 failed attempts
        self.block_duration_minutes = 30  # Block for 30 minutes
        self.analysis_prompt = """
        Analyze this login attempt and determine if it's a security threat.
        Consider patterns like:
        - Brute force attacks (multiple failed attempts from same IP)
        - Suspicious timing patterns
        - Unusual user agent patterns
        - Geographic anomalies
        Return JSON with: {"threat_level": "low/medium/high", "reason": "explanation", "block": true/false}
        """
    
    def analyze_login_attempt(self, ip_address, email, user_agent, timestamp, attempt_count, time_window_minutes=10):
        """Analyze login attempt using Groq API"""
        
        if not self.groq_api_key:
            return {"threat_level": "low", "reason": "Groq API key not configured", "block": False}
        
        try:
            # Prepare data for analysis
            analysis_data = {
                "ip_address": ip_address,
                "email": email,
                "user_agent": user_agent,
                "timestamp": timestamp.isoformat(),
                "attempt_count": attempt_count,
                "time_window_minutes": time_window_minutes,
                "current_time": datetime.now().isoformat()
            }
            
            # Create prompt for Groq
            prompt = f"""
            {self.analysis_prompt}
            
            Login attempt data:
            {json.dumps(analysis_data, indent=2)}
            
            Analyze and determine if this should be blocked.
            """
            
            # Call Groq API
            headers = {
                "Authorization": f"Bearer {self.groq_api_key}",
                "Content-Type": "application/json"
            }
            
            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers=headers,
                json={
                    "model": "mixtral-8x7b-32768",
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.1,
                    "max_tokens": 150
                }
            )
            
            if response.status_code == 200:
                result = response.json()
                if 'choices' in result and len(result['choices']) > 0:
                    content = result['choices'][0]['message']['content']
                    try:
                        return json.loads(content)
                    except:
                        return {"threat_level": "medium", "reason": "Analysis failed", "block": False}
            
            return {"threat_level": "low", "reason": "API call failed", "block": False}
            
        except Exception as e:
            return {"threat_level": "low", "reason": f"Analysis error: {str(e)}", "block": False}
    
    def should_block_ip(self, analysis_result):
        """Determine if IP should be blocked based on analysis"""
        return analysis_result.get('block', False)
    
    def get_block_message(self, analysis_result):
        """Get user-friendly block message"""
        reason = analysis_result.get('reason', 'Security policy violation')
        return f"Access blocked: {reason}"
