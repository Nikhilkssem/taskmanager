from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create-project/', views.create_project, name='create_project'),
    path('signup/', views.signup_view, name='signup'),
    path('create-task/', views.create_task, name='create_task'),
    path('logout/', views.logout_view, name='logout'),
    path('upload-csv/', views.upload_csv, name='upload_csv'),
]