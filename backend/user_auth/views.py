from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from project import settings
from user_auth.models import PasswordReset, RegistrationProfile
from user_auth.serializers import (
    RegistrationResetRequestSerializer,
    RegistrationValidateSerializer,
    PasswordResetRequestSerializer,
    PasswordResetValidateSerializer,
)

User = get_user_model()


# Registration
class RegistrationView(GenericAPIView):
    serializer_class = RegistrationResetRequestSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"]

        if User.objects.filter(email=email).exists():
            return Response(
                {"message": "An account already exists with the given email."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user = User.objects.create_user(username=email, email=email)
        registration = RegistrationProfile.objects.get(user=user)

        send_mail(
            subject="Registration Code",
            message=f"Here is your registration code: {registration.code}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email],
            fail_silently=False,
        )

        return Response(
            {"message": "Your registration code was sent to your email"},
            status=status.HTTP_200_OK,
        )


class RegistrationValidationView(GenericAPIView):
    serializer_class = RegistrationValidateSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        code = serializer.validated_data["code"]
        email = serializer.validated_data["email"]
        first_name = serializer.validated_data["first_name"]
        last_name = serializer.validated_data["last_name"]
        password = serializer.validated_data["password"]

        profile = (
            RegistrationProfile.objects.select_related("user").filter(code=code).first()
        )
        if not profile:
            return Response(
                {
                    "message": "The code entered isn't valid or you haven't registered yet."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        if profile.user.email != email:
            return Response(
                {"email": "This email does not match the registration code."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user = profile.user
        user.first_name = first_name
        user.last_name = last_name
        user.set_password(password)
        user.save()

        return Response(
            {"message": "Registration and password set successfully."},
            status=status.HTTP_200_OK,
        )


# Password Reset
class PasswordResetRequestView(GenericAPIView):
    serializer_class = PasswordResetRequestSerializer
    permission_classes = [AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"]
        user = User.objects.filter(email=email).first()

        if user:
            PasswordReset.objects.filter(user=user).delete()
            reset = PasswordReset.objects.create(user=user)

            send_mail(
                "Password-Reset Code",
                f"Here is your password-reset code: {reset.code}.",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email],
                fail_silently=False,
            )

        return Response(
            {"message": "If the email exists, a code will be sent."},
            status=status.HTTP_200_OK,
        )


class PasswordResetValidateView(GenericAPIView):
    serializer_class = PasswordResetValidateSerializer
    permission_classes = [AllowAny]

    def patch(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        code = serializer.validated_data["code"]
        password = serializer.validated_data["password"]

        reset = (
            PasswordReset.objects.select_related("user")
            .filter(code=code, is_used=False)
            .first()
        )

        if not reset:
            return Response(
                {"message": "Code not valid, or already used."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user = reset.user
        user.set_password(password)
        user.save()

        reset.delete()

        return Response(
            {"message": "Password updated successfully."}, status=status.HTTP_200_OK
        )
