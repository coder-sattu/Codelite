import mysql.connector
from mysql.connector import Error
from datetime import datetime, timedelta
import os

class DatabaseManager:
    """Manage IP blocking database operations"""
    
    def __init__(self):
        self.db_config = {
            'host': '192.168.1.120',
            'user': 'hackuser',
            'password': 'password123',
            'database': 'Hackathon',
            'port': '3306'
        }
        self.connection = None
        # Don't connect in __init__ - let the IPBlocker handle the connection error
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = mysql.connector.connect(**self.db_config)
            return True
        except Error as e:
            print(f"Database connection error: {e}")
            return False
    
    def create_tables(self):
        """Create necessary tables for IP blocking"""
        if not self.connect():
            return
        
        cursor = self.connection.cursor()
        
        # Create blocked_ips table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS blocked_ips (
                id INT AUTO_INCREMENT PRIMARY KEY,
                ip_address VARCHAR(45) NOT NULL,
                reason TEXT,
                threat_level VARCHAR(20),
                blocked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                unblock_at TIMESTAMP NULL,
                INDEX idx_ip (ip_address)
            )
        """)
        
        # Create login_attempts table for tracking
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS login_attempts (
                id INT AUTO_INCREMENT PRIMARY KEY,
                ip_address VARCHAR(45) NOT NULL,
                email VARCHAR(255),
                user_agent TEXT,
                attempt_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                success BOOLEAN DEFAULT FALSE,
                threat_level VARCHAR(20),
                INDEX idx_ip_time (ip_address, attempt_time),
                INDEX idx_email (email)
            )
        """)
        
        self.connection.commit()
        cursor.close()
        print("✅ Database tables created/verified")
    
    def block_ip(self, ip_address, reason, threat_level, duration_minutes=30):
        """Block an IP address"""
        if not self.connect():
            return False
        
        cursor = self.connection.cursor()
        
        # Check if IP is already blocked
        cursor.execute("SELECT id FROM blocked_ips WHERE ip_address = %s", (ip_address,))
        if cursor.fetchone():
            cursor.close()
            return False  # Already blocked
        
        # Insert new block record
        unblock_time = datetime.now() + timedelta(minutes=duration_minutes)
        cursor.execute("""
            INSERT INTO blocked_ips (ip_address, reason, threat_level, unblock_at)
            VALUES (%s, %s, %s, %s)
        """, (ip_address, reason, threat_level, unblock_time))
        
        self.connection.commit()
        cursor.close()
        print(f"🚫 IP {ip_address} blocked: {reason}")
        return True
    
    def is_ip_blocked(self, ip_address):
        """Check if IP is currently blocked"""
        if not self.connect():
            return False
        
        cursor = self.connection.cursor()
        cursor.execute("""
            SELECT id FROM blocked_ips 
            WHERE ip_address = %s 
            AND (unblock_at IS NULL OR unblock_at > NOW())
        """, (ip_address,))
        
        result = cursor.fetchone()
        cursor.close()
        return result is not None
    
    def record_login_attempt(self, ip_address, email, user_agent, success=False, threat_level='low'):
        """Record login attempt in database"""
        if not self.connect():
            return
        
        cursor = self.connection.cursor()
        cursor.execute("""
            INSERT INTO login_attempts (ip_address, email, user_agent, success, threat_level)
            VALUES (%s, %s, %s, %s, %s)
        """, (ip_address, email, user_agent, success, threat_level))
        
        self.connection.commit()
        cursor.close()
    
    def get_recent_attempts(self, ip_address, minutes=10):
        """Get recent failed attempts from an IP"""
        if not self.connect():
            return 0
        
        cursor = self.connection.cursor()
        cursor.execute("""
            SELECT COUNT(*) FROM login_attempts 
            WHERE ip_address = %s 
            AND success = FALSE 
            AND attempt_time >= DATE_SUB(NOW(), INTERVAL %s MINUTE)
        """, (ip_address, minutes))
        
        result = cursor.fetchone()[0]
        cursor.close()
        return result
    
    def cleanup_old_blocks(self):
        """Remove expired blocks - delete instead of updating is_active"""
        if not self.connect():
            return
        
        cursor = self.connection.cursor()
        cursor.execute("""
            DELETE FROM blocked_ips 
            WHERE unblock_at <= NOW()
        """)
        
        self.connection.commit()
        cursor.close()
    
    def get_blocked_ips(self):
        """Get list of currently blocked IPs"""
        if not self.connect():
            return []
        
        cursor = self.connection.cursor()
        cursor.execute("""
            SELECT ip_address, reason, threat_level, blocked_at, unblock_at 
            FROM blocked_ips 
            WHERE unblock_at IS NULL OR unblock_at > NOW()
            ORDER BY blocked_at DESC
        """)
        
        results = cursor.fetchall()
        cursor.close()
        
        return [
            {
                'ip_address': row[0],
                'reason': row[1],
                'threat_level': row[2],
                'blocked_at': row[3],
                'unblock_at': row[4]
            }
            for row in results
        ]
    
    def unblock_ip(self, ip_address):
        """Manually unblock an IP - delete the record"""
        if not self.connect():
            return False
        
        cursor = self.connection.cursor()
        cursor.execute("""
            DELETE FROM blocked_ips 
            WHERE ip_address = %s
        """, (ip_address,))
        
        self.connection.commit()
        cursor.close()
        return True
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
