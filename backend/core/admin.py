from django.contrib import admin
from .models import User, Project, TeamMember


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'is_staff', 'created_at']
    search_fields = ['name', 'email']
    list_filter = ['is_staff', 'is_active']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['project_name', 'user', 'frontend', 'backend', 'database', 'status', 'created_at']
    list_filter = ['frontend', 'backend', 'database', 'status']
    search_fields = ['project_name', 'user__email']
    readonly_fields = ['created_at', 'last_viewed']


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'role', 'project']
    list_filter = ['role']
    search_fields = ['name', 'email']
