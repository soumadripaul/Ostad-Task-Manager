# Sample Data Loader
# Run this to create sample tasks for testing

import django
import os
import sys
from datetime import datetime, timedelta

# Setup Django
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'taskmanager.settings')
django.setup()

from django.contrib.auth.models import User
from tasks.models import Task

def create_sample_data():
    print("=" * 60)
    print("Creating Sample Data for Task Manager")
    print("=" * 60)
    
    # Check if user exists
    username = input("\nEnter your username (or create new): ")
    
    try:
        user = User.objects.get(username=username)
        print(f"✓ Found user: {username}")
    except User.DoesNotExist:
        print(f"Creating new user: {username}")
        email = input("Enter email: ")
        password = input("Enter password: ")
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name="Demo",
            last_name="User"
        )
        print(f"✓ Created user: {username}")
    
    # Sample tasks
    today = datetime.now().date()
    
    sample_tasks = [
        {
            'title': 'Complete Django Project',
            'description': 'Finish the Task Management System with all CRUD operations, filtering, and search functionality.',
            'status': 'in_progress',
            'priority': 'high',
            'due_date': today + timedelta(days=3)
        },
        {
            'title': 'Team Meeting',
            'description': 'Weekly team sync to discuss project progress and blockers.',
            'status': 'pending',
            'priority': 'medium',
            'due_date': today + timedelta(days=1)
        },
        {
            'title': 'Code Review',
            'description': 'Review pull requests from team members and provide feedback.',
            'status': 'pending',
            'priority': 'high',
            'due_date': today
        },
        {
            'title': 'Update Documentation',
            'description': 'Update README and API documentation with latest changes.',
            'status': 'pending',
            'priority': 'low',
            'due_date': today + timedelta(days=7)
        },
        {
            'title': 'Fix Bug #123',
            'description': 'Resolve the authentication issue reported by users.',
            'status': 'completed',
            'priority': 'high',
            'due_date': today - timedelta(days=2)
        },
        {
            'title': 'Database Backup',
            'description': 'Perform weekly database backup and verify restore process.',
            'status': 'pending',
            'priority': 'medium',
            'due_date': today + timedelta(days=5)
        },
        {
            'title': 'Security Audit',
            'description': 'Conduct security audit of the application and fix vulnerabilities.',
            'status': 'in_progress',
            'priority': 'high',
            'due_date': today + timedelta(days=10)
        },
        {
            'title': 'Prepare Presentation',
            'description': 'Create slides for the upcoming project demonstration.',
            'status': 'pending',
            'priority': 'medium',
            'due_date': today + timedelta(days=14)
        },
        {
            'title': 'Overdue Task Example',
            'description': 'This is an example of an overdue task that should show a red badge.',
            'status': 'pending',
            'priority': 'high',
            'due_date': today - timedelta(days=5)
        },
    ]
    
    print(f"\nCreating {len(sample_tasks)} sample tasks for {username}...")
    
    created_count = 0
    for task_data in sample_tasks:
        task, created = Task.objects.get_or_create(
            title=task_data['title'],
            owner=user,
            defaults=task_data
        )
        if created:
            created_count += 1
            print(f"✓ Created: {task.title}")
        else:
            print(f"- Skipped (exists): {task.title}")
    
    print("\n" + "=" * 60)
    print(f"✅ Sample data creation complete!")
    print(f"   Created: {created_count} new tasks")
    print(f"   Total tasks for {username}: {Task.objects.filter(owner=user).count()}")
    print("=" * 60)
    print("\nYou can now:")
    print("1. Run: python manage.py runserver")
    print("2. Login with username:", username)
    print("3. View and manage your tasks!")
    print("=" * 60)

if __name__ == '__main__':
    create_sample_data()
