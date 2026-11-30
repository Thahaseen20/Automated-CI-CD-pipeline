from django.urls import path

from tasks.views import health, task_collection

urlpatterns = [
    path("health/", health, name="health"),
    path("tasks/", task_collection, name="task-collection"),
]
