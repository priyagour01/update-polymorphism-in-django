from django.db import models

# Create your models here.

class User(models.Model):
    name = models.CharField(max_length=100)

    def display(self):
        return self.name
    
    def __str__(self):
        return self.name


class Admin(User):
    def display(self):
        return f"Admin: {self.name}"  