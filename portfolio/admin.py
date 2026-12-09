from django.contrib import admin

from .models import Project, Screenshot, Skill


class ScreenshotInline(admin.TabularInline):
    """Edit a project's screenshots as rows on the project's own admin page."""
    model = Screenshot
    extra = 1


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'order']
    list_filter = ['category']
    prepopulated_fields = {'slug': ['name']}


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'order', 'featured', 'is_published']
    # These three can be changed right from the list page.
    list_editable = ['order', 'featured', 'is_published']
    prepopulated_fields = {'slug': ['title']}
    # The two-box picker for choosing tools.
    filter_horizontal = ['tools']
    inlines = [ScreenshotInline]
