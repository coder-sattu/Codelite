import time
import psutil
import os
import sys
from datetime import datetime

# Add the backend directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))
from logger_config import logger

def create_memory_leak(duration_minutes=5, threshold_mb=250, increment_mb=10):
    """
    Simple memory leak function that can be called from other code
    Integrates with your existing logging system
    """
    logger.info("🚨 MEMORY LEAK SIMULATION INITIATED")
    logger.info(f"⚙️  Parameters | Duration: {duration_minutes}min | Threshold: {threshold_mb}MB | Increment: {increment_mb}MB")
    
    process = psutil.Process(os.getpid())
    leak_container = []
    start_time = time.time()
    end_time = start_time + (duration_minutes * 60)
    cycle_count = 0
    
    try:
        while time.time() < end_time:
            # Allocate memory
            memory_chunk = "A" * (increment_mb * 1024 * 1024)
            leak_container.append(memory_chunk)
            
            # Get memory info
            mem_usage_mb = process.memory_info().rss / (1024 * 1024)
            mem_percent = process.memory_percent()
            cycle_count += 1
            
            # Log memory status
            if mem_usage_mb > threshold_mb:
                logger.error(f"🚨 MEMORY LEAK DETECTED | Usage: {mem_usage_mb:.2f}MB ({mem_percent:.1f}%) | THRESHOLD EXCEEDED!")
            elif mem_usage_mb > threshold_mb * 0.8:
                logger.warning(f"⚠️  HIGH MEMORY WARNING | Usage: {mem_usage_mb:.2f}MB ({mem_percent:.1f}%) | Approaching threshold")
            else:
                logger.info(f"💾 Memory Monitor | Usage: {mem_usage_mb:.2f}MB ({mem_percent:.1f}%) | Cycle: {cycle_count}")
            
            # System impact check every 10 cycles
            if cycle_count % 10 == 0:
                system_mem = psutil.virtual_memory()
                logger.info(f"🖥️  System Impact | Process: {mem_percent:.1f}% | System: {system_mem.percent:.1f}% | Available: {system_mem.available/(1024**3):.2f}GB")
            
            time.sleep(2)  # Wait 2 seconds between allocations
            
    except MemoryError:
        logger.critical("💥 OUT OF MEMORY ERROR! Memory leak simulation crashed!")
    except KeyboardInterrupt:
        logger.info("⏹️  Memory leak simulation interrupted by user")
    except Exception as e:
        logger.error(f"❌ Memory leak simulation error: {e}")
    finally:
        # Cleanup
        logger.info(f"🧹 Cleaning up {len(leak_container)} memory chunks...")
        leak_container.clear()
        
        final_mem = process.memory_info().rss / (1024 * 1024)
        logger.info(f"✅ Memory cleanup complete | Final usage: {final_mem:.2f}MB")
        logger.info(f"📊 Simulation completed | Total cycles: {cycle_count}")

# Quick test function
def quick_memory_test():
    """Quick 30-second memory test"""
    logger.info("🧪 Quick Memory Test Started")
    create_memory_leak(duration_minutes=0.5, threshold_mb=100, increment_mb=5)

if __name__ == "__main__":
    print("🚀 Memory Leak Simulator")
    print("=" * 40)
    print("This will simulate a memory leak and log to application_logs.txt")
    print("Press Ctrl+C to stop early")
    print("=" * 40)
    
    try:
        create_memory_leak(duration_minutes=3, threshold_mb=200, increment_mb=8)
    except KeyboardInterrupt:
        print("\n⏹️  Stopped by user")
