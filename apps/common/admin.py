from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import (
    User,
    Desk,
    Column,
    Task,
    TaskCategory,
    TaskLog,
    UserTask,
    Category,
    Color,
    Notification,
    CheckList,
)

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ("id", "full_name", "username", "email", "nick_name", "is_staff", "last_active")
    search_fields = ("full_name", "username", "email", "nick_name")
    list_filter = ("is_staff", "is_superuser", "is_active")
    ordering = ("-date_joined",)

    fieldsets = (
        ("Asosiy ma'lumotlar", {
            "fields": ("username", "password")
        }),
        ("Shaxsiy ma'lumotlar", {
            "fields": ("full_name", "nick_name", "email", "photo")
        }),
        ("Ruxsatlar", {
            "fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")
        }),
        ("Muhim sanalar", {
            "fields": ("last_login", "last_active", "date_joined")
        }),
    )

    readonly_fields = ("last_login", "last_active", "date_joined")


class ColumnInline(admin.TabularInline):
    model = Column
    extra = 0


class TaskInline(admin.TabularInline):
    model = Task
    extra = 0


class TaskLogInline(admin.TabularInline):
    model = TaskLog
    extra = 0
    readonly_fields = ("created_at",)


class CheckListInline(admin.TabularInline):
    model = CheckList
    extra = 0


class TaskCategoryInline(admin.TabularInline):
    model = TaskCategory
    extra = 0


class UserTaskInline(admin.TabularInline):
    model = UserTask
    extra = 0

@admin.register(Desk)
class DeskAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "owner", "created_at")
    search_fields = ("title",)
    list_filter = ("owner",)
    inlines = (ColumnInline,)

@admin.register(Column)
class ColumnAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "desk", "order", "created_at")
    list_filter = ("desk",)
    ordering = ("desk", "order")
    inlines = (TaskInline,)

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "column", "deadline", "created_at")
    list_filter = ("column", "deadline")
    search_fields = ("title", "description")
    date_hierarchy = "created_at"

    inlines = (
        TaskCategoryInline,
        UserTaskInline,
        TaskLogInline,
        CheckListInline,
    )


@admin.register(Color)
class ColorAdmin(admin.ModelAdmin):
    list_display = ("id", "title")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "color")
    list_filter = ("color",)

@admin.register(TaskLog)
class TaskLogAdmin(admin.ModelAdmin):
    list_display = ("id", "task", "user", "log", "created_at")
    list_filter = ("user", "task")
    search_fields = ("log",)

@admin.register(UserTask)
class UserTaskAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "task", "created_at")
    list_filter = ("user",)

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "is_read", "created_at")
    list_filter = ("is_read", "user")
    search_fields = ("text",)

@admin.register(CheckList)
class CheckListAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "task", "is_done", "created_at")
    list_filter = ("is_done",)
    search_fields = ("title",)
