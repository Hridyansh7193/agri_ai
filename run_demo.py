#!/usr/bin/env python3
"""
AgriMonitorAI Demo Launcher
Quick setup and launch script for hackathon demonstration
"""

import sys
import os
import subprocess
import platform
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required. Current version:", sys.version)
        sys.exit(1)
    else:
        print("✅ Python version:", sys.version.split()[0])

def install_dependencies():
    """Install required packages"""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies. Please run: pip install -r requirements.txt")
        sys.exit(1)

def setup_directories():
    """Create necessary directories"""
    dirs = ["data/temp", "models/trained", "assets"]
    for dir_path in dirs:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
    print("✅ Directories setup complete")

def create_sample_data():
    """Generate initial sample data"""
    print("🌱 Generating sample sensor data...")
    try:
        from utils.sensor_data import SensorDataGenerator
        
        generator = SensorDataGenerator()
        sample_data = generator.generate_realistic_data(days=7)
        sample_data = generator.generate_alert_conditions(sample_data)
        sample_data = generator.calculate_stress_indicators(sample_data)
        
        sample_data.to_csv("data/sensor_data/demo_data.csv", index=False)
        print("✅ Sample data generated")
    except Exception as e:
        print(f"⚠️ Warning: Could not generate sample data: {e}")

def launch_app():
    """Launch the Streamlit application"""
    print("\n🚀 Launching AgriMonitorAI Dashboard...")
    print("📱 Opening browser at: http://localhost:8501")
    print("🔄 Starting Streamlit server...")
    
    try:
        # Change to app directory and launch
        os.chdir(Path(__file__).parent)
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app/app.py"], check=True)
    except subprocess.CalledProcessError:
        print("❌ Failed to launch Streamlit. Please run manually: streamlit run app/app.py")
    except KeyboardInterrupt:
        print("\n👋 Demo stopped by user")

def print_banner():
    """Print welcome banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                    🌱 AgriMonitorAI MVP 🌱                    ║
    ║                                                              ║
    ║        AI-Powered Agricultural Monitoring Platform           ║
    ║         Hackathon-Ready Crop Health Assessment              ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def main():
    """Main setup and launch sequence"""
    print_banner()
    
    print("🔧 Setting up AgriMonitorAI Demo Environment...")
    print("="*60)
    
    # System checks
    check_python_version()
    
    # Setup
    setup_directories()
    install_dependencies()
    create_sample_data()
    
    print("\n" + "="*60)
    print("✅ Setup complete! Ready for demo")
    print("="*60)
    
    # Instructions
    print("\n📋 DEMO INSTRUCTIONS:")
    print("1. Wait for browser to open automatically")
    print("2. Click 'Generate Demo Sensor Data' in sidebar")
    print("3. Upload a crop image (any vegetation photo)")
    print("4. Explore spectral analysis and health maps")
    print("5. Check environmental alerts and recommendations")
    
    print("\n💡 HACKATHON TIPS:")
    print("- Use high-contrast crop images for best results")
    print("- Try different sensor data time ranges")
    print("- Demonstrate anomaly detection features")
    print("- Highlight the multi-modal AI approach")
    
    print("\nPress Enter to launch the demo...")
    input()
    
    # Launch
    launch_app()

if __name__ == "__main__":
    main()
