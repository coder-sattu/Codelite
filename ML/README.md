# 🤖 ML-Based Security System for Login Authentication

## 🎯 Overview

This advanced security system uses Machine Learning (Groq API) and rule-based analysis to detect and block suspicious login attempts in real-time.

## 🚀 Features

### **🔍 Intelligent Threat Detection**
- **Brute Force Detection**: Blocks IPs after 5 failed attempts in 10 minutes
- **Timing Pattern Analysis**: Detects automated attacks using timing analysis
- **User Agent Analysis**: Identifies bots and automated tools
- **Geographic Anomaly Detection**: Flags suspicious geographic locations
- **ML-Powered Analysis**: Uses Groq API for advanced threat assessment

### **🛡️ IP Blocking System**
- **Automatic Blocking**: Immediate IP blocking based on threat level
- **Temporary Blocks**: Configurable block duration (15-30 minutes)
- **Persistent Storage**: MySQL database for blocked IPs and attempts
- **Manual Override**: Admin can unblock IPs manually

### **📊 Comprehensive Logging**
- **IP Address Tracking**: Every attempt logged with client IP
- **Threat Classification**: Low/Medium/High/Critical threat levels
- **Block History**: Complete audit trail of all blocks/unblocks
- **Rule Management**: Dynamic security rule configuration

## 📁 Project Structure

```
ML/
├── security_config.py    # Groq API integration
├── database_manager.py  # MySQL IP blocking database
├── ip_blocker.py       # Main security logic
├── prompt.py           # Dynamic security rule engine
├── requirements.txt     # Python dependencies
└── README.md          # This file
```

## 🔧 Setup Instructions

### **1. Environment Variables**
```bash
# Groq API Key (required for ML analysis)
export GROQ_API_KEY=your_groq_api_key_here

# Database Configuration (for IP blocking)
export DB_HOST=localhost
export DB_USER=root
export DB_PASSWORD=Root%40123
export DB_NAME=login_db
export DB_PORT=3306
```

### **2. Install Dependencies**
```bash
cd ML
pip install -r requirements.txt
```

### **3. Database Setup**
```sql
-- The ML system creates these tables automatically:
CREATE TABLE blocked_ips (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ip_address VARCHAR(45) NOT NULL,
    reason TEXT,
    threat_level VARCHAR(20),
    blocked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    unblock_at TIMESTAMP NULL,
    is_active BOOLEAN DEFAULT TRUE
);

CREATE TABLE login_attempts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ip_address VARCHAR(45) NOT NULL,
    email VARCHAR(255),
    user_agent TEXT,
    attempt_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    success BOOLEAN DEFAULT FALSE,
    threat_level VARCHAR(20)
);
```

## 🌐 API Endpoints

### **Security Management**
- `GET /security/status` - Get system status and blocked IPs
- `POST /security/unblock` - Manually unblock an IP
- `GET /security/rules` - View current security rules
- `POST /security/rules` - Update security rules

### **Enhanced Login Endpoint**
- `POST /login` - Now includes ML analysis and IP blocking
- Returns detailed block information for blocked users
- Automatic threat level assessment

## 📝 Response Examples

### **Blocked User Response**
```json
{
  "error": "Too many failed attempts in last 10 minutes",
  "blocked": true,
  "ip_address": "192.168.1.100",
  "threat_level": "medium",
  "unblock_time": "2024-02-21T04:15:00Z"
}
```

### **Security Status Response**
```json
{
  "ml_security_enabled": true,
  "blocked_ips_count": 3,
  "blocked_ips": [
    {
      "ip_address": "192.168.1.100",
      "reason": "Brute force attack detected",
      "threat_level": "medium",
      "blocked_at": "2024-02-21T03:30:00Z",
      "unblock_at": "2024-02-21T04:00:00Z"
    }
  ],
  "security_rules": {
    "brute_force": {
      "max_attempts": 5,
      "time_window_minutes": 10,
      "block_duration_minutes": 30,
      "enabled": true
    }
  },
  "database_status": "connected"
}
```

## 🎨 Frontend Integration

The React frontend automatically handles blocked user responses:
- 🚫 **Block Messages**: Clear error display with block reason
- 📅 **Unblock Time**: Shows when access will be restored
- ⚠️ **Threat Level**: Visual indicator of threat severity
- 🌐 **IP Address**: Displays blocked IP address

## 🔒 Security Features

### **Automatic Protection**
- ✅ **Rate Limiting**: 5 attempts per 10 minutes
- ✅ **IP Blocking**: Temporary blocks for suspicious activity
- ✅ **ML Analysis**: Groq-powered threat detection
- ✅ **Rule Engine**: Customizable security policies
- ✅ **Audit Trail**: Complete logging of all activities

### **Admin Controls**
- ✅ **Manual Unblock**: Override automatic blocks
- ✅ **Rule Management**: Enable/disable security features
- ✅ **Real-time Monitoring**: Live security status dashboard
- ✅ **Database Management**: Persistent IP and attempt storage

## 🚀 Getting Started

1. **Set up Groq API**: Get your API key from [Groq Console](https://console.groq.com/)
2. **Configure Database**: Set up MySQL with the provided schema
3. **Install Dependencies**: Run `pip install -r ML/requirements.txt`
4. **Start Backend**: The system integrates with existing Flask app
5. **Test Security**: Try multiple failed logins to trigger blocking

## 🎯 Use Cases

### **Brute Force Protection**
```bash
# Attacker tries 6+ times rapidly
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "wrong1"}'
# Response: {"blocked": true, "reason": "Too many failed attempts"}
```

### **Bot Detection**
```bash
# Automated bot attempts login
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -H "User-Agent: bot-scanner/1.0" \
  -d '{"email": "test@example.com", "password": "wrong1"}'
# Response: {"blocked": true, "reason": "Automated bot detected"}
```

## 🔐 Security Best Practices

1. **Monitor Logs**: Regularly check `backend/Logs/application_logs.txt`
2. **Review Blocks**: Use `/security/status` to monitor blocked IPs
3. **Adjust Rules**: Fine-tune security rules based on patterns
4. **Update API Key**: Keep Groq API key secure and current
5. **Database Backup**: Regular backups of security tables

## 📞 Troubleshooting

### **ML System Not Working**
- Check `GROQ_API_KEY` environment variable
- Verify Groq API key is valid
- Check MySQL connection and database tables
- Review ML/security_rules.json file

### **IPs Not Being Blocked**
- Check if `ml_security_enabled` is True in backend logs
- Verify database connection in security status endpoint
- Review security rules are enabled

---

**🎉 This ML-based security system provides enterprise-grade protection for your login authentication!**
