from security_config import SecurityConfig
from database_manager import DatabaseManager
from prompt import SecurityPrompt
from flask import request
from datetime import datetime
import os

class IPBlocker:
    """Main IP blocking system with ML analysis"""
    
    def __init__(self):
        self.security_config = SecurityConfig()
        
        # Use MySQL only
        self.db_manager = DatabaseManager()
        if self.db_manager.connect():
            self.db_type = 'mysql'
            print("🗄️  Using MySQL for security database")
            self.db_manager.create_tables()
        else:
            raise Exception("MySQL connection failed - security system requires MySQL")
        
        self.prompt_manager = SecurityPrompt()
        
    def check_login_attempt(self, email, password, user_agent=None):
        """Check if login attempt should be blocked"""
        
        # Get client IP
        ip_address = self._get_client_ip()
        user_agent = user_agent or request.headers.get('User-Agent', 'Unknown')
        
        # Check if IP is already blocked
        if self.db_manager.is_ip_blocked(ip_address):
            return {
                'blocked': True,
                'reason': 'IP is currently blocked',
                'ip_address': ip_address,
                'unblock_time': self._get_unblock_time(ip_address)
            }
        
        # Get recent failed attempts
        recent_attempts = self.db_manager.get_recent_attempts(ip_address)
        
        # Prepare data for analysis
        login_data = {
            'ip_address': ip_address,
            'email': email,
            'user_agent': user_agent,
            'timestamp': datetime.now(),
            'recent_attempts': recent_attempts
        }
        
        # Check basic threshold rule
        if recent_attempts >= self.security_config.block_threshold:
            block_reason = f"Too many failed attempts ({recent_attempts} in last 10 minutes)"
            self._block_ip(ip_address, block_reason, 'medium')
            return {
                'blocked': True,
                'reason': block_reason,
                'ip_address': ip_address,
                'unblock_time': self._get_unblock_time(ip_address)
            }
        
        # ML Analysis (if Groq API is configured)
        if self.security_config.groq_api_key:
            analysis_result = self._analyze_with_ml(login_data)
            if self.security_config.should_block_ip(analysis_result):
                self._block_ip(ip_address, analysis_result.get('reason'), analysis_result.get('threat_level'))
                return {
                    'blocked': True,
                    'reason': analysis_result.get('reason'),
                    'ip_address': ip_address,
                    'threat_level': analysis_result.get('threat_level'),
                    'unblock_time': self._get_unblock_time(ip_address)
                }
        
        return {'blocked': False, 'ip_address': ip_address}
    
    def record_login_result(self, email, success=False, threat_level='low'):
        """Record login attempt result"""
        ip_address = self._get_client_ip()
        user_agent = request.headers.get('User-Agent', 'Unknown')
        
        self.db_manager.record_login_attempt(
            ip_address, email, user_agent, success, threat_level
        )
    
    def _get_client_ip(self):
        """Get client IP address"""
        if request:
            # Check for forwarded IP (behind proxy/load balancer)
            if request.headers.get('X-Forwarded-For'):
                return request.headers.get('X-Forwarded-For').split(',')[0].strip()
            elif request.headers.get('X-Real-IP'):
                return request.headers.get('X-Real-IP')
            else:
                return request.remote_addr
        return 'Unknown'
    
    def _analyze_with_ml(self, login_data):
        """Analyze login attempt using Groq API"""
        try:
            # Generate dynamic prompt
            prompt = self.prompt_manager.generate_analysis_prompt(login_data)
            
            # Call Groq API (simplified version)
            import requests
            
            headers = {
                "Authorization": f"Bearer {self.security_config.groq_api_key}",
                "Content-Type": "application/json"
            }
            
            response = requests.post(
                "https://api.groq.com/openai/v1/chat/completions",
                headers=headers,
                json={
                    "model": "mixtral-8x7b-32768",
                    "messages": [{"role": "user", "content": prompt}],
                    "temperature": 0.1,
                    "max_tokens": 200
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
    
    def _block_ip(self, ip_address, reason, threat_level):
        """Block an IP address"""
        self.db_manager.block_ip(
            ip_address, reason, threat_level, 
            self.security_config.block_duration_minutes
        )
    
    def _get_unblock_time(self, ip_address):
        """Get unblock time for a blocked IP"""
        if not self.db_manager.connect():
            return None
        
        cursor = self.db_manager.connection.cursor()
        cursor.execute("""
            SELECT unblock_at FROM blocked_ips 
            WHERE ip_address = %s AND is_active = TRUE
        """, (ip_address,))
        
        result = cursor.fetchone()
        cursor.close()
        
        if result and result[0]:
            return result[0].isoformat()
        return None
    
    def get_blocked_ips(self):
        """Get list of currently blocked IPs"""
        if not self.db_manager.connect():
            return []
        
        results = self.db_manager.get_blocked_ips()
        return results
    
    def unblock_ip(self, ip_address):
        """Manually unblock an IP"""
        if not self.db_manager.connect():
            return False
        return self.db_manager.unblock_ip(ip_address)
    
    def cleanup_expired_blocks(self):
        """Clean up expired blocks"""
        self.db_manager.cleanup_old_blocks()
    
    def close(self):
        """Close database connection"""
        self.db_manager.close()
