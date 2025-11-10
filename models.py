from django.db import models

# Create your models here.
class Formsmodel(models.Model):
    Role_id = models.AutoField(primary_key=True)
    Role_name = models.CharField(max_length=100)
    Description = models.CharField(max_length=200)
    Created_at = models.DateTimeField(auto_now_add=True)
    Updated_at = models.DateTimeField(auto_now=True)