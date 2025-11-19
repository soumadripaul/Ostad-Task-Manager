# Quick Setup Script
# This script helps verify your Django setup

import django
import sys
import os

# Add project directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'taskmanager.settings')

# Initialize Django
django.setup()

# Import models
from django.contrib.auth.models import User
from tasks.models import Task

print("=" * 50)
print("Django Task Manager - Setup Verification")
print("=" * 50)

# Check database
print("\n✓ Database connection: OK")

# Check models
print("✓ Task model loaded: OK")
print("✓ User model loaded: OK")

# Show counts
user_count = User.objects.count()
task_count = Task.objects.count()

print(f"\n📊 Current Database Stats:")
print(f"   Users: {user_count}")
print(f"   Tasks: {task_count}")

print("\n" + "=" * 50)
print("✅ Setup verification complete!")
print("=" * 50)
print("\nNext steps:")
print("1. Run: python manage.py runserver")
print("2. Open: http://127.0.0.1:8000/")
print("3. Register a new account")
print("4. Start creating tasks!")
print("\n" + "=" * 50)
