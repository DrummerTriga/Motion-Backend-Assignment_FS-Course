from rest_framework import serializers

from comment.models import Comment
from user_profile.serializers import AuthorSerializer


class CommentSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = [
            "id",
            "author",
            "content",
            "created",
            "updated",
            "belongs_to_post",
        ]
        read_only_fields = ["belongs_to_post", "author"]
