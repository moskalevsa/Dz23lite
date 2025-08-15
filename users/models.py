from django.db import models
from django.contrib.auth.models import User

class Role(models.Model):
    rolename = models.CharField(max_length=50)
    def __str__(self):
        return self.rolename

class CustomUser(User):
    role = models.ForeignKey(Role, on_delete=models.CASCADE)

    def __str__(self):
        return self.usernamename