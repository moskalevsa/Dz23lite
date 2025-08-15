from django.urls import path
from api.views import ProjectListCreateAPIView, ProjectDetailAPIView, TaskListCreateAPIView, TaskDetailAPIView


urlpatterns = [
    path('projects/', ProjectListCreateAPIView.as_view(), name='project-list-create'),
    path('projects/<int:pk>/', ProjectDetailAPIView.as_view(), name= 'project-detail'),
    path('tasks/', TaskListCreateAPIView.as_view(), name='task-list-create'),
    path('taskss/<int:pk>/', TaskDetailAPIView.as_view(), name= 'task-detail'),
]