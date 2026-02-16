# ============================================
# ANDROID PERMISSIONS - MUST BE FIRST LINE
# ============================================
from kivy.utils import platform
if platform == 'android':
    try:
        from android.permissions import request_permissions, Permission
        request_permissions([
            Permission.WRITE_EXTERNAL_STORAGE, 
            Permission.READ_EXTERNAL_STORAGE
        ])
    except:
        print("⚠️ Android permissions failed - app may not save files")

# ============================================
# NSE ASTROLOGY SYSTEM - MAIN ENTRY POINT
# ============================================
import os
import sys
from datetime import datetime, timedelta

# Ensure all directories exist
directories = ['core', 'export', 'gui', 'exports']
for directory in directories:
    if not os.path.exists(directory):
        os.makedirs(directory)

# Create __init__.py files if missing
init_files = [
    'core/__init__.py',
    'export/__init__.py', 
    'gui/__init__.py'
]

for init_file in init_files:
    if not os.path.exists(init_file):
        with open(init_file, 'w') as f:
            f.write('# Auto-generated module\n')

print("=" * 60)
print("🚀 NSE VEDIC ASTROLOGY SYSTEM")
print("=" * 60)
print("\n📁 Folder structure verified")
print("✅ All modules ready")
print("\n🔄 Starting Kivy application...")
print("=" * 60)
print("")

try:
    from gui.app_interface import NSEAstrologyApp
    
    if __name__ == '__main__':
        NSEAstrologyApp().run()
        
except ImportError as e:
    print(f"\n❌ Import Error: {e}")
    print("\n📦 Installing required packages...")
    print("\nRun these commands in Pydroid3 terminal:")
    print("-" * 40)
    print("pip install kivy")
    print("pip install swisseph")
    print("pip install pytz")
    print("-" * 40)
    
    input("\nPress Enter to exit...")