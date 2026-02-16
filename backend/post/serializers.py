from rest_framework import serializers

from post.models import Post
from user_profile.serializers import AuthorSerializer


class PostSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    likes_count = serializers.SerializerMethodField()
    shared_post = serializers.PrimaryKeyRelatedField(
        queryset=Post.objects.all(), required=False
    )

    class Meta:
        model = Post
        fields = [
            "id",
            "author",
            "content",
            "images",
            "created",
            "updated",
            "likes_count",
            "liked_users",
            "shared_post",
            "comments",
        ]
        read_only_fields = ["author", "created", "updated", "comments"]

    def get_likes_count(self, obj):
        return obj.liked_users.count()
