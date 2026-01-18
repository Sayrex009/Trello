from django.db.models.signals import post_save
from django.dispatch import receiver

from apps.common.models import TaskLog
from .tasks import notify_task_assignees


@receiver(post_save, sender=TaskLog)
def tasklog_created(sender, instance: TaskLog, created, **kwargs):
    if not created:
        return

    text = f"Task: {instance.task.title} | {instance.log or 'Yangi log'}"
    notify_task_assignees.delay(instance.task_id, text)
