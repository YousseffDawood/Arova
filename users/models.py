from django.db import models
from django.contrib.auth.models import AbstractUser
class Role(models.Model):
    name = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.name

class User(AbstractUser):
    role = models.ForeignKey(Role, on_delete=models.PROTECT, related_name="users", null=True, blank=True)
    email = models.CharField(max_length=100, blank=True, null=True)

    def is_admin(self):
        return self.role is not None and self.role.name == "admin"

    def can_comment(self):
        return self.is_authenticated and self.role is not None and self.role.name in ["user", "editor", "admin"]

    def can_post(self):
        return self.role is not None and self.role.name in ["editor", "admin"]
