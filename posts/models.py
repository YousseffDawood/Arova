from django.db import models
from django.db import models
# from users.models import User  
from django.conf import settings


# User = settings.AUTH_USER_MODEL



class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    poster = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="posts"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="comments")
    commenter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="comments")
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # is_approved = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.commenter.username} on {self.post.title}"