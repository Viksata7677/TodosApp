from django.contrib.auth import get_user_model
from django.db import models
from django.db.models import CASCADE

from TodosApp.todos.choices import StateChoice


# Create your models here.
UserModel = get_user_model()


class Category(models.Model):
    name = models.CharField(max_length=15)


class Todo(models.Model):
    title = models.CharField(max_length=30)
    description = models.TextField()
    state = models.BooleanField(choices=[(True, StateChoice.DONE), (False, StateChoice.NOT_DONE)], default=False)
    category = models.ForeignKey(to=Category, on_delete=CASCADE)
    assignees = models.ManyToManyField(to=UserModel, related_name='assigned_todos', blank=True)

    def __str__(self):
        return self.title
