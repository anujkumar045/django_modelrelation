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
    roll_number = models.CharField(max_length=20)
    stu_name = models.OneToOneField(Student, on_delete=models.CASCADE)

    def __str__(self):
        return self.roll_number
    
class Department(models.Model):
 d_name = models.CharField(max_length=50)
 d_disc = models.TextField()
 def __str__(self):
   return self.d_name
 
class Employee(models.Model):
    name = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    mobile = models.CharField(max_length=10)
    email = models.EmailField(unique=True)
    course = models.CharField(max_length=50)
    dep_data = models.ForeignKey(Department,on_delete=models.CASCADE)
    def __str__(self):
       return self.name