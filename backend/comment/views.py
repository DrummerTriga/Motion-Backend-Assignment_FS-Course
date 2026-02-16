from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response

from comment.models import Comment
from comment.serializer import CommentSerializer


# Create your views here.
class AddCommentTopPostView(GenericAPIView):
    serializer_class = CommentSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(belongs_to_post_id=kwargs["pk"], author=request.user.profile)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def get(self, request, *args, **kwargs):
        comments = Comment.objects.filter(belongs_to_post_id=self.kwargs["pk"])
        return Response(
            CommentSerializer(comments, many=True).data, status=status.HTTP_200_OK
        )
