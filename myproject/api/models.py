from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    city=models.CharField(max_length=100, default='Unknown')  # New field added with a default value

    def __str__(self):
        return self.name

