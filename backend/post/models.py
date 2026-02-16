from django.db import models

from user_profile.models import UserProfile


class Post(models.Model):
    content = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    images = models.TextField(blank=True)
    author = models.ForeignKey(
        to=UserProfile, on_delete=models.CASCADE, related_name="posts"
    )

    liked_users = models.ManyToManyField(
        to=UserProfile, related_name="liked_posts", blank=True
    )

    shared_post = models.ForeignKey(
        "self", on_delete=models.SET_NULL, null=True, blank=True, related_name="shares"
    )

    def __str__(self):
        return f"Post {self.id}: {self.content}"
