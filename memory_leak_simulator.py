import time
import psutil
import os
import sys
import threading
from datetime import datetime

# Add the backend directory to path to import logger
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))
from logger_config import logger, log_file_path

class MemoryLeakSimulator:
    """Simulates memory leak for testing monitoring systems"""
    
    def __init__(self, threshold_mb=250, increment_mb=10, sleep_seconds=2):
        self.process = psutil.Process(os.getpid())
        self.leak_container = []
        self.threshold_mb = threshold_mb
        self.increment_mb = increment_mb
        self.sleep_seconds = sleep_seconds
        self.running = False
        self.start_time = datetime.now()
        
    def get_memory_info(self):
        """Get current memory usage information"""
        mem_info = self.process.memory_info()
        mem_usage_mb = mem_info.rss / (1024 * 1024)
        mem_percent = self.process.memory_percent()
        
        return {
            'usage_mb': mem_usage_mb,
            'usage_percent': mem_percent,
            'rss_bytes': mem_info.rss,
            'vms_bytes': mem_info.vms
        }
    
    def log_memory_status(self, mem_info, is_warning=False):
        """Log memory status to application_logs.txt"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if is_warning:
            log_message = f"🚨 MEMORY LEAK DETECTED | Usage: {mem_info['usage_mb']:.2f} MB ({mem_info['usage_percent']:.1f}%) | Threshold: {self.threshold_mb} MB EXCEEDED"
            logger.error(log_message)
            print(f"\n{log_message}\n")
        else:
            log_message = f"💾 MEMORY MONITOR | Usage: {mem_info['usage_mb']:.2f} MB ({mem_info['usage_percent']:.1f}%) | Increment: +{self.increment_mb} MB"
            logger.info(log_message)
            print(log_message)
    
    def simulate_leak(self):
        """Main memory leak simulation loop"""
        logger.info("🚀 Memory Leak Simulation Started")
        logger.info(f"📊 Initial Settings | Threshold: {self.threshold_mb} MB | Increment: {self.increment_mb} MB | Interval: {self.sleep_seconds}s")
        
        cycle_count = 0
        
        while self.running:
            try:
                # Allocate memory (simulate leak)
                memory_chunk = "A" * (self.increment_mb * 1024 * 1024)
                self.leak_container.append(memory_chunk)
                
                # Get current memory info
                mem_info = self.get_memory_info()
                cycle_count += 1
                
                # Log memory status
                is_warning = mem_info['usage_mb'] > self.threshold_mb
                self.log_memory_status(mem_info, is_warning)
                
                # Additional detailed logging when approaching threshold
                if mem_info['usage_mb'] > self.threshold_mb * 0.8:
                    logger.warning(f"⚠️  HIGH MEMORY USAGE WARNING | Current: {mem_info['usage_mb']:.2f} MB | 80% of threshold reached")
                
                # Critical warning when very high
                if mem_info['usage_mb'] > self.threshold_mb * 1.5:
                    logger.critical(f"🔥 CRITICAL MEMORY USAGE | Current: {mem_info['usage_mb']:.2f} MB | System at risk!")
                
                # System impact logging
                if cycle_count % 5 == 0:  # Every 5 cycles
                    system_memory = psutil.virtual_memory()
                    logger.info(f"🖥️  SYSTEM IMPACT | Process: {mem_info['usage_percent']:.1f}% | System: {system_memory.percent:.1f}% | Available: {system_memory.available / (1024**3):.2f} GB")
                
                time.sleep(self.sleep_seconds)
                
            except MemoryError:
                logger.critical("💥 OUT OF MEMORY ERROR! Simulation stopped.")
                self.stop()
                break
            except KeyboardInterrupt:
                logger.info("⏹️  Memory leak simulation stopped by user")
                break
            except Exception as e:
                logger.error(f"❌ Error in memory simulation: {e}")
                break
    
    def start(self):
        """Start the memory leak simulation"""
        self.running = True
        logger.info("🎬 Starting Memory Leak Simulation Thread")
        self.simulation_thread = threading.Thread(target=self.simulate_leak, daemon=True)
        self.simulation_thread.start()
        return self.simulation_thread
    
    def stop(self):
        """Stop the memory leak simulation and cleanup"""
        self.running = False
        logger.info("🛑 Stopping Memory Leak Simulation")
        
        # Cleanup memory
        if self.leak_container:
            logger.info(f"🧹 Cleaning up {len(self.leak_container)} memory chunks...")
            self.leak_container.clear()
        
        # Final memory status
        final_mem = self.get_memory_info()
        logger.info(f"✅ Memory cleanup complete | Final usage: {final_mem['usage_mb']:.2f} MB")
        
        runtime = datetime.now() - self.start_time
        logger.info(f"⏱️  Total runtime: {runtime}")
    
    def get_status(self):
        """Get current simulation status"""
        mem_info = self.get_memory_info()
        return {
            'running': self.running,
            'memory_usage_mb': mem_info['usage_mb'],
            'memory_percent': mem_info['usage_percent'],
            'chunks_allocated': len(self.leak_container),
            'threshold_exceeded': mem_info['usage_mb'] > self.threshold_mb
        }

def main():
    """Main function to run memory leak simulation"""
    print("🚀 Memory Leak Simulator")
    print("=" * 50)
    print(f"📁 Logs will be stored in: {log_file_path}")
    print(f"⚠️  This will consume memory and may affect system performance")
    print("=" * 50)
    
    # Create simulator instance
    simulator = MemoryLeakSimulator(
        threshold_mb=250,   # Safe threshold
        increment_mb=10,    # 10MB per cycle
        sleep_seconds=2     # 2 seconds between allocations
    )
    
    try:
        # Start simulation
        thread = simulator.start()
        
        print("\n🎮 Memory leak simulation is running...")
        print("📊 Monitor the logs for memory usage information")
        print("⏹️  Press Ctrl+C to stop the simulation\n")
        
        # Keep main thread alive
        while thread.is_alive():
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n⏹️  Stopping simulation...")
        simulator.stop()
        print("✅ Simulation stopped safely")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        simulator.stop()

if __name__ == "__main__":
    main()
