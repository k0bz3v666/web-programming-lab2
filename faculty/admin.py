from django.contrib import admin

from .models import Department, HomePage, Program, Teacher


class TeacherInline(admin.TabularInline):
    model = Teacher
    extra = 1


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'head']
    inlines = [TeacherInline]


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'department', 'coordinator_name']
    list_filter = ['department']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'position', 'degree', 'department']
    list_filter = ['department']


admin.site.register(HomePage)
