from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'owner', 'prioridade', 'concluida', 'created_at')
    list_filter = ('concluida', 'prioridade')
    search_fields = ('titulo', 'descricao')
