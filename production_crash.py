import time
import sys
import os
import random
from datetime import datetime

# Add the backend directory to path to import logger
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))
from logger_config import logger

class ProductionCrashSimulator:
    """Simulates production service crash with detailed error logging"""
    
    def __init__(self):
        self.start_time = datetime.now()
        self.counter = 0
        self.crash_after_cycles = 5
        
    def log_service_status(self, message, level="info"):
        """Log service status to application_logs.txt"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if level == "critical":
            logger.critical(f"🚨 PRODUCTION CRITICAL: {message}")
        elif level == "error":
            logger.error(f"❌ PRODUCTION ERROR: {message}")
        elif level == "warning":
            logger.warning(f"⚠️  PRODUCTION WARNING: {message}")
        else:
            logger.info(f"🔄 PRODUCTION STATUS: {message}")
    
    def simulate_normal_operation(self):
        """Simulate normal service operation"""
        operations = [
            "Processing user authentication requests",
            "Handling database connections", 
            "Serving API endpoints",
            "Processing background tasks",
            "Managing user sessions",
            "Handling file uploads",
            "Processing payment transactions",
            "Generating reports"
        ]
        
        operation = random.choice(operations)
        print(f"✅ {operation}")
        self.log_service_status(f"Service operation: {operation}")
    
    def simulate_service_crash(self):
        """Simulate production service crash with cascading failures"""
        print("\n💥 PRODUCTION CRASH SIMULATION STARTED\n")
        self.log_service_status("Production crash simulation initiated", "warning")
        
        # Critical error scenarios
        crash_scenarios = [
            {
                "error": "CRITICAL: Backend service unreachable!",
                "details": [
                    "ERROR 502: Bad Gateway - Upstream server not responding",
                    "ERROR: Connection refused on 127.0.0.1:8000", 
                    "Health Check Failed: Service marked unhealthy",
                    "Load Balancer: No healthy upstream servers",
                    "Client Request Failed: 504 Gateway Timeout"
                ]
            },
            {
                "error": "CRITICAL: Database connection pool exhausted!",
                "details": [
                    "ERROR: Max connections reached (1000/1000)",
                    "ERROR: Connection timeout after 30 seconds",
                    "ERROR: Deadlock detected in transaction",
                    "ERROR: Query execution failed: Connection lost",
                    "CRITICAL: Database server not responding"
                ]
            },
            {
                "error": "CRITICAL: Memory leak detected in production!",
                "details": [
                    "ERROR: Memory usage at 95% (8.2GB/8.6GB)",
                    "ERROR: GC overhead limit exceeded",
                    "ERROR: OutOfMemoryError: Java heap space",
                    "WARNING: System becoming unresponsive",
                    "CRITICAL: Service crash imminent"
                ]
            },
            {
                "error": "CRITICAL: Authentication service failure!",
                "details": [
                    "ERROR: JWT signing key corrupted",
                    "ERROR: Redis connection lost",
                    "ERROR: Session store unavailable",
                    "ERROR: OAuth provider timeout",
                    "CRITICAL: All authentication methods failed"
                ]
            }
        ]
        
        # Select random crash scenario
        scenario = random.choice(crash_scenarios)
        
        # Log main critical error
        print(f"🚨 {scenario['error']}")
        self.log_service_status(scenario['error'], "critical")
        
        # Log cascading failures
        for detail in scenario['details']:
            time.sleep(1)  # Simulate time between failures
            print(f"❌ {detail}")
            self.log_service_status(detail, "error")
        
        # Simulate recovery attempts
        print("\n🔄 Attempting service recovery...")
        self.log_service_status("Initiating automatic recovery procedures", "warning")
        
        recovery_attempts = [
            "Restarting service containers...",
            "Checking system resources...",
            "Re-establishing database connections...",
            "Validating service health...",
            "Restoring from backup..."
        ]
        
        for attempt in recovery_attempts:
            time.sleep(2)
            print(f"🔧 {attempt}")
            self.log_service_status(f"Recovery: {attempt}", "warning")
        
        # Final status
        final_status = random.choice([
            "✅ Service recovered successfully",
            "❌ Service recovery failed - Manual intervention required",
            "⚠️  Service partially recovered - Some features unavailable"
        ])
        
        print(f"\n{final_status}")
        if "successfully" in final_status:
            self.log_service_status("Service recovery completed", "info")
        else:
            self.log_service_status(final_status, "critical")
    
    def run_simulation(self):
        """Run the complete production crash simulation"""
        print("🚀 Production Service Simulator")
        print("=" * 50)
        print(f"📅 Started at: {self.start_time}")
        print(f"⚙️  Crash will occur after {self.crash_after_cycles} cycles")
        print("=" * 50)
        
        # Log simulation start
        self.log_service_status("Production service simulator started")
        self.log_service_status(f"Configuration: Crash after {self.crash_after_cycles} cycles")
        
        try:
            while True:
                time.sleep(2)
                self.counter += 1
                
                print(f"📊 Cycle {self.counter}: Service running normally...")
                self.simulate_normal_operation()
                
                # Check if it's time to crash
                if self.counter >= self.crash_after_cycles:
                    self.simulate_service_crash()
                    break
                    
                # Random warning messages
                if self.counter % 2 == 0:
                    warnings = [
                        "High CPU usage detected (85%)",
                        "Memory usage above threshold (78%)",
                        "Slow database query detected (2.3s)",
                        "API response time degraded (1.8s)",
                        "Disk space running low (15% remaining)"
                    ]
                    warning = random.choice(warnings)
                    print(f"⚠️  {warning}")
                    self.log_service_status(warning, "warning")
                
        except KeyboardInterrupt:
            print("\n⏹️  Simulation stopped by user")
            self.log_service_status("Production simulation stopped by user", "warning")
        except Exception as e:
            print(f"\n❌ Simulation error: {e}")
            self.log_service_status(f"Simulation error: {e}", "error")
        
        # Final summary
        runtime = datetime.now() - self.start_time
        print(f"\n📊 Simulation Summary:")
        print(f"   Total cycles: {self.counter}")
        print(f"   Runtime: {runtime}")
        print(f"   Logs stored in: application_logs.txt")
        
        self.log_service_status(f"Simulation completed - Total cycles: {self.counter}, Runtime: {runtime}")

def main():
    """Main function to run production crash simulation"""
    print("🎭 Production Crash Simulator")
    print("=" * 40)
    print("This will simulate a production service crash")
    print("All logs will be stored in application_logs.txt")
    print("Press Ctrl+C to stop early")
    print("=" * 40)
    
    simulator = ProductionCrashSimulator()
    simulator.run_simulation()

if __name__ == "__main__":
    main()
