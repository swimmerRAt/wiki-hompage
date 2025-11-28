from django.contrib import admin
from .models import Thread, Post


class PostInline(admin.TabularInline):
    model = Post
    extra = 0
    readonly_fields = ['created_at', 'edited_at']
    fields = ['author', 'content', 'is_deleted', 'created_at']


@admin.register(Thread)
class ThreadAdmin(admin.ModelAdmin):
    list_display = ['title', 'page', 'created_by', 'is_closed', 'is_pinned', 'created_at']
    list_filter = ['is_closed', 'is_pinned', 'created_at']
    search_fields = ['title', 'page__title']
    inlines = [PostInline]


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['thread', 'author', 'is_deleted', 'created_at', 'edited_at']
    list_filter = ['is_deleted', 'created_at']
    search_fields = ['thread__title', 'content', 'author__username']
    readonly_fields = ['created_at', 'edited_at']

