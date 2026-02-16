from django.db import models

from post.models import Post
from user_profile.models import UserProfile


# Create your models here.


class Comment(models.Model):
    content = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    belongs_to_post = models.ForeignKey(
        to=Post, on_delete=models.CASCADE, related_name="comments"
    )
    author = models.ForeignKey(to=UserProfile, on_delete=models.SET_NULL, null=True)
