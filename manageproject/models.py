from django.db import models

class Project(models.Model):
    project_name = models.CharField(max_length=100, verbose_name="Название проекта")


class Task(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название задачии")
    project = models.CharField(max_length=100, verbose_name="Название проекта" )
    assigned_to =  models.CharField(max_length=100, verbose_name="назначена сторуднику")
    start_date = models.DateTimeField( verbose_name="начало работы")
    end_date = models.DateTimeField(verbose_name="окончание работы")
    priority = models.IntegerField(default=1, verbose_name="приоритет")
    description = models.TextField(default='', verbose_name="описание")