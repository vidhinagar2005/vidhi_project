from django.db import models

# Create your models here.

class Emp(models.Model):
    fname = models.CharField(max_length=30)
    lname = models.CharField(max_length=30)
    age = models.IntegerField()
    salary = models.DecimalField(max_digits=10,decimal_places=2)
    img = models.ImageField(upload_to="img")

    def __str__(self):
        return self.fname
    
    