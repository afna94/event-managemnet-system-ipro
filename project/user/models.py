from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import validate_email
from django.conf import settings


class User(AbstractUser):
    mobile = models.BigIntegerField(null=True, blank=True, unique=True, error_messages={"unique": "Mobile already registered"})
    email = models.EmailField(null=True, blank=True, unique=True,validators=[validate_email], error_messages={"unique": "Email already registered"})
    is_manager= models.BooleanField('Is manager', default=False)
    is_provider = models.BooleanField('Is provider', default=False)
    is_organizer = models.BooleanField('Is organizer', default=False)
    is_customer = models.BooleanField('Is customer', default=False)
    is_govt = models.BooleanField('Is govt', default=False)


    class Meta:
        db_table = 'user_user'
        verbose_name = 'user'
        verbose_name_plural = 'users'
        ordering = ["-id"]

    def __str__(self):
        return self.username