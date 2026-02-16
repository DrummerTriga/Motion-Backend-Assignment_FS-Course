from django.urls import path

from user_profile.views import UserProfileRetrieveUpdateDestroyAPIView

urlpatterns = [path("me/", UserProfileRetrieveUpdateDestroyAPIView.as_view())]
