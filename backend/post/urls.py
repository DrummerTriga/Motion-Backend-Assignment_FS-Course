from django.urls import path

from .views import (
    ListCreatePostView,
    RetrieveUpdateDestroyPostView,
    ToggleLikeView,
    SharePostView,
    LikedPostsView,
    # FollowingPostsView,
    FriendsPostsView,
)

urlpatterns = [
    path("", ListCreatePostView.as_view()),
    path("<int:pk>/", RetrieveUpdateDestroyPostView.as_view()),
    path("toggle-like/<int:pk>/", ToggleLikeView.as_view()),
    path("share/<int:post_id>/", SharePostView.as_view()),
    path("likes/", LikedPostsView.as_view()),
    path("following/", FriendsPostsView.as_view()),
    path("friends/", FriendsPostsView.as_view()),
]
