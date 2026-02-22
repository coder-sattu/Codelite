#!/usr/bin/env python3
"""
Test script to verify AI agent works without generating output when logs are missing
"""

import os
import sys
from datetime import datetime

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from ai_agent import AIAgent

def test_ai_agent_no_logs():
    """Test AI agent when logs are missing"""
    print("🧪 Testing AI Agent with Missing Logs...")
    print("=" * 60)
    
    # Create AI agent instance
    agent = AIAgent()
    
    # Test metrics
    test_metrics = {
        'cpu_usage': 85,
        'mem_usage': 92,
        'gpu_usage': 45,
        'db_conns': 98,
        'restart_count': 7
    }
    
    # Test 1: analyze_problem with None logs (should not produce output)
    print("\n📋 Test 1: analyze_problem with logs=None")
    print("Expected: Should use fallback without errors")
    
    try:
        result = agent.analyze_problem("memory_leak", test_metrics, logs=None)
        print(f"✅ Success: Analysis completed without errors")
        print(f"   Severity: {result.get('severity', 'N/A')}")
        print(f"   Has analysis: {'Yes' if result.get('analysis') else 'No'}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 2: analyze_problem with empty logs (should not produce output)
    print("\n📋 Test 2: analyze_problem with empty logs")
    print("Expected: Should use fallback without errors")
    
    try:
        result = agent.analyze_problem("crash_loop", test_metrics, logs=[])
        print(f"✅ Success: Analysis completed without errors")
        print(f"   Severity: {result.get('severity', 'N/A')}")
        print(f"   Has analysis: {'Yes' if result.get('analysis') else 'No'}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 3: chat_with_user (should not produce output errors)
    print("\n📋 Test 3: chat_with_user")
    print("Expected: Should respond without log-related errors")
    
    try:
        response = agent.chat_with_user("Hello, how is the system?", test_metrics, [])
        print(f"✅ Success: Chat response generated")
        print(f"   Response length: {len(response)} characters")
        print(f"   Contains error: {'Yes' if 'Error:' in response else 'No'}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 4: generate_system_health_report
    print("\n📋 Test 4: generate_system_health_report")
    print("Expected: Should generate report without errors")
    
    try:
        result = agent.generate_system_health_report(test_metrics, [])
        print(f"✅ Success: Health report generated")
        print(f"   Has report: {'Yes' if result.get('health_report') else 'No'}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "=" * 60)
    print("🎯 AI Agent Test Complete!")
    print("📝 If all tests passed with ✅, your agent handles missing logs correctly")
    print("🚨 If any test shows ❌, you need to apply the patches from test.patch")

def test_with_external_errors():
    """Test AI agent while external errors are running"""
    print("\n🌐 Testing AI Agent While External Errors Are Running...")
    print("=" * 60)
    
    agent = AIAgent()
    
    # Simulate a real incident scenario
    incident_metrics = {
        'cpu_usage': 95,
        'mem_usage': 98,
        'gpu_usage': 67,
        'db_conns': 105,
        'restart_count': 12
    }
    
    print("📊 Simulating high-load incident scenario...")
    
    try:
        # This should work even while external errors are happening
        result = agent.analyze_problem("memory_leak", incident_metrics, logs=None)
        print(f"✅ AI Agent handled incident during external errors")
        print(f"   Problem Type: {result.get('problem_type', 'N/A')}")
        print(f"   Severity: {result.get('severity', 'N/A')}")
        print(f"   Analysis Generated: {'Yes' if result.get('analysis') else 'No'}")
        
        # Check if analysis contains fallback content (not AI-generated)
        analysis = result.get('analysis', '')
        if 'Memory leak detected' in analysis and 'Immediate Remediation' in analysis:
            print("✅ Fallback analysis working correctly")
        else:
            print("⚠️  May be using AI instead of fallback")
            
    except Exception as e:
        print(f"❌ AI Agent failed during external errors: {e}")

if __name__ == "__main__":
    # Test 1: Basic functionality without logs
    test_ai_agent_no_logs()
    
    # Test 2: Functionality during external errors
    test_with_external_errors()
    
    print(f"\n⏰ Test completed at: {datetime.now()}")
    print("\n📋 Next Steps:")
    print("1. If all tests pass ✅ - Your AI agent is ready!")
    print("2. If any test fails ❌ - Apply patches from test.patch")
    print("3. Stop external error generator with Ctrl+C when done testing")
