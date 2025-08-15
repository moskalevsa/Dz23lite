
from django.urls import path
from manageproject.views import HomeView, ProjectListView, ProjectDetailView, ProjectCreateView
from manageproject.views import ProjectUpdateView, ProjectDeleteView, TaskListView, TaskCreateView
from manageproject.views import TaskDetailView, TaskUpdateView, TaskDeleteView

app_name = 'manageproject'

urlpatterns = [
    path('manageproject/', HomeView.as_view(), name='manage_project'),
    path('projects/', ProjectListView.as_view(), name='project_list'),
    path('project/<int:pk>/',ProjectDetailView.as_view(), name='project_detail'),
    path('create_project/', ProjectCreateView.as_view(), name = 'create_project'),
    path('update_project/<int:pk>/', ProjectUpdateView.as_view(), name = 'update_project'),
    path('delete_project/<int:pk>/', ProjectDeleteView.as_view(), name = 'delete_project'),
    path('tasks/', TaskListView.as_view(), name='task_list'),
    path('tasks/<int:pk>/', TaskDetailView.as_view(), name='task_detail'),
    path('create_task/', TaskCreateView.as_view(), name = 'create_task'),
    path('update_task/<int:pk>/', TaskUpdateView.as_view(), name = 'update_task'),
    path('delete_task/<int:pk>/', TaskDeleteView.as_view(), name = 'delete_task'),
]