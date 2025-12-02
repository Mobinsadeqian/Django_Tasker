from django.db import models
from django.contrib.auth.models import User

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Team(TimeStampedModel):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    owner = models.ForeignKey(User, related_name="owned_team", on_delete=models.CASCADE)
    members = models.ManyToManyField(User, related_name="teams")
    def __str__(self):
        return self.name

class Board(TimeStampedModel):
    name = models.CharField(max_length=100)
    team = models.ForeignKey(Team, related_name="boards", on_delete=models.CASCADE)
    description = models.TextField(blank=True)
    def __str__(self):
        return f"{self.name} - {self.team.name}"

class Task(TimeStampedModel):
    STATUS_CHOICES = (
        ('todo', 'To Do'),
        ('doing', 'In Progress'),
        ('done', 'Done'),
        ('archived', 'Archived'),
    )
    PRIORITY_CHOICES = (
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    board = models.ForeignKey(Board, related_name='tasks', on_delete=models.CASCADE)
    assigned_to = models.ForeignKey(User, related_name='assigned_tasks', on_delete=models.SET_NULL, null = True,blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='todo')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    due_date = models.DateTimeField(null=True, blank=True)
    def __str__(self):
        return self.title


