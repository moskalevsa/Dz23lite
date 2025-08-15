from django import forms
from django.contrib.auth.models import User
from manageproject.models import Project, Task
from django.core.exceptions import ValidationError
from django.db.models import CharField

#Форма для проекта
class ProjectForm(forms.ModelForm):
    project_name = forms.CharField(max_length=100)
    class Meta:
        model = Project
        fields = ['project_name']

#Задача проекта
class TaskForm(forms.ModelForm):
    pname = forms.CharField(max_length=100)
    class Meta:
        model = Task
        fields = ['project', 'name','assigned_to', 'start_date', 'end_date', 'priority', 'description']
