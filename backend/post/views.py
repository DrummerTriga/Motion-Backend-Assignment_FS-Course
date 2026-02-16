from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework.filters import SearchFilter
from rest_framework.generics import (
    ListAPIView,
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView,
    GenericAPIView,
    CreateAPIView,
)
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from post.models import Post
from post.serializers import PostSerializer
from user.permissions import (
    IsAdminOrAuthorOrReadOnly,
)


class ListCreatePostView(ListCreateAPIView):
    queryset = Post.objects.all().order_by("-created")
    serializer_class = PostSerializer
    filter_backends = [SearchFilter]
    search_fields = ["content", "author__username"]
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(author=self.request.user.profile)


class RetrieveUpdateDestroyPostView(RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [IsAdminOrAuthorOrReadOnly]


class ToggleLikeView(GenericAPIView):
    queryset = Post.objects.all()
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request, *args, **kwargs):
        post = self.get_object()
        user = request.user.profile

        if post.liked_users.filter(id=user.id).exists():
            post.liked_users.remove(user)
            liked = False
        else:
            post.liked_users.add(user)
            liked = True

        return Response({"liked": liked, "likes_count": post.liked_users.count()})


class SharePostView(CreateAPIView):
    serializer_class = PostSerializer
    queryset = Post.objects.all()
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        original_post = get_object_or_404(Post, pk=self.kwargs["post_id"])
        serializer.save(author=self.request.user.profile, shared_post=original_post)


class LikedPostsView(ListAPIView):
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Post.objects.filter(liked_users=self.request.user.profile).order_by(
            "-created"
        )


class FriendsPostsView(ListAPIView):
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user.profile
        followers = user.profile.followers.all()
        following = user.following.all()

        friends = followers.filter(id__in=following.values_list("id", flat=True))

        return Post.objects.filter(author__in=friends).order_by("-created")


class FollowingPostsView(ListAPIView):
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user.profile

        following_users = user.following.all()

        return Post.objects.filter(author__in=following_users).order_by("-created")
