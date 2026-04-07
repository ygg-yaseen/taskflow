# TaskFlow

TaskFlow is a Django-based Task Management System featuring User Authentication, Role-Based Access Control (RBAC), and full CRUD operations, wrapped in a responsive UI built with Bootstrap 5.

## Features

* **User Authentication:** Secure login/logout functionality.
* **Role-Based Access Control (RBAC):**
  * **Admin:** Full system access via the Django admin interface.
  * **Manager (Staff):** Can create/edit/delete projects and tasks.
  * **Employee (User):** Can only view assigned tasks and update their status (To Do, In Progress, Done).
* **CRUD Operations:** Create, Read, Update, Delete functionality for Projects and Tasks.
* **Responsive UI:** Built with HTML5 and Bootstrap 5 for desktop and mobile compatibility via `django-crispy-forms`.
* **Database:** SQLite3 (default, easily scalable to PostgreSQL/MySQL via `settings.py`).

## Prerequisites

* Python 3.x
* `pip` (Python package manager)

## Installation & Setup

1. **Navigate to the project directory:**
   ```bash
   cd /Users/yaz/Projects/rabeeh
   ```

2. **Activate the Virtual Environment:**
   The environment and dependencies have already been configured.
   ```bash
   source venv/bin/activate
   ```

3. **Run the Development Server:**
   The database migrations and default roles have already been applied.
   ```bash
   python manage.py runserver
   ```
   Access the application at [http://127.0.0.1:8000/](http://127.0.0.1:8000/).

## Creating Users and Assigning Roles

1. **Create an Admin Account (Superuser):**
   To manage the entire system, create a superuser from your terminal:
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to set a username, email, and password. You can now log in to the main app or the admin panel at `http://127.0.0.1:8000/admin/`.

2. **Managing Roles:**
   The database has been seeded with two default groups: **Manager** and **Employee**.
   * Go to the `/admin/` panel as the superuser.
   * Create new standard users under **Users**.
   * To assign a role, edit their user profile and move **"Manager"** or **"Employee"** from "Available groups" into "Chosen groups".

## Folder Structure Overview

* `core/`: The primary Django application containing Models (Project, Task), Views, Admin registrations, and URLs.
* `taskflow_project/`: The project configuration root (`settings.py`, main `urls.py`).
* `templates/`: HTML layout files.
  * `base.html`: The parent layout containing the responsive navbar and message notifications.
  * `registration/`: Built-in Django auth templates (login).
  * `core/`: The application views (dashboard, list, detail, forms, and delete confirmations).
* `static/`: Directory for any custom CSS/JS assets.