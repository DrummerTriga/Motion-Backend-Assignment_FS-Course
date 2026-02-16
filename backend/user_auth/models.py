import random
import string

from django.conf import settings
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver


# Tools:
def code_generator(length=12):
    characters = string.ascii_letters + string.digits
    return "".join(random.choice(characters) for _ in range(length))


# Models:
class RegistrationProfile(models.Model):
    code = models.CharField(max_length=12, unique=True, default=code_generator)
    user = models.OneToOneField(to=settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user}"

    @receiver(post_save, sender=settings.AUTH_USER_MODEL)
    def create_registration_profile(sender, instance, **kwargs):
        profile, created = RegistrationProfile.objects.get_or_create(user=instance)


class PasswordReset(models.Model):
    code = models.CharField(max_length=12, default=code_generator)
    user = models.ForeignKey(to=settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    is_used = models.BooleanField(default=False)

    def __str__(self):
        return f"PasswordReset({self.user}, {self.code})"
