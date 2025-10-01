from django.urls import path
from .views import CompletedTaskList, TaskListCreate, TaskDetail

urlpatterns = [
    path("tasks/", TaskListCreate.as_view(), name='task-list-create'),
    path('tasks/<int:pk>/', TaskDetail.as_view(), name='task-detail'),
    path('tasks/completed/', CompletedTaskList.as_view(), name='completed-tasks')
]



