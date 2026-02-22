import sqlite3
import os
from datetime import datetime, timedelta

class SQLiteManager:
    """SQLite-based IP blocking database for ML security system"""
    
    def __init__(self):
        self.db_path = os.path.join(os.path.dirname(__file__), '..', 'backend', 'security.db')
        self.connection = None
        self.create_tables()
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = sqlite3.connect(self.db_path, check_same_thread=False)
            self.connection.row_factory = sqlite3.Row
            return True
        except Exception as e:
            print(f"SQLite connection error: {e}")
            return False
    
    def create_tables(self):
        """Create necessary tables for IP blocking"""
        if not self.connect():
            return
        
        cursor = self.connection.cursor()
        
        # Create blocked_ips table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS blocked_ips (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ip_address TEXT NOT NULL,
                reason TEXT,
                threat_level TEXT,
                blocked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                unblock_at TIMESTAMP NULL,
                is_active BOOLEAN DEFAULT 1
            )
        """)
        
        # Create login_attempts table for tracking
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS login_attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ip_address TEXT NOT NULL,
                email TEXT,
                user_agent TEXT,
                attempt_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                success BOOLEAN DEFAULT 0,
                threat_level TEXT
            )
        """)
        
        self.connection.commit()
        cursor.close()
        print("✅ SQLite security tables created/verified")
    
    def block_ip(self, ip_address, reason, threat_level, duration_minutes=30):
        """Block an IP address"""
        if not self.connect():
            return False
        
        cursor = self.connection.cursor()
        
        # Check if IP is already blocked
        cursor.execute("SELECT id FROM blocked_ips WHERE ip_address = ? AND is_active = 1", (ip_address,))
        if cursor.fetchone():
            cursor.close()
            return False  # Already blocked
        
        # Insert new block record
        unblock_time = datetime.now() + timedelta(minutes=duration_minutes)
        cursor.execute("""
            INSERT INTO blocked_ips (ip_address, reason, threat_level, unblock_at)
            VALUES (?, ?, ?, ?)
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
            WHERE ip_address = ? AND is_active = 1 
            AND (unblock_at IS NULL OR unblock_at > datetime('now'))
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
            VALUES (?, ?, ?, ?, ?)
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
            WHERE ip_address = ? 
            AND success = 0 
            AND attempt_time >= datetime('now', '-{} minutes')
        """.format(minutes), (ip_address,))
        
        result = cursor.fetchone()[0]
        cursor.close()
        return result
    
    def cleanup_old_blocks(self):
        """Remove expired blocks"""
        if not self.connect():
            return
        
        cursor = self.connection.cursor()
        cursor.execute("""
            UPDATE blocked_ips 
            SET is_active = 0 
            WHERE unblock_at <= datetime('now')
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
            WHERE is_active = 1 
            ORDER BY blocked_at DESC
        """)
        
        results = cursor.fetchall()
        cursor.close()
        
        return [
            {
                'ip_address': row['ip_address'],
                'reason': row['reason'],
                'threat_level': row['threat_level'],
                'blocked_at': row['blocked_at'],
                'unblock_at': row['unblock_at']
            }
            for row in results
        ]
    
    def unblock_ip(self, ip_address):
        """Manually unblock an IP"""
        if not self.connect():
            return False
        
        cursor = self.connection.cursor()
        cursor.execute("""
            UPDATE blocked_ips 
            SET is_active = 0 
            WHERE ip_address = ?
        """, (ip_address,))
        
        self.connection.commit()
        cursor.close()
        return True
    
    def close(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
