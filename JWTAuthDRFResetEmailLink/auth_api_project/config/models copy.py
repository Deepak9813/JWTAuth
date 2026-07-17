import uuid

from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Base(models.Model):
    reference_id = models.UUIDField(unique=True, null=False, default=uuid.uuid4, editable=False)

    created_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='+',
                                   null=True, blank=False, db_column='created_by')
    created_at = models.DateTimeField(null=True, blank=True)

    updated_by = models.ForeignKey(User, on_delete=models.PROTECT, related_name='+',
                                   null=True, db_column='updated_by')
    updated_at = models.DateTimeField(null=True)

    is_delete = models.BooleanField(default=False)


    class Meta:
        abstract = True             #does not create database of this model[i.e. making Virtual Class]

    