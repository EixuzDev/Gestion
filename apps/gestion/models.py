from django.db import models

# Create your models here.

class Usuario(models.Model):
    id_user = models.AutoField(primary_key=True)
    username = models.CharField(unique=True, max_length=50)
    email = models.CharField(unique=True)
    password = models.CharField(max_length=50)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)

