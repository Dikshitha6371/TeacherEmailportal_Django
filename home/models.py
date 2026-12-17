from django.db import models

# Create your models here.
class Student(models.Model):
    first_name=models.CharField(max_length=30)
    last_name=models.CharField(max_length=20)
    email=models.EmailField()
    mobile=models.PositiveBigIntegerField( )
    location=models.CharField(max_length=40)
    