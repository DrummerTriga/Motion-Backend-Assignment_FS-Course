from django.conf import settings
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


# Create your models here.
class UserProfile(models.Model):
    user = models.OneToOneField(
        to=settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    birth_date = models.DateField(null=True, blank=True)
    about_me = models.TextField(max_length=500, null=True, blank=True)
    address = models.TextField(max_length=500, null=True, blank=True)
    phone_number = models.CharField(max_length=20, null=True, blank=True)
    # posts = models. TODO: check with Posts Model - should come from there
    # comments = models. TODO: check with Comments Model - should come from there
    # liked_posts = models.ManyToManyField(to="Post", related_name="liked_users", blank=True)
    followers = models.ManyToManyField(
        to=settings.AUTH_USER_MODEL,
        related_name="following",
        symmetrical=False,
        blank=True,
    )

    def __str__(self):
        return self.user.email


@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)
