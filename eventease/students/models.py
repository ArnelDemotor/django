from django.db import models

class Student(models.Model):
    s_id = models.IntegerField()  # Allow duplicates for now
    s_name = models.CharField(max_length=100)
    s_dept = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.s_name} ({self.s_id})"
