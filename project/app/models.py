from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField()
    contact=models.CharField(max_length=15)

    def __str__(self):
        return self.name    
    
class University(models.Model):
    roll_number = models.CharField(max_length=20, unique=True)
    stu_name = models.OneToOneField(Student, on_delete=models.CASCADE)

    def __str__(self):
        return self.roll_number