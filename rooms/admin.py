from django.contrib import admin
from .models import Room, Message, Task, Note

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'created_at']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['author', 'room', 'content', 'timestamp']
    list_filter = ['room']

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'room', 'created_by', 'done', 'due_date']
    list_filter = ['room', 'done']

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ['room', 'last_edited_by', 'updated_at']
