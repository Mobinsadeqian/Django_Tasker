from django.contrib import admin
from .models import Team, Board, Task

@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'created_at')
    search_fields = ('name',)

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'board', 'assigned_to', 'status', 'priority', 'due_date')
    list_filter = ('status', 'priority', 'board')
    search_fields = ('title', 'description')

admin.site.register(Board)        