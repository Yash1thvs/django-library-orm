from rest_framework import generics
from .models import Task
from .serializers import TaskSerializers

# Create your views here.
class TaskListCreate(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializers

class TaskDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializers

class CompletedTaskList(generics.ListAPIView):
    serializer_class = TaskSerializers

    def get_queryset(self):
        return Task.objects.filter(completed=True)
