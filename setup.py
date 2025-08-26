#!/usr/bin/env python3
"""
Setup script for GraphQL Learning with Monday.com API
This script helps you get started by checking dependencies and guiding setup
"""

import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'requests',
        'python-dotenv',
        'gql',
        'aiohttp',
        'websockets'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - not installed")
            missing_packages.append(package)
    
    return missing_packages

def install_dependencies():
    """Install missing dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def check_env_file():
    """Check if .env file exists and has API key"""
    env_file = Path(".env")
    
    if not env_file.exists():
        print("❌ .env file not found")
        return False
    
    with open(env_file, 'r') as f:
        content = f.read()
    
    if "MONDAY_API_KEY" not in content or "your_monday_api_key_here" in content:
        print("❌ MONDAY_API_KEY not properly configured in .env file")
        return False
    
    print("✅ .env file configured")
    return True

def create_env_file():
    """Create .env file with template"""
    print("\n🔧 Creating .env file...")
    
    env_content = """# Monday.com API Configuration
# Get your API key from: https://monday.com/developers/v2/try-it-yourself
MONDAY_API_KEY=your_monday_api_key_here

# Optional: Custom API URL (usually not needed)
# MONDAY_API_URL=https://api.monday.com/v2
"""
    
    with open(".env", "w") as f:
        f.write(env_content)
    
    print("✅ .env file created!")
    print("📝 Please edit .env file and add your Monday.com API key")

def test_api_connection():
    """Test the API connection"""
    print("\n🔍 Testing API connection...")
    
    try:
        from app import MondayGraphQLClient
        client = MondayGraphQLClient()
        result = client.get_me()
        
        if "data" in result and result["data"]["me"]:
            user = result["data"]["me"]
            print(f"✅ Connected successfully!")
            print(f"   User: {user['name']} ({user['email']})")
            return True
        else:
            print(f"❌ Connection failed: {result}")
            return False
            
    except Exception as e:
        print(f"❌ Connection test failed: {e}")
        return False

def show_next_steps():
    """Show next steps for the user"""
    print("\n🎯 NEXT STEPS:")
    print("=" * 50)
    print("1. 📚 Run the main learning application:")
    print("   python app.py")
    print()
    print("2. 🔍 Explore GraphQL examples:")
    print("   python graphql_examples.py")
    print()
    print("3. 📖 Read the README.md for detailed instructions")
    print()
    print("4. 🌐 Get your Monday.com API key from:")
    print("   https://monday.com/developers/v2/try-it-yourself")
    print()
    print("5. 🔧 Edit .env file with your API key")
    print()
    print("Happy learning! 🚀")

def main():
    """Main setup function"""
    print("🎯 GraphQL Learning Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Check dependencies
    print("\n📦 Checking dependencies...")
    missing_packages = check_dependencies()
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        install_choice = input("Install missing dependencies? (y/n): ").lower()
        if install_choice == 'y':
            if not install_dependencies():
                return
        else:
            print("Please install dependencies manually: pip install -r requirements.txt")
            return
    
    # Check environment file
    print("\n🔧 Checking environment configuration...")
    if not check_env_file():
        create_env_file()
        print("\n📝 Please:")
        print("1. Get your API key from Monday.com")
        print("2. Edit the .env file")
        print("3. Run this setup script again")
        return
    
    # Test API connection
    if test_api_connection():
        print("\n🎉 Setup completed successfully!")
        show_next_steps()
    else:
        print("\n❌ Setup incomplete. Please check your API key and try again.")

if __name__ == "__main__":
    main()
