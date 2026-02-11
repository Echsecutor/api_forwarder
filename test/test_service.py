#!/usr/bin/env python3
"""Simple test script to verify the API forwarder works."""
import sys
import time
import subprocess
import requests
from pathlib import Path


def test_service():
    """Test the API forwarder service."""
    # Get project root (parent of test directory)
    project_root = Path(__file__).parent.parent
    
    # Start the service in background
    print("Starting test service...")
    process = subprocess.Popen(
        [sys.executable, "-m", "src.main"],
        env={"PYTHONPATH": str(project_root)},
        cwd=project_root,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    
    # Wait for service to start
    time.sleep(2)
    
    try:
        # Test health endpoint
        print("Testing health endpoint...")
        response = requests.get("http://localhost:8080/health", timeout=5)
        print(f"Health check: {response.status_code} - {response.json()}")
        
        if response.status_code != 200:
            print("ERROR: Health check failed!")
            return False
        
        # Test forwarding (using httpbin.org if configured correctly)
        print("\nTesting request forwarding...")
        response = requests.get("http://localhost:8080/get", timeout=5)
        print(f"Forward test: {response.status_code}")
        print(f"Response headers: {dict(response.headers)}")
        
        # Check for CORS headers
        if "access-control-allow-origin" not in response.headers:
            print("WARNING: CORS headers not found!")
        else:
            print(f"CORS header present: {response.headers['access-control-allow-origin']}")
        
        print("\nAll tests passed!")
        return True
        
    except Exception as e:
        print(f"ERROR: {e}")
        return False
        
    finally:
        # Cleanup
        print("\nStopping service...")
        process.terminate()
        process.wait(timeout=5)


if __name__ == "__main__":
    success = test_service()
    sys.exit(0 if success else 1)
