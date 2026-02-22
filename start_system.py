#!/usr/bin/env python3
"""
AI-Powered Incident Response System Launcher
Starts both the backend API server and frontend dashboard
"""

import subprocess
import sys
import os
import time
import threading
import webbrowser
from pathlib import Path

def check_requirements():
    """Check if required packages are installed"""
    print("🔍 Checking requirements...")
    
    try:
        import flask
        import flask_cors
        import requests
        import psutil
        import groq
        print("✅ Python requirements satisfied")
        return True
    except ImportError as e:
        print(f"❌ Missing requirement: {e}")
        print("📦 Installing missing packages...")
        
        # Install requirements
        backend_dir = Path(__file__).parent / "backend"
        requirements_file = backend_dir / "requirements.txt"
        
        if requirements_file.exists():
            subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(requirements_file)], check=True)
            print("✅ Requirements installed successfully")
            return True
        else:
            print("❌ requirements.txt not found")
            return False

def check_node():
    """Check if Node.js is installed"""
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ Node.js {result.stdout.strip()} found")
            return True
    except FileNotFoundError:
        pass
    
    print("❌ Node.js not found. Please install Node.js from https://nodejs.org/")
    return False

def start_backend():
    """Start the Flask backend server"""
    print("🚀 Starting backend server...")
    backend_dir = Path(__file__).parent / "backend"
    
    # Change to backend directory
    os.chdir(backend_dir)
    
    # Start the API server
    try:
        process = subprocess.Popen([
            sys.executable, "api_server.py"
        ], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        
        print("✅ Backend server started on http://localhost:5000")
        return process
    except Exception as e:
        print(f"❌ Failed to start backend: {e}")
        return None

def start_frontend():
    """Start the React frontend dashboard"""
    print("🎨 Starting frontend dashboard...")
    frontend_dir = Path(__file__).parent / "dashboard" / "Codelite" / "react-app"
    
    if not frontend_dir.exists():
        print(f"❌ Frontend directory not found: {frontend_dir}")
        return None
    
    # Change to frontend directory
    os.chdir(frontend_dir)
    
    # Check if node_modules exists
    if not (frontend_dir / "node_modules").exists():
        print("📦 Installing frontend dependencies...")
        result = subprocess.run(['npm', 'install'], capture_output=True, text=True)
        if result.returncode != 0:
            print(f"❌ Failed to install dependencies: {result.stderr}")
            return None
        print("✅ Dependencies installed")
    
    # Start the React development server
    try:
        process = subprocess.Popen([
            'npm', 'start'
        ], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        
        print("✅ Frontend dashboard starting on http://localhost:3000")
        return process
    except Exception as e:
        print(f"❌ Failed to start frontend: {e}")
        return None

def monitor_processes(backend_proc, frontend_proc):
    """Monitor the running processes"""
    print("📊 System is running. Press Ctrl+C to stop.")
    print("🌐 Dashboard will open in your browser shortly...")
    
    # Wait a moment for servers to start
    time.sleep(5)
    
    # Open browser
    try:
        webbrowser.open('http://localhost:3000')
        print("✅ Dashboard opened in browser")
    except:
        print("⚠️  Could not open browser automatically. Please navigate to http://localhost:3000")
    
    try:
        while True:
            # Check if processes are still running
            if backend_proc and backend_proc.poll() is not None:
                print("❌ Backend server stopped unexpectedly")
                break
            
            if frontend_proc and frontend_proc.poll() is not None:
                print("❌ Frontend server stopped unexpectedly")
                break
            
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n🛑 Stopping system...")
        
        if backend_proc:
            backend_proc.terminate()
            print("✅ Backend server stopped")
        
        if frontend_proc:
            frontend_proc.terminate()
            print("✅ Frontend server stopped")
        
        print("👋 System shutdown complete")

def main():
    """Main launcher function"""
    print("🤖 AI-Powered Incident Response System")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    if not check_node():
        sys.exit(1)
    
    # Start backend
    backend_proc = start_backend()
    if not backend_proc:
        sys.exit(1)
    
    # Wait a moment for backend to start
    time.sleep(2)
    
    # Start frontend
    frontend_proc = start_frontend()
    if not frontend_proc:
        backend_proc.terminate()
        sys.exit(1)
    
    # Monitor processes
    monitor_processes(backend_proc, frontend_proc)

if __name__ == "__main__":
    main()
