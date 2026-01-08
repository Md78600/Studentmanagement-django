from django.db import models


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='students/', blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
