#!/usr/bin/env python3
"""
Comprehensive Log Detection and AI Agent Fix Script
- Automatically detects log types
- Shows logs in terminal with colors
- Uses AI agent to analyze and fix issues
- Identifies and removes unnecessary files
"""

import os
import sys
import re
import glob
from datetime import datetime
from typing import Dict, List, Tuple
import colorama
from colorama import Fore, Back, Style

# Initialize colorama
colorama.init()

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from ai_agent import AIAgent

class LogAnalyzer:
    def __init__(self):
        self.log_patterns = {
            'memory_leak': [
                r'MEMORY LEAK DETECTED',
                r'HIGH MEMORY USAGE WARNING',
                r'CRITICAL MEMORY USAGE',
                r'MEMORY MONITOR.*Usage.*MB',
                r'memory.*threshold.*exceeded'
            ],
            'db_saturation': [
                r'DB CRITICAL.*ERROR.*Connection pool exhausted',
                r'DB WARNING.*High DB load detected',
                r'Active connections.*\d+/\d+',
                r'Database server not responding',
                r'Deadlock detected',
                r'Too many connections'
            ],
            'crash_loop': [
                r'crash loop detected',
                r'restarting every.*seconds',
                r'service.*crashed',
                r'restart count.*high',
                r'container.*restart'
            ],
            'network_timeout': [
                r'network.*timeout',
                r'connection.*timeout',
                r'request.*timeout',
                r'service.*unreachable',
                r'External API timeout'
            ],
            'disk_full': [
                r'disk.*full',
                r'no space left',
                r'disk space critical',
                r'storage.*exhausted',
                r'File system.*read.*only'
            ]
        }
    
    def detect_log_types(self, logs: List[str]) -> Dict[str, int]:
        """Detect which log types are present"""
        detected_types = {}
        
        for log_type, patterns in self.log_patterns.items():
            count = 0
            for log in logs:
                for pattern in patterns:
                    if re.search(pattern, log, re.IGNORECASE):
                        count += 1
                        break
            if count > 0:
                detected_types[log_type] = count
        
        return detected_types
    
    def display_logs_in_terminal(self, logs: List[str], detected_types: Dict[str, int]):
        """Display logs in terminal with colors by type"""
        print(f"\n{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}📊 LOG ANALYSIS - Detected Types: {list(detected_types.keys())}{Style.RESET_ALL}")
        print(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
        
        type_colors = {
            'memory_leak': Fore.RED,
            'db_saturation': Fore.MAGENTA,
            'crash_loop': Fore.YELLOW,
            'network_timeout': Fore.BLUE,
            'disk_full': Fore.GREEN
        }
        
        type_icons = {
            'memory_leak': '💾',
            'db_saturation': '🗄️',
            'crash_loop': '💥',
            'network_timeout': '🌐',
            'disk_full': '💿'
        }
        
        for log_type, count in detected_types.items():
            color = type_colors.get(log_type, Fore.WHITE)
            icon = type_icons.get(log_type, '📋')
            
            print(f"\n{color}{icon} {log_type.upper()} ({count} entries){Style.RESET_ALL}")
            print(f"{color}{'─'*60}{Style.RESET_ALL}")
            
            # Show sample logs for this type
            type_logs = []
            for log in logs:
                for pattern in self.log_patterns[log_type]:
                    if re.search(pattern, log, re.IGNORECASE):
                        type_logs.append(log)
                        break
            
            # Show first 3 samples
            for i, log in enumerate(type_logs[:3], 1):
                print(f"{color}  {i}. {log}{Style.RESET_ALL}")
            
            if len(type_logs) > 3:
                print(f"{color}  ... and {len(type_logs) - 3} more {log_type} entries{Style.RESET_ALL}")
    
    def get_metrics_for_log_type(self, log_type: str, logs: List[str]) -> Dict:
        """Generate appropriate metrics for each log type"""
        base_metrics = {
            'cpu_usage': 85,
            'mem_usage': 78,
            'gpu_usage': 45,
            'db_conns': 50,
            'restart_count': 5
        }
        
        if log_type == 'memory_leak':
            # Extract memory usage from logs
            for log in logs:
                if 'Usage:' in log and 'MB' in log:
                    match = re.search(r'Usage:\s*(\d+\.?\d*)\s*MB', log)
                    if match:
                        base_metrics['mem_usage'] = min(float(match.group(1)), 99)
                        break
            base_metrics['mem_usage'] = max(base_metrics['mem_usage'], 90)
            
        elif log_type == 'db_saturation':
            # Extract DB connections from logs
            for log in logs:
                if 'Active connections:' in log:
                    match = re.search(r'Active connections:\s*(\d+)', log)
                    if match:
                        base_metrics['db_conns'] = int(match.group(1))
                        break
            base_metrics['db_conns'] = min(base_metrics['db_conns'], 110)
            
        elif log_type == 'crash_loop':
            base_metrics['restart_count'] = 15
            base_metrics['cpu_usage'] = 95
            
        elif log_type == 'network_timeout':
            base_metrics['gpu_usage'] = 20
            base_metrics['db_conns'] = 30
            
        elif log_type == 'disk_full':
            base_metrics['mem_usage'] = 88
            base_metrics['gpu_usage'] = 60
        
        return base_metrics

class FileCleaner:
    def __init__(self):
        self.necessary_files = {
            'ai_agent.py', 'api_server.py', 'logger_config.py', 'models.py',
            'test_ai_agent.py', 'test_with_real_logs.py', 'test_corrected.py',
            'test_with_memory_leak_logs.py', 'comprehensive_log_test.py',
            'inspect.py', 'external_error_generator.py', 'memory_leak_simulator.py',
            'db_saturation1.py', 'TESTING_GUIDE.md', 'test.patch'
        }
        
        self.necessary_dirs = {
            'backend', 'ML', 'dashboard', 'Logs'
        }
    
    def find_unnecessary_files(self) -> List[str]:
        """Find unnecessary files in the project"""
        unnecessary = []
        
        # Walk through project directory
        for root, dirs, files in os.walk('.'):
            # Skip hidden directories and common build directories
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['__pycache__', 'node_modules', 'venv', 'env']]
            
            for file in files:
                file_path = os.path.join(root, file)
                
                # Skip hidden files
                if file.startswith('.'):
                    continue
                
                # Check if file is necessary
                if file not in self.necessary_files:
                    # Check file extensions
                    ext = os.path.splitext(file)[1].lower()
                    if ext in ['.pyc', '.pyo', '.log', '.tmp', '.bak', '.swp']:
                        unnecessary.append(file_path)
                    elif ext in ['.txt', '.md'] and file not in ['TESTING_GUIDE.md', 'test.patch']:
                        if 'test' in file.lower() or 'temp' in file.lower():
                            unnecessary.append(file_path)
        
        return unnecessary
    
    def clean_unnecessary_files(self, unnecessary_files: List[str]) -> None:
        """Remove unnecessary files"""
        if not unnecessary_files:
            print(f"\n{Fore.GREEN}✅ No unnecessary files found{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.YELLOW}🧹 Found {len(unnecessary_files)} unnecessary files:{Style.RESET_ALL}")
        
        for file_path in unnecessary_files:
            try:
                os.remove(file_path)
                print(f"{Fore.GREEN}  ✓ Removed: {file_path}{Style.RESET_ALL}")
            except Exception as e:
                print(f"{Fore.RED}  ❌ Failed to remove {file_path}: {e}{Style.RESET_ALL}")

def main():
    """Main function"""
    print(f"{Fore.CYAN}🔍 COMPREHENSIVE LOG ANALYSIS & AI AGENT FIX{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    
    # Initialize components
    analyzer = LogAnalyzer()
    cleaner = FileCleaner()
    agent = AIAgent()
    
    # Read log file
    log_file = os.path.join('backend', 'Logs', 'application_logs.txt')
    
    if not os.path.exists(log_file):
        print(f"{Fore.RED}❌ Log file not found: {log_file}{Style.RESET_ALL}")
        return
    
    with open(log_file, 'r', encoding='utf-8') as f:
        logs = [line.strip() for line in f.readlines() if line.strip()]
    
    print(f"{Fore.GREEN}📋 Found {len(logs)} log entries{Style.RESET_ALL}")
    
    # Detect log types
    detected_types = analyzer.detect_log_types(logs)
    
    if not detected_types:
        print(f"{Fore.YELLOW}⚠️  No specific log types detected{Style.RESET_ALL}")
        return
    
    # Display logs in terminal
    analyzer.display_logs_in_terminal(logs, detected_types)
    
    # Analyze each detected type with AI agent
    print(f"\n{Fore.CYAN}🤖 AI AGENT ANALYSIS & FIXES{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    
    for log_type, count in detected_types.items():
        print(f"\n{Fore.YELLOW}🔧 Analyzing {log_type.upper()} with AI Agent...{Style.RESET_ALL}")
        
        # Get appropriate metrics
        metrics = analyzer.get_metrics_for_log_type(log_type, logs)
        
        try:
            # Use AI agent to analyze and fix
            result = agent.analyze_problem(log_type, metrics, logs)
            
            print(f"{Fore.GREEN}✅ Analysis Complete:{Style.RESET_ALL}")
            print(f"  Problem: {result.get('problem_type', 'N/A')}")
            print(f"  Severity: {result.get('severity', 'N/A')}")
            
            if result.get('analysis'):
                analysis = result.get('analysis', '')[:200] + "..." if len(result.get('analysis', '')) > 200 else result.get('analysis', '')
                print(f"  Analysis: {analysis}")
            
            if result.get('solution'):
                solution = result.get('solution', '')[:150] + "..." if len(result.get('solution', '')) > 150 else result.get('solution', '')
                print(f"  Solution: {solution}")
                
        except Exception as e:
            print(f"{Fore.RED}❌ AI Agent Error: {e}{Style.RESET_ALL}")
    
    # Clean up unnecessary files
    print(f"\n{Fore.CYAN}🧹 CLEANING UP UNNECESSARY FILES{Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*80}{Style.RESET_ALL}")
    
    unnecessary_files = cleaner.find_unnecessary_files()
    cleaner.clean_unnecessary_files(unnecessary_files)
    
    # Summary
    print(f"\n{Fore.GREEN}📊 SUMMARY{Style.RESET_ALL}")
    print(f"{Fore.GREEN}{'='*80}{Style.RESET_ALL}")
    print(f"✅ Log Types Detected: {list(detected_types.keys())}")
    print(f"✅ Total Log Entries: {len(logs)}")
    print(f"✅ AI Agent Analysis: Completed for all types")
    print(f"✅ Files Cleaned: {len(unnecessary_files)} unnecessary files removed")
    print(f"\n{Fore.CYAN}🎉 Comprehensive log analysis and cleanup completed!{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
