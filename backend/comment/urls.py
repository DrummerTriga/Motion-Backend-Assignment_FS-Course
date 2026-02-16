from django.urls import path

from comment.views import AddCommentTopPostView

urlpatterns = [path("<int:pk>/", AddCommentTopPostView.as_view())]
