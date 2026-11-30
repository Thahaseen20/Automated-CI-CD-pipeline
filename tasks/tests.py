import json

from django.test import TestCase

from tasks.models import Task


class HealthEndpointTests(TestCase):
    def test_health_returns_ok(self):
        response = self.client.get("/health/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})


class TaskEndpointTests(TestCase):
    def test_get_returns_created_tasks(self):
        task = Task.objects.create(title="Run tests")

        response = self.client.get("/tasks/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0]["id"], task.id)
        self.assertEqual(response.json()[0]["title"], "Run tests")

    def test_post_creates_task(self):
        response = self.client.post(
            "/tasks/",
            data=json.dumps({"title": "  Ship it  "}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["title"], "Ship it")
        self.assertTrue(Task.objects.filter(title="Ship it").exists())

    def test_post_rejects_malformed_json(self):
        response = self.client.post("/tasks/", data="{", content_type="application/json")

        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_post_rejects_non_object_json(self):
        response = self.client.post("/tasks/", data="[]", content_type="application/json")

        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json())

    def test_post_rejects_missing_or_blank_title(self):
        for body in ({}, {"title": "  "}):
            with self.subTest(body=body):
                response = self.client.post(
                    "/tasks/", data=json.dumps(body), content_type="application/json"
                )
                self.assertEqual(response.status_code, 400)

    def test_post_rejects_overlong_title(self):
        response = self.client.post(
            "/tasks/",
            data=json.dumps({"title": "x" * 201}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)

    def test_task_collection_rejects_other_methods(self):
        response = self.client.put("/tasks/")

        self.assertEqual(response.status_code, 405)
