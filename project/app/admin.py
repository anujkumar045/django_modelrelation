from django.contrib import admin
from .models import Student, University, Employee, Department

# Register your models here.
admin.site.register(Student)    
admin.site.register(University)
admin.site.register(Employee)
admin.site.register(Department)