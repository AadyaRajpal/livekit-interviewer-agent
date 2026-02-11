#!/usr/bin/env python3
"""
Test script to verify API keys and dependencies are properly configured
"""

import os
import sys

def check_env_var(name):
    """Check if an environment variable is set"""
    value = os.environ.get(name, "")
    if value and value != f"your_{name.lower()}_here":
        print(f"  ✅ {name}: Set")
        return True
    else:
        print(f"  ❌ {name}: Missing or not configured")
        return False

def check_import(module_name, package_name=None):
    """Check if a module can be imported"""
    if package_name is None:
        package_name = module_name
    try:
        __import__(module_name)
        print(f"  ✅ {package_name}: Installed")
        return True
    except ImportError:
        print(f"  ❌ {package_name}: Not installed")
        return False

def main():
    print("=" * 60)
    print("LiveKit Interview Agent - Setup Verification")
    print("=" * 60)
    print()
    
    # Load .env file if it exists
    try:
        from dotenv import load_dotenv
        if os.path.exists('.env'):
            load_dotenv()
            print("📄 Loaded .env file")
        else:
            print("⚠️  .env file not found (optional)")
    except ImportError:
        print("ℹ️  python-dotenv not installed (optional)")
    
    print()
    print("Checking environment variables...")
    env_checks = [
        check_env_var("LIVEKIT_API_KEY"),
        check_env_var("LIVEKIT_API_SECRET"),
        check_env_var("LIVEKIT_URL"),
        check_env_var("CEREBRAS_API_KEY"),
        check_env_var("DEEPGRAM_API_KEY"),
    ]
    
    print()
    print("Checking dependencies...")
    dep_checks = [
        check_import("livekit.agents", "livekit-agents"),
        check_import("livekit.plugins.deepgram", "livekit-plugins-deepgram"),
        check_import("livekit.plugins.openai", "livekit-plugins-openai"),
        check_import("livekit.plugins.silero", "livekit-plugins-silero"),
        check_import("cerebras.cloud.sdk", "cerebras-cloud-sdk"),
        check_import("bs4", "beautifulsoup4"),
        check_import("pdfplumber", "pdfplumber"),
        check_import("requests", "requests"),
    ]
    
    print()
    print("=" * 60)
    
    env_ok = all(env_checks)
    dep_ok = all(dep_checks)
    
    if env_ok and dep_ok:
        print("✅ All checks passed! You're ready to run the interviewer.")
        print()
        print("To start the agent, run:")
        print("  python livekit_interviewer.py")
        return 0
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
        print()
        
        if not env_ok:
            print("To fix environment variables:")
            print("  1. Copy .env.example to .env")
            print("  2. Edit .env and add your API keys")
            print()
        
        if not dep_ok:
            print("To fix missing dependencies:")
            print("  pip install -r requirements.txt")
            print()
        
        return 1

if __name__ == "__main__":
    sys.exit(main())
