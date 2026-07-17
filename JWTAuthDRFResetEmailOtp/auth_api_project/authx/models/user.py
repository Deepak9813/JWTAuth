from django.db import models
from django.contrib.auth.models import AbstractUser

import uuid

# Create your models here.

#custom User model
class User(AbstractUser):
    reference_id = models.UUIDField(unique = True, null = False, default = uuid.uuid4)
    full_name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    tc = models.BooleanField(default=False)          #tc =  terms and condition

    USERNAME_FIELD = "email"            #email baata login garna 
    REQUIRED_FIELDS = ["full_name", "username", "tc"]        #for admin creation[i.e. these fields also ask when creating admin(superuser)]


    class Meta:
        db_table = 'user'
