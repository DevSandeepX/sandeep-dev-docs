from django.contrib import admin
from .models import Topic, Workspace


class TopicInline(admin.TabularInline):
    model = Topic
    extra = 1
    fields = ('name', 'slug', 'order', 'description')
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('order',)


@admin.register(Workspace)
class WorkspaceAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)
    inlines = [TopicInline]


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('name', 'workspace', 'order', 'updated_at')
    list_filter = ('workspace',)
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}
    ordering = ('workspace', 'order')