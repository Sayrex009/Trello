from celery import shared_task
from django.utils import timezone
from datetime import timedelta

from apps.common.models import Notification, Task


@shared_task
def send_notification(user_id: int, text: str):
    Notification.objects.create(
        user_id=user_id,
        text=text,
        is_read=False,
    )
    return True


@shared_task
def notify_task_assignees(task_id: int, text: str):
    task = Task.objects.get(id=task_id)
    user_ids = task.usertask_set.values_list("user_id", flat=True).distinct()

    for uid in user_ids:
        send_notification.delay(uid, text)

    return len(list(user_ids))


@shared_task
def deadline_reminder():
    today = timezone.localdate()
    tomorrow = today + timedelta(days=1)

    tasks = Task.objects.filter(deadline=tomorrow)

    for t in tasks:
        notify_task_assignees.delay(t.id, f"Ertaga deadline: {t.title}")

    return tasks.count()
