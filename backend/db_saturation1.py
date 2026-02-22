import time
import sys
import os
import random
import threading
from datetime import datetime

# Add backend directory to path to import logger
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))
from logger_config import logger


class DBSaturationSimulator:
    """Simulates Database Saturation / Connection Pool Exhaustion"""

    def __init__(self, max_connections=100, increment=10, sleep_seconds=2):
        self.start_time = datetime.now()
        self.current_connections = 0
        self.max_connections = max_connections
        self.increment = increment
        self.sleep_seconds = sleep_seconds
        self.running = False

    def log_db_status(self, message, level="info"):
        """Log DB events"""
        if level == "critical":
            logger.critical(f"🚨 DB CRITICAL: {message}")
        elif level == "error":
            logger.error(f"❌ DB ERROR: {message}")
        elif level == "warning":
            logger.warning(f"⚠️ DB WARNING: {message}")
        else:
            logger.info(f"🗄️ DB STATUS: {message}")

    def simulate_query_load(self):
        """Simulate database queries increasing connections"""
        queries = [
            "Executing SELECT query on users table",
            "Processing INSERT transaction",
            "Running complex JOIN query",
            "Updating order status",
            "Fetching analytics data",
            "Processing bulk upload",
            "Running aggregation query",
            "Executing background cron job query"
        ]
        return random.choice(queries)

    def simulate_saturation(self):
        """Main DB saturation loop"""
        self.log_db_status("Database saturation simulation started")
        self.log_db_status(
            f"Configuration | Max Connections: {self.max_connections} | Increment: {self.increment}"
        )

        while self.running:
            try:
                time.sleep(self.sleep_seconds)

                # Increase active connections
                self.current_connections += self.increment

                query = self.simulate_query_load()
                print(f"📊 Active Connections: {self.current_connections}/{self.max_connections}")
                print(f"🔍 {query}")

                self.log_db_status(
                    f"Active connections: {self.current_connections}/{self.max_connections}"
                )
                self.log_db_status(f"Query: {query}")

                # Warning at 70%
                if self.current_connections >= self.max_connections * 0.7:
                    warning_msg = (
                        f"High DB load detected ({self.current_connections}/{self.max_connections})"
                    )
                    print(f"⚠️ {warning_msg}")
                    self.log_db_status(warning_msg, "warning")

                # Critical at 100%
                if self.current_connections >= self.max_connections:
                    self.simulate_crash()
                    break

            except Exception as e:
                self.log_db_status(f"Unexpected error: {e}", "error")
                break

    def simulate_crash(self):
        """Simulate DB crash due to saturation"""
        print("\n💥 DATABASE SATURATION REACHED\n")
        crash_logs = [
            "ERROR: Connection pool exhausted",
            "ERROR: Too many connections",
            "ERROR: Timeout while acquiring DB connection",
            "CRITICAL: Database server not responding",
            "ERROR 503: Service Unavailable - Database overloaded",
            "ERROR: Deadlock detected in transaction",
            "CRITICAL: All worker threads blocked"
        ]

        for log in crash_logs:
            time.sleep(1)
            print(f"❌ {log}")
            self.log_db_status(log, "critical")

        print("\n🔄 Attempting DB Recovery...")
        self.log_db_status("Initiating DB recovery procedures", "warning")

        recovery_steps = [
            "Closing idle connections...",
            "Restarting DB service...",
            "Clearing connection pool...",
            "Optimizing slow queries...",
            "Rebuilding indexes..."
        ]

        for step in recovery_steps:
            time.sleep(2)
            print(f"🔧 {step}")
            self.log_db_status(step, "warning")

        final_status = random.choice([
            "✅ Database recovered successfully",
            "⚠️ Database partially recovered - Performance degraded",
            "❌ Database recovery failed - Manual intervention required"
        ])

        print(f"\n{final_status}")

        if "successfully" in final_status:
            self.log_db_status("Database recovery completed", "info")
        else:
            self.log_db_status(final_status, "critical")

        self.running = False

    def start(self):
        """Start DB saturation simulation"""
        self.running = True
        self.thread = threading.Thread(target=self.simulate_saturation, daemon=True)
        self.thread.start()
        return self.thread

    def stop(self):
        """Stop simulation"""
        self.running = False
        self.log_db_status("DB saturation simulation stopped")


def main():
    print("🗄️ Database Saturation Simulator")
    print("=" * 50)
    print("This will simulate DB connection pool exhaustion")
    print("Logs stored in application_logs.txt")
    print("Press Ctrl+C to stop")
    print("=" * 50)

    simulator = DBSaturationSimulator(
        max_connections=100,
        increment=15,
        sleep_seconds=2
    )

    try:
        thread = simulator.start()

        while thread.is_alive():
            time.sleep(1)

    except KeyboardInterrupt:
        print("\n⏹️ Stopping DB simulation...")
        simulator.stop()


if __name__ == "__main__":
    main()