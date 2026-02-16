from django.urls import path
from rest_framework_simplejwt import views as jwt_views

from user_auth.views import (
    PasswordResetRequestView,
    PasswordResetValidateView,
    RegistrationView,
    RegistrationValidationView,
)

urlpatterns = [
    # Registratiom:
    path("registration/", RegistrationView.as_view()),
    path("registration/validation/", RegistrationValidationView.as_view()),
    # Token:
    path("token/", jwt_views.TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", jwt_views.TokenRefreshView.as_view(), name="token_refresh"),
    path("token/verify/", jwt_views.TokenVerifyView.as_view(), name="token_verify"),
    # Password-Reset:
    path("password-reset/", PasswordResetRequestView.as_view()),
    path("password-reset/validation/", PasswordResetValidateView.as_view()),
]
