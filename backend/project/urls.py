"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from rest_framework.permissions import AllowAny

from project import settings

schema_view = get_schema_view(
    openapi.Info(
        title="WhoIsJason API",
        default_version='v1',
        description="An API for whoisjason",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="whoisjasondev@gmail.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,  # Set to False restrict access to protected endpoints
    permission_classes=[AllowAny, ],  # Permissions for docs access
)

urlpatterns = [
    path("backend/api/admin/", admin.site.urls),
    path("backend/api/auth/", include("user_auth.urls")),
    path("backend/api/users/", include("user_profile.urls")),
    path("backend/api/social/posts/", include("post.urls")),
    path("backend/api/social/comments/", include("comment.urls")),
    path('backend/docs/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),

]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
