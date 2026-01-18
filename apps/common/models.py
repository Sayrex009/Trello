from django.db import models
from django.contrib.auth.models import AbstractUser
from channels.layers import get_channel_layer 
from asgiref.sync import async_to_sync


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = models.Manager()

    class Meta:
        abstract = True


class User(AbstractUser):
    full_name = models.CharField(max_length=255)
    email = models.CharField(max_length=255)
    photo = models.CharField(null=True,blank=True)
    nick_name = models.CharField(max_length=255,null=False)
    last_active = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name

class Desk(BaseModel):
    title = models.CharField(max_length=255)
    background_image = models.ImageField(null=True)
    owner = models.ForeignKey(
        User, 
        on_delete=models.CASCADE)
    
    def __str__(self):
        return self.title


class Column(BaseModel):
    title = models.CharField(max_length=255)
    order = models.IntegerField()
    desk = models.ForeignKey(
        Desk, 
        on_delete=models.CASCADE, 
        related_name="columns")
    
    def __str__(self):
        return self.title

class Color(BaseModel):
    title = models.CharField(max_length=7)

    def __str__(self):
        return self.title

class Category(BaseModel):
    title = models.CharField(max_length=100)
    color = models.ForeignKey(
        Color,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.title

class Task(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    deadline = models.DateField(null=True, blank=True)
    column = models.ForeignKey(
        Column, 
        on_delete=models.CASCADE, 
        related_name="tasks"
    )

    class Meta:
        ordering = ("created_at", )

    def __str__(self):
        return self.title

class TaskCategory(BaseModel):
    category = models.ForeignKey(
        Category, 
        null=True, 
        on_delete=models.CASCADE
    )

    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.category.title} - {self.task.title}"

class TaskLog(BaseModel):
    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="logs"
    )
    user = models.ForeignKey(
        User,
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )

    log = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.user.full_name} - {self.task.title}"

class UserTask(BaseModel):
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE
    )

    task = models.ForeignKey(
        Task, 
        on_delete=models.CASCADE
    )
    def __str__(self):
        return f"{self.user.full_name} - {self.task.title}"

class Notification(BaseModel):
    def save(self): 
        if not self.pk: 
            count = Notification.objects.filter(is_read=False).count() + 1 
            channel_layer = get_channel_layer() 
            async_to_sync(channel_layer.group_send)( 
                "user_notifications", 
                { 
                    "type": "send_notification", 
                    "unread_messages": count 
                }, 
            ) 
 
        return super().save()

    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE
    )

    text = models.TextField()
    is_read = models.BooleanField(default=False)    
    def __str__(self):
        return self.user.full_name

class CheckList(BaseModel):
    parent = models.ForeignKey(
        "self",
        null=True, blank=True,
        on_delete=models.CASCADE
    )

    task = models.ForeignKey(
        "Task",
        on_delete=models.CASCADE,
        related_name="checklist_items"
    )

    title = models.CharField(max_length=255)
    is_done = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.task.title} - {self.title}"
