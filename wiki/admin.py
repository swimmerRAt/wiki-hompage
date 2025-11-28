from django.contrib import admin
from .models import Page, PageRevision, Category, PageCategory


class PageRevisionInline(admin.TabularInline):
    model = PageRevision
    extra = 0
    readonly_fields = ['created_at', 'author']
    fields = ['content', 'summary', 'author', 'is_minor', 'created_at']


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'is_locked', 'view_count', 'updated_at']
    list_filter = ['is_locked', 'created_at', 'updated_at']
    search_fields = ['title', 'slug']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [PageRevisionInline]


@admin.register(PageRevision)
class PageRevisionAdmin(admin.ModelAdmin):
    list_display = ['page', 'author', 'summary', 'is_minor', 'created_at']
    list_filter = ['is_minor', 'created_at']
    search_fields = ['page__title', 'content', 'summary']
    readonly_fields = ['created_at']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'parent']
    search_fields = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(PageCategory)
class PageCategoryAdmin(admin.ModelAdmin):
    list_display = ['page', 'category', 'added_at']
    list_filter = ['category', 'added_at']
    search_fields = ['page__title', 'category__name']

