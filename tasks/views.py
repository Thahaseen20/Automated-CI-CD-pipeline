import json

from django.http import HttpRequest, JsonResponse
from django.views.decorators.csrf import csrf_exempt

from tasks.models import Task


def health(request: HttpRequest) -> JsonResponse:
    return JsonResponse({"status": "ok"})


@csrf_exempt
def task_collection(request: HttpRequest) -> JsonResponse:
    if request.method == "GET":
        tasks = list(Task.objects.values("id", "title", "completed", "created_at"))
        return JsonResponse(tasks, safe=False)

    if request.method == "POST":
        try:
            data = json.loads(request.body)
        except (json.JSONDecodeError, UnicodeDecodeError):
            return JsonResponse({"error": "Request body must be valid JSON."}, status=400)

        if not isinstance(data, dict):
            return JsonResponse({"error": "Request body must be a JSON object."}, status=400)

        title = data.get("title")
        if not isinstance(title, str) or not title.strip():
            return JsonResponse({"error": "A non-empty title is required."}, status=400)
        if len(title.strip()) > 200:
            return JsonResponse({"error": "Title must be 200 characters or fewer."}, status=400)

        task = Task.objects.create(title=title.strip())
        return JsonResponse(
            {
                "id": task.id,
                "title": task.title,
                "completed": task.completed,
                "created_at": task.created_at,
            },
            status=201,
        )

    return JsonResponse({"error": "Method not allowed."}, status=405)
