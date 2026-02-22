#!/usr/bin/env python3
"""
External Error Generator Script
Generates errors that are NOT from the codebase for testing purposes
"""

import os
import time
import random
import threading
from datetime import datetime

class ExternalErrorGenerator:
    def __init__(self):
        self.running = False
        self.error_types = [
            "memory_leak",
            "db_saturation", 
            "crash_loop",
            "network_timeout",
            "disk_full"
        ]
    
    def generate_memory_leak(self):
        """Simulate memory leak (external process)"""
        print(f"[{datetime.now()}] 🚨 EXTERNAL: Memory leak detected in external process")
        print(f"[{datetime.now()}] 🔥 EXTERNAL: System memory at 95% - External application consuming resources")
    
    def generate_db_saturation(self):
        """Simulate DB saturation (external service)"""
        print(f"[{datetime.now()}] 🗄️ EXTERNAL: External service causing DB connection pool exhaustion")
        print(f"[{datetime.now()}] ⚠️ EXTERNAL: Third-party API making excessive DB calls")
    
    def generate_crash_loop(self):
        """Simulate crash loop (external container)"""
        print(f"[{datetime.now()}] 💥 EXTERNAL: External container crash loop detected")
        print(f"[{datetime.now()}] 🔄 EXTERNAL: External service restarting every 30 seconds")
    
    def generate_network_timeout(self):
        """Simulate network issues (external dependency)"""
        print(f"[{datetime.now()}] 🌐 EXTERNAL: External API timeout - Third-party service unresponsive")
        print(f"[{datetime.now()}] ⏱️ EXTERNAL: Network latency spike detected to external services")
    
    def generate_disk_full(self):
        """Simulate disk full (external logs)"""
        print(f"[{datetime.now()}] 💾 EXTERNAL: External log files consuming disk space")
        print(f"[{datetime.now()}] 🚫 EXTERNAL: Disk space critical - External backup process failed")
    
    def start_error_simulation(self, duration_minutes=5):
        """Start generating external errors"""
        self.running = True
        start_time = time.time()
        end_time = start_time + (duration_minutes * 60)
        
        print(f"🎬 Starting External Error Simulation for {duration_minutes} minutes")
        print("📝 These errors are NOT from your codebase - they simulate external issues")
        print("=" * 80)
        
        while self.running and time.time() < end_time:
            # Random error generation
            error_type = random.choice(self.error_types)
            
            if error_type == "memory_leak":
                self.generate_memory_leak()
            elif error_type == "db_saturation":
                self.generate_db_saturation()
            elif error_type == "crash_loop":
                self.generate_crash_loop()
            elif error_type == "network_timeout":
                self.generate_network_timeout()
            elif error_type == "disk_full":
                self.generate_disk_full()
            
            # Wait random interval
            time.sleep(random.randint(10, 30))
        
        print("=" * 80)
        print("🛑 External Error Simulation Stopped")
    
    def stop(self):
        """Stop error simulation"""
        self.running = False

if __name__ == "__main__":
    generator = ExternalErrorGenerator()
    
    try:
        # Run for 5 minutes
        generator.start_error_simulation(5)
    except KeyboardInterrupt:
        generator.stop()
        print("\n🛑 Simulation stopped by user")
