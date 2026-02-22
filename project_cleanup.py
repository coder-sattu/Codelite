#!/usr/bin/env python3
"""
Project Cleanup Script - Identifies and removes unnecessary files
"""

import os
import glob
from datetime import datetime

class ProjectCleaner:
    def __init__(self):
        self.necessary_patterns = [
            'ai_agent.py', 'api_server.py', 'logger_config.py', 'models.py',
            'memory_leak_simulator.py', 'db_saturation1.py', 'external_error_generator.py',
            'comprehensive_log_test.py', 'test_ai_agent.py', 'inspect.py',
            'test.patch', 'TESTING_GUIDE.md'
        ]
        
        self.necessary_dirs = ['backend', 'ML', 'dashboard', 'Logs']
        
        self.extensions_to_remove = ['.pyc', '.pyo', '.log.bak', '.tmp', '.swp', '.DS_Store']
        self.temp_patterns = ['temp', 'tmp', 'test', 'backup']
    
    def scan_project(self):
        """Scan for unnecessary files"""
        print("🔍 Scanning project for unnecessary files...")
        
        unnecessary_files = []
        
        # Walk through project
        for root, dirs, files in os.walk('.'):
            # Skip hidden and cache directories
            dirs[:] = [d for d in dirs if not d.startswith('.') and d not in ['__pycache__', 'node_modules', 'venv', 'env', '.git']]
            
            for file in files:
                file_path = os.path.join(root, file)
                
                # Skip hidden files
                if file.startswith('.'):
                    continue
                
                # Check if it's a necessary file
                if self.is_necessary_file(file):
                    continue
                
                # Check for unnecessary extensions
                ext = os.path.splitext(file)[1].lower()
                if ext in self.extensions_to_remove:
                    unnecessary_files.append(file_path)
                    continue
                
                # Check for temp files
                if any(pattern in file.lower() for pattern in self.temp_patterns):
                    if not self.is_necessary_file(file):
                        unnecessary_files.append(file_path)
        
        return unnecessary_files
    
    def is_necessary_file(self, filename):
        """Check if file is necessary"""
        # Check exact matches
        if filename in self.necessary_patterns:
            return True
        
        # Check patterns
        for pattern in self.necessary_patterns:
            if pattern in filename:
                return True
        
        return False
    
    def clean_files(self, files_to_remove):
        """Remove unnecessary files"""
        if not files_to_remove:
            print("✅ No unnecessary files found")
            return
        
        print(f"\n🧹 Found {len(files_to_remove)} unnecessary files:")
        
        removed_count = 0
        for file_path in files_to_remove:
            try:
                size = os.path.getsize(file_path) if os.path.exists(file_path) else 0
                os.remove(file_path)
                print(f"  ✓ Removed: {file_path} ({size} bytes)")
                removed_count += 1
            except Exception as e:
                print(f"  ❌ Failed to remove {file_path}: {e}")
        
        print(f"\n✅ Successfully removed {removed_count} files")
    
    def show_project_structure(self):
        """Show current project structure"""
        print("\n📁 Current Project Structure:")
        
        for item in os.listdir('.'):
            if os.path.isdir(item) and not item.startswith('.'):
                file_count = len([f for f in os.listdir(item) if os.path.isfile(os.path.join(item, f))])
                print(f"  📁 {item}/ ({file_count} files)")
            elif os.path.isfile(item) and not item.startswith('.'):
                size = os.path.getsize(item)
                print(f"  📄 {item} ({size} bytes)")

def main():
    print("🧹 PROJECT CLEANUP UTILITY")
    print("=" * 50)
    
    cleaner = ProjectCleaner()
    
    # Show current structure
    cleaner.show_project_structure()
    
    # Scan for unnecessary files
    unnecessary_files = cleaner.scan_project()
    
    # Clean files
    cleaner.clean_files(unnecessary_files)
    
    print(f"\n🎉 Project cleanup completed at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    main()
