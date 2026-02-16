from django.contrib import admin

from user_auth.models import RegistrationProfile, PasswordReset

# Register your models here.
admin.site.register(RegistrationProfile)
admin.site.register(PasswordReset)
