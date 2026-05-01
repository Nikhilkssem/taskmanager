from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import Project, Task
from datetime import date, timedelta

class Command(BaseCommand):
    help = 'Seed sample data'

    def handle(self, *args, **kwargs):
        # Create users
        user1 = User.objects.create_user(username='user1', password='1234')
        user2 = User.objects.create_user(username='user2', password='1234')

        # Create project
        project = Project.objects.create(name='Demo Project', created_by=user1)

        # Create tasks
        Task.objects.create(
            title='Design UI',
            project=project,
            assigned_to=user1,
            status='Pending',
            due_date=date.today() + timedelta(days=2)
        )

        Task.objects.create(
            title='Backend API',
            project=project,
            assigned_to=user2,
            status='In Progress',
            due_date=date.today() - timedelta(days=1)  # overdue
        )

        self.stdout.write(self.style.SUCCESS('Sample data added!'))