# Task Management System - Django

A fully functional Task Management System built with Django that provides user authentication, task CRUD operations, filtering, search, and user-specific data management.

## 📋 Problem Statement

**The Challenge:**

In today's fast-paced world, individuals and teams struggle with managing their daily tasks effectively. Many face challenges such as:

- **Lack of Organization**: Tasks scattered across multiple platforms (sticky notes, emails, spreadsheets)
- **Missing Deadlines**: No clear visibility of upcoming due dates and overdue tasks
- **Priority Confusion**: Difficulty distinguishing between urgent and non-urgent tasks
- **Information Overload**: Too many tasks without proper categorization or filtering
- **Privacy Concerns**: Sharing task lists with others when privacy is needed
- **Limited Accessibility**: Complex tools that require extensive training

**The Solution:**

This Task Management System addresses these challenges by providing:

1. **Centralized Task Management**: All tasks in one secure, accessible location
2. **Deadline Tracking**: Visual indicators for due dates and automatic overdue detection
3. **Priority System**: Clear Low/Medium/High priority levels with color-coded badges
4. **Smart Filtering**: Quickly filter by status, priority, or due date to focus on what matters
5. **User Privacy**: Each user has their own private task space - no data sharing
6. **Intuitive Interface**: Simple, modern design that requires no training
7. **Powerful Search**: Instantly find tasks by searching titles and descriptions
8. **Progress Tracking**: Monitor task lifecycle from creation to completion

**Who Benefits:**

- Freelancers managing multiple projects
- Students tracking assignments and deadlines
- Professionals organizing daily work tasks
- Anyone seeking a simple, effective task management solution

The system eliminates the complexity of enterprise project management tools while providing essential features for personal productivity.

## 🛠️ Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Installation Steps

1. **Clone or Download the Project**

   ```bash
   cd TaskManager
   ```

2. **Create and Activate Virtual Environment**

   **Windows:**

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **Linux/Mac:**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Apply Database Migrations**

   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a Superuser (Optional - for admin access)**

   ```bash
   python manage.py createsuperuser
   ```

   Follow the prompts to create an admin account.

6. **Run the Development Server**

   ```bash
   python manage.py runserver
   ```

7. **Access the Application**

   Open your web browser and navigate to:
   - Main Application: <http://127.0.0.1:8000/>
   - Admin Panel: <http://127.0.0.1:8000/admin/>

## Screenshots

![SignUp Page](image.png)
![Login Pagee](image-1.png)
![My Tasks](image-2.png)
![Create Task](image-3.png)
