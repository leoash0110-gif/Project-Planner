from django.db import models

# Create your models here.

from django.contrib.auth.models import AbstractUser

# Create your views here.

class RoleChoices(models.TextChoices):

    ADMIN = 'Admin', 'Admin'
    PROJECT_COORDINATOR = 'Project Coordinator', 'Project Coordinator'
    DEVELOPER = 'Developer', 'Developer'
   

class DesignationChoices(models.TextChoices):

    FRONTEND = 'Frontend Developer', 'Frontend Developer'
    BACKEND = 'Backend Developer', 'Backend Developer'
    FULLSTACK = 'FullStack Developer', 'FullStack Developer'
    UI_UX_DESIGNER = 'UI/UX Designer', 'UI/UX Designer'
    TESTR = 'Software Tester', 'Software Tester'

class Profile(AbstractUser):

    role = models.CharField(max_length=30,choices=RoleChoices.choices)
    designation = models.CharField(max_length=100,choices=DesignationChoices.choices,null=True,blank=True)

    def __str__(self):

        return f'{self.username}-{self.designation}'
    
    class Meta:

        verbose_name = 'Profiles'

        verbose_name_plural = 'Profiles'