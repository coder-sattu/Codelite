import os
import json
from datetime import datetime

class SecurityPrompt:
    """Dynamic security rule generation and analysis"""
    
    def __init__(self):
        self.rules = {
            'brute_force': {
                'max_attempts': 5,
                'time_window_minutes': 10,
                'block_duration_minutes': 30,
                'enabled': True
            },
            'suspicious_timing': {
                'max_attempts_per_minute': 3,
                'block_duration_minutes': 15,
                'enabled': True
            },
            'geo_anomaly': {
                'block_unusual_countries': True,
                'unusual_countries': ['CN', 'RU', 'KP'],
                'enabled': True
            },
            'user_agent_anomaly': {
                'block_bots': True,
                'suspicious_patterns': ['bot', 'crawler', 'scanner'],
                'enabled': True
            }
        }
    
    def generate_analysis_prompt(self, login_data):
        """Generate dynamic prompt for security analysis"""
        
        recent_attempts = login_data.get('recent_attempts', 0)
        ip_address = login_data.get('ip_address', 'Unknown')
        email = login_data.get('email', 'Unknown')
        user_agent = login_data.get('user_agent', 'Unknown')
        timestamp = login_data.get('timestamp', datetime.now())
        
        prompt = f"""
        You are a cybersecurity expert analyzing login attempts for potential threats. Analyze this data:

        LOGIN ATTEMPT DATA:
        - IP Address: {ip_address}
        - Email: {email}
        - User Agent: {user_agent}
        - Timestamp: {timestamp.isoformat() if timestamp else 'Unknown'}
        - Recent Failed Attempts (last 10 minutes): {recent_attempts}

        SECURITY RULES:
        {json.dumps(self.rules, indent=2)}

        ANALYSIS TASKS:
        1. Check for brute force patterns (exceeds {self.rules['brute_force']['max_attempts']} attempts in {self.rules['brute_force']['time_window_minutes']} minutes)
        2. Identify suspicious timing patterns
        3. Detect automated/bot behavior from user agent
        4. Flag geographic anomalies if applicable
        5. Assess overall threat level

        RESPONSE FORMAT:
        Return JSON object with:
        {{
            "threat_level": "low|medium|high|critical",
            "reason": "Clear explanation of detected threat",
            "block": true/false,
            "confidence": 0.0-1.0,
            "rules_triggered": ["rule1", "rule2"],
            "recommended_action": "block|monitor|allow"
        }}

        Consider:
        - Low threat: Suspicious but not immediately dangerous
        - Medium threat: Likely attack, should be blocked
        - High threat: Clear attack pattern, immediate block required
        - Critical threat: Severe attack, extended block duration
        """
        
        return prompt
    
    def get_rule_status(self):
        """Get current status of all security rules"""
        return {
            'rules': self.rules,
            'last_updated': datetime.now().isoformat(),
            'total_rules': len(self.rules)
        }
    
    def update_rule(self, rule_name, setting, value):
        """Update a specific security rule"""
        if rule_name in self.rules:
            if setting in self.rules[rule_name]:
                self.rules[rule_name][setting] = value
                return True
            elif setting in self.rules[rule_name]:
                self.rules[rule_name][setting] = value
                return True
        return False
    
    def add_custom_rule(self, rule_name, rule_config):
        """Add a new custom security rule"""
        self.rules[rule_name] = rule_config
        return True
    
    def export_rules(self):
        """Export rules to JSON file"""
        rules_data = {
            'security_rules': self.rules,
            'export_timestamp': datetime.now().isoformat(),
            'version': '1.0'
        }
        
        with open('ML/security_rules.json', 'w') as f:
            json.dump(rules_data, f, indent=2)
        
        return True
    
    def import_rules(self):
        """Import rules from JSON file"""
        try:
            with open('ML/security_rules.json', 'r') as f:
                data = json.load(f)
                if 'security_rules' in data:
                    self.rules.update(data['security_rules'])
                    return True
        except FileNotFoundError:
            return False
        except json.JSONDecodeError:
            return False
