from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Student


class StudentAPITests(APITestCase):
    def setUp(self):
        self.student = Student.objects.create(name="Alice", age=20, course="Python")

    def test_get_student_list(self):
        response = self.client.get(reverse("student-list"))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_create_student(self):
        payload = {"name": "Bob", "age": 22, "course": "Django"}
        response = self.client.post(reverse("student-list"), payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Student.objects.count(), 2)

    def test_update_student_with_put(self):
        payload = {"name": "Alice Updated", "age": 21, "course": "Django REST"}
        response = self.client.put(
            reverse("student-detail", kwargs={"pk": self.student.pk}),
            payload,
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.student.refresh_from_db()
        self.assertEqual(self.student.name, "Alice Updated")

    def test_partial_update_student_with_patch(self):
        payload = {"course": "DRF"}
        response = self.client.patch(
            reverse("student-detail", kwargs={"pk": self.student.pk}),
            payload,
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.student.refresh_from_db()
        self.assertEqual(self.student.course, "DRF")

    def test_delete_student(self):
        response = self.client.delete(reverse("student-detail", kwargs={"pk": self.student.pk}))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["message"], "Student deleted successfully")
        self.assertEqual(Student.objects.count(), 0)
