from rest_framework import serializers
from manageproject.models import Project, Task
from users.models import CustomUser

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model =Project
        fields = '__all__'
        extra_kwargs = {
           'project_name': {'help_text': 'Название проекта'}
        }

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'
        extra_kwargs = {
            'project' : {'help_text': 'Название проекта'},
            'name'    : {'help_text': 'Название задачи'},
            'assigned_to' : {'help_text': 'Назначена сторуднику'},
            'start_date'  : {'help_text': 'Начало работы'},
            'end_date'  : {'help_text': 'Окончание работы'},
            'priority'    : {'help_text': 'приоритет'},
            'description' : {'help_text': 'Описание задачи'}
        }

