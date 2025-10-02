from django.urls import path
from .views import PostListCreate, PostDetail, CommentListCreate, TagListCreate

urlpatterns = [
    path('posts/', PostListCreate.as_view(), name='post-list-create'),
    path('posts/<int:pk>/', PostDetail.as_view(), name='post-detail'),
    path('comments/', CommentListCreate.as_view(), name='comment-list-create'),
    path('tags/', TagListCreate.as_view(), name='tag-list-create'),
]
