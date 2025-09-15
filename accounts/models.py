from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = (
        ('trainee', 'Trainee'),
        ('trainer', 'Trainer'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='trainee')
    
    @property
    def is_trainer(self):
        return self.role == 'trainer'

    def __str__(self):
        return self.username