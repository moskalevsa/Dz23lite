from django.contrib.admindocs.views import TemplateDetailView
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from manageproject.models import Project, Task
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from manageproject.forms import ProjectForm, TaskForm
from django.urls import reverse_lazy


# Главная страница проекта
class HomeView(TemplateView):
    template_name = "manageproject/home.html"
#Список проекта
class ProjectListView(ListView):
    model = Project
    projects = Project.objects.all()
    template_name = 'manageprojectt/project_list.html'
    context_object_name = 'projects'
#Детали проекта
class ProjectDetailView(DetailView):
    model = Project
    template_name = 'manageproject/project_detail.html'
    context_object_name = 'project'
#Создание проекта
class ProjectCreateView(CreateView):
    model = Project
    form_class = ProjectForm
    success_url = reverse_lazy('project_list')
# Изменение проекта
class ProjectUpdateView(UpdateView):
    model = Project
    form_class = ProjectForm
    success_url = reverse_lazy('project_list')
# Удаление проекта
class ProjectDeleteView(DeleteView):
    pk_url_kwarg = 'pk'
    queryset = Project.objects.all()
    success_url = reverse_lazy('project_list')
#Список задач проекта
class TaskListView(ListView):
    model = Task
    tasks = Task.objects.all()
    template_name = 'task_list.html'
    context_object_name = 'tasks'
# Детали задачи
class TaskDetailView(DetailView):
    model = Task
    template = 'manageprojectt/task_detail'
    context_object_name = 'task'
#Создание задачи
class TaskCreateView(CreateView):
    model = Task
    form_class = TaskForm
    success_url = reverse_lazy('task_list')
#Изменеие задачи
class TaskUpdateView(UpdateView):
    model =Task
    form_class = TaskForm
    success_url = reverse_lazy('task_list')
#Удаление задачи
class TaskDeleteView(DeleteView):
    pk_url_kwarg = 'pk'
    queryset = Task.objects.all()
    success_url = reverse_lazy('task_list')

