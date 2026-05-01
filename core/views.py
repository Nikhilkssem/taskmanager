from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from datetime import date
import csv
from io import TextIOWrapper

from .models import Task, Project


# 🔐 Login View
def login_view(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )
        if user:
            login(request, user)
            return redirect('dashboard')

    return render(request, 'login.html')


# 📊 Dashboard View
@login_required
def dashboard(request):
    tasks = Task.objects.filter(assigned_to=request.user)

    overdue_tasks = tasks.filter(
        due_date__lt=date.today()
    ).exclude(status="Done")

    total = tasks.count()
    completed = tasks.filter(status="Done").count()
    pending = tasks.filter(status="Pending").count()

    return render(request, 'dashboard.html', {
        'tasks': tasks,
        'overdue_tasks': overdue_tasks,
        'total': total,
        'completed': completed,
        'pending': pending
    })


# 📁 Create Project
@login_required
def create_project(request):
    if request.method == "POST":
        Project.objects.create(
            name=request.POST.get('name'),
            created_by=request.user
        )
        return redirect('dashboard')

    return render(request, 'create_project.html')


# 📝 Signup
def signup_view(request):
    if request.method == "POST":
        User.objects.create_user(
            username=request.POST.get('username'),
            password=request.POST.get('password')
        )
        return redirect('login')

    return render(request, 'signup.html')


# 📌 Create Task
@login_required
def create_task(request):

    if not request.user.is_superuser:
        return redirect('dashboard')

    users = User.objects.all()
    projects = Project.objects.all()

    if request.method == "POST":
        Task.objects.create(
            title=request.POST.get('title'),
            project_id=request.POST.get('project'),
            assigned_to_id=request.POST.get('user'),
            status=request.POST.get('status'),
            due_date=request.POST.get('due_date')
        )
        return redirect('dashboard')

    return render(request, 'create_task.html', {
        'users': users,
        'projects': projects
    })


# 🚪 Logout
def logout_view(request):
    logout(request)
    return redirect('login')


# 📂 Upload CSV (FINAL FIXED)
@login_required
def upload_csv(request):
    if request.method == "POST":
        file = request.FILES.get('file')

        if file:
            data = TextIOWrapper(file, encoding='utf-8')
            reader = csv.DictReader(data)

            for row in reader:
                # ✅ create or get user
                user, _ = User.objects.get_or_create(
                    username=row['assigned_to'].strip()
                )

                # ✅ create or get project (FIXED ERROR HERE)
                project, _ = Project.objects.get_or_create(
                    name=row['project'].strip(),
                    defaults={'created_by': request.user}
                )

                # ✅ create task
                Task.objects.create(
                    title=row['title'],
                    project=project,
                    assigned_to=user,
                    status=row['status'],
                    due_date=row['due_date']
                )

        return redirect('dashboard')

    return render(request, 'upload_csv.html')