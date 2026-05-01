# taskmanager
# 🚀 Task Manager (Django Project)

A simple Django-based Task Management System where users can create projects, assign tasks, upload CSV data, and track progress.

---

## 📌 Features

- 🔐 User Authentication (Login / Signup)
- 📁 Create and manage projects
- 📝 Create tasks and assign to users
- 📊 Dashboard with:
  - Total tasks
  - Completed tasks
  - Pending tasks
  - Overdue tasks
- 📂 Upload tasks using CSV file
- 📅 Due date tracking
- 👨‍💼 Admin panel support

---

## 🛠️ Technologies Used

- Python
- Django
- SQLite (Local)
- PostgreSQL (Railway)
- HTML, CSS

---

## ⚙️ Installation (Local Setup)

```bash
git clone https://github.com/YOUR-USERNAME/taskmanager.git
cd taskmanager

pip install -r requirements.txt

python manage.py migrate
python manage.py runserver
