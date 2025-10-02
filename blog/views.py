from rest_framework import generics
from .models import Post, Comment, Tag
from .serializers import PostSerializer, TagSerializer, CommentSerializer

from rest_framework import generics
from .models import Post, Comment, Tag
from .serializers import PostSerializer, CommentSerializer, TagSerializer

class PostListCreate(generics.ListCreateAPIView):
    serializer_class = PostSerializer

    def get_queryset(self):
        # ✅ Optimize queries
        return (
            Post.objects.all()
            .prefetch_related("comments")   # one-to-many reverse
            .prefetch_related("tags")       # many-to-many
        )


class PostDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PostSerializer

    def get_queryset(self):
        # ✅ Optimize detail query as well
        return (
            Post.objects.all()
            .prefetch_related("comments")
            .prefetch_related("tags")
        )


class CommentListCreate(generics.ListCreateAPIView):
    queryset = Comment.objects.select_related("post")  # ✅ ForeignKey optimization
    serializer_class = CommentSerializer


class TagListCreate(generics.ListCreateAPIView):
    queryset = Tag.objects.all().prefetch_related("posts")  # ✅ Many-to-Many optimization
    serializer_class = TagSerializer

