from django.db import models
import uuid
import os

def student_photo_path(instance, filename):
    # This function generates a unique file path for each uploaded photo
    ext = filename.split('.')[-1]
    filename = f'{uuid.uuid4()}.{ext}'  # unique filename with uuid4
    return os.path.join('student_photos', filename)

class Student(models.Model):
    name = models.CharField(max_length=100)
    student_class = models.CharField(max_length=20)
    section = models.CharField(max_length=5)
    id_number = models.CharField(max_length=20, unique=True)
    photo = models.ImageField(upload_to=student_photo_path)

    def __str__(self):
        return f"{self.name} ({self.id_number})"
