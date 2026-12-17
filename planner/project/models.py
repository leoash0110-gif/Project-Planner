from statistics import mode

from django.db import models

import uuid
from django_ckeditor_5.fields import CKEditor5Field

# Create your models here.


class BaseClass(models.Model):
   
   uuid = models.UUIDField(unique=True,default = uuid.uuid4)
   active_status = models.BooleanField(default=True)
   created_at = models.DateTimeField(auto_now_add=True)   # date_time @ time of creation
   updated_at = models.DateTimeField(auto_now=True)       # date_time @ time of updation

   class Meta:
         abstract = True

# 1. Project Model

class Project(BaseClass):
    name = models.CharField(max_length=255)
    description = CKEditor5Field()
    documentation = models.FileField(upload_to='documentations/', null=True, blank=True)  # upload to media/documentations/

    class Meta:               
        verbose_name = 'Projects'
        verbose_name_plural = 'Projects'
    def __str__(self):
        return self.name

# 2. AssignedProject Model , which is a one-to-one relationship with Project and a foreign key relationship with User (coordinator)

class AssignedProject(BaseClass):
    project = models.OneToOneField('Project', on_delete=models.PROTECT)
    coordinator = models.ForeignKey('authentication.Profile', on_delete=models.PROTECT,related_name='coordinater') #no on delete behavior for foreign key relationships
    developers = models.ManyToManyField('authentication.Profile', related_name='developers') #no on delete behavior for many-to-many relationships

# Cake.objects.filter(category='Birthday cakes') is an example of how to filter objects based on a specific field value. In this case, it filters Cake objects where the category is 'Birthday cakes'.
# category.Cakes.all() is an example of how to access related objects in a one-to-many relationship. In this case, it retrieves all Cake objects related to a specific Category object. Reverse lookups allow you to access related objects from the perspective of the related model.
    
    duration = models.IntegerField()  # duration of the project , in months 1,2,3 etc
    tentative_start_date = models.DateField() # date when the project is expected to start
    tentative_end_date = models.DateField() # date when the project is expected to end
    project_completed = models.BooleanField(default=False) # status of the project , whether it is completed or not

    class Meta:
        verbose_name = 'Assigned Projects'
        verbose_name_plural = 'Assigned Projects'
    def __str__(self):
        return self.project.name
    
class PriorityChoices(models.TextChoices):
    LOW = 'Low','Low'
    MEDIUM = 'Medium','Medium'
    HIGH = 'High','High'

class Task(BaseClass):
    assigned_project = models.ForeignKey('AssignedProject', on_delete=models.PROTECT,related_name='tasks')
    assigned_to = models.ForeignKey('authentication.Profile', on_delete=models.PROTECT)
    title = models.CharField(max_length=255)
    description = models.TextField()
    priority = models.CharField(max_length=20, choices=PriorityChoices.choices)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    completed = models.BooleanField(default=False)


    class Meta:
        verbose_name = 'Tasks'
        verbose_name_plural = 'Tasks'

    def __str__(self):
        return f'{self.title} - {self.assigned_to.first_name}'
