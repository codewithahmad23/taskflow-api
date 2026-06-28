from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    
    email = models.EmailField(unique=True)  
    bio = models.TextField(blank=True)      
    avatar = models.ImageField(upload_to='avatars/',null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Email se login karein, username se nahi
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    def __str__(self):
        return self.email

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"