import logging
import os
import platform
import psutil
import socket
from datetime import datetime

def setup_logger():
    """Configure Python logging for the Flask application"""
    
    # Create Logs directory if it doesn't exist
    logs_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'Logs')
    if not os.path.exists(logs_dir):
        os.makedirs(logs_dir)
        print(f"Created Logs directory: {logs_dir}")
    
    # Set log file path in Logs directory
    log_file = os.path.join(logs_dir, 'application_logs.txt')
    
    # Remove existing handlers to prevent duplicates
    for handler in logging.root.handlers[:]:
        logging.root.removeHandler(handler)
    
    # Configure file handler with append mode
    file_handler = logging.FileHandler(log_file, mode='a', encoding='utf-8')
    file_handler.setLevel(logging.INFO)
    file_formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
    file_handler.setFormatter(file_formatter)
    
    # Configure console handler for immediate feedback
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
    console_handler.setFormatter(console_formatter)
    
    # Configure root logger
    logging.root.setLevel(logging.INFO)
    logging.root.addHandler(file_handler)
    logging.root.addHandler(console_handler)
    
    # Create logger instance
    logger = logging.getLogger(__name__)
    
    return logger, log_file

# Create global logger instance and get log file path
logger, log_file_path = setup_logger()

def get_client_ip():
    """Get client IP address from Flask request"""
    try:
        if request:
            # Check for forwarded IP (behind proxy/load balancer)
            if request.headers.get('X-Forwarded-For'):
                return request.headers.get('X-Forwarded-For').split(',')[0].strip()
            elif request.headers.get('X-Real-IP'):
                return request.headers.get('X-Real-IP')
            else:
                return request.remote_addr
        return 'Unknown'
    except:
        return 'Unknown'

def log_with_ip(message, level='info'):
    """Log message with IP address"""
    ip_address = get_client_ip()
    log_message = f"[{ip_address}] {message}"
    
    # Always log to file
    if level.lower() == 'info':
        logger.info(log_message)
        # Also print to console for important events
        print(f"🔐 LOG: {log_message}")
    elif level.lower() == 'error':
        logger.error(log_message)
        print(f"❌ ERROR: {log_message}")
    elif level.lower() == 'warning':
        logger.warning(log_message)
        print(f"⚠️  WARNING: {log_message}")
    else:
        logger.info(log_message)
        print(f"📝 LOG: {log_message}")

def get_system_info():
    """Get comprehensive system information"""
    try:
        # Basic system info
        system_info = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'hostname': socket.gethostname(),
            'platform': platform.system(),
            'platform_release': platform.release(),
            'platform_version': platform.version(),
            'architecture': platform.machine(),
            'processor': platform.processor(),
            'python_version': platform.python_version(),
        }
        
        # CPU information
        cpu_info = {
            'cpu_percent': psutil.cpu_percent(interval=1),
            'cpu_count': psutil.cpu_count(logical=False),  # Physical cores
            'cpu_count_logical': psutil.cpu_count(logical=True),  # Logical cores
            'cpu_freq': psutil.cpu_freq()._asdict() if psutil.cpu_freq() else None,
            'cpu_per_core': psutil.cpu_percent(percpu=True)
        }
        
        # Memory information
        memory = psutil.virtual_memory()
        memory_info = {
            'total': f"{memory.total / (1024**3):.2f} GB",
            'available': f"{memory.available / (1024**3):.2f} GB",
            'used': f"{memory.used / (1024**3):.2f} GB",
            'percent': memory.percent
        }
        
        # Disk information
        disk = psutil.disk_usage('/')
        disk_info = {
            'total': f"{disk.total / (1024**3):.2f} GB",
            'used': f"{disk.used / (1024**3):.2f} GB",
            'free': f"{disk.free / (1024**3):.2f} GB",
            'percent': (disk.used / disk.total) * 100
        }
        
        # Network information
        network_info = {}
        try:
            network_info = {
                'bytes_sent': f"{psutil.net_io_counters().bytes_sent / (1024**2):.2f} MB",
                'bytes_recv': f"{psutil.net_io_counters().bytes_recv / (1024**2):.2f} MB",
                'packets_sent': psutil.net_io_counters().packets_sent,
                'packets_recv': psutil.net_io_counters().packets_recv
            }
        except:
            network_info = {'error': 'Network info not available'}
        
        # Boot time
        boot_time = datetime.fromtimestamp(psutil.boot_time()).strftime('%Y-%m-%d %H:%M:%S')
        
        # Process information
        process = psutil.Process()
        process_info = {
            'pid': process.pid,
            'memory_percent': process.memory_percent(),
            'cpu_percent': process.cpu_percent(),
            'num_threads': process.num_threads(),
            'create_time': datetime.fromtimestamp(process.create_time()).strftime('%Y-%m-%d %H:%M:%S')
        }
        
        # Combine all information
        full_system_info = {
            **system_info,
            'cpu': cpu_info,
            'memory': memory_info,
            'disk': disk_info,
            'network': network_info,
            'boot_time': boot_time,
            'process': process_info
        }
        
        return full_system_info
        
    except Exception as e:
        return {'error': f'Failed to get system info: {str(e)}'}

def log_system_info():
    """Log comprehensive system information"""
    system_info = get_system_info()
    
    if 'error' in system_info:
        logger.error(f"System info error: {system_info['error']}")
        return
    
    # Format system info for logging
    log_lines = [
        "=" * 80,
        "🖥️  SYSTEM INFORMATION",
        "=" * 80,
        f"📅 Timestamp: {system_info['timestamp']}",
        f"🖥️  Hostname: {system_info['hostname']}",
        f"💻 Platform: {system_info['platform']} {system_info['platform_release']}",
        f"🏗️  Architecture: {system_info['architecture']}",
        f"🐍 Python: {system_info['python_version']}",
        "",
        "🔥 CPU INFORMATION:",
        f"   • Usage: {system_info['cpu']['cpu_percent']}%",
        f"   • Physical Cores: {system_info['cpu']['cpu_count']}",
        f"   • Logical Cores: {system_info['cpu']['cpu_count_logical']}",
        f"   • Per Core Usage: {', '.join(f'{core}%' for core in system_info['cpu']['cpu_per_core'])}",
        "",
        "🧠 MEMORY INFORMATION:",
        f"   • Total: {system_info['memory']['total']}",
        f"   • Used: {system_info['memory']['used']} ({system_info['memory']['percent']}%)",
        f"   • Available: {system_info['memory']['available']}",
        "",
        "💾 DISK INFORMATION:",
        f"   • Total: {system_info['disk']['total']}",
        f"   • Used: {system_info['disk']['used']} ({system_info['disk']['percent']:.1f}%)",
        f"   • Free: {system_info['disk']['free']}",
        "",
        "🌐 NETWORK INFORMATION:",
        f"   • Bytes Sent: {system_info['network'].get('bytes_sent', 'N/A')}",
        f"   • Bytes Received: {system_info['network'].get('bytes_recv', 'N/A')}",
        f"   • Packets Sent: {system_info['network'].get('packets_sent', 'N/A')}",
        f"   • Packets Received: {system_info['network'].get('packets_recv', 'N/A')}",
        "",
        "⚡ PROCESS INFORMATION:",
        f"   • PID: {system_info['process']['pid']}",
        f"   • Memory Usage: {system_info['process']['memory_percent']:.2f}%",
        f"   • CPU Usage: {system_info['process']['cpu_percent']}%",
        f"   • Threads: {system_info['process']['num_threads']}",
        f"   • Start Time: {system_info['process']['create_time']}",
        "",
        f"🚀 System Boot Time: {system_info['boot_time']}",
        "=" * 80
    ]
    
    # Log each line
    for line in log_lines:
        logger.info(line)
    
    print("🖥️  System information logged to file")

def log_system_summary():
    """Log a brief system summary for regular monitoring"""
    try:
        system_info = get_system_info()
        
        if 'error' in system_info:
            return
        
        summary = (
            f"🖥️  SYSTEM SUMMARY | "
            f"CPU: {system_info['cpu']['cpu_percent']}% | "
            f"RAM: {system_info['memory']['percent']}% | "
            f"Disk: {system_info['disk']['percent']:.1f}% | "
            f"Process: {system_info['process']['memory_percent']:.1f}%"
        )
        
        logger.info(summary)
        
    except Exception as e:
        logger.error(f"Failed to log system summary: {str(e)}")
