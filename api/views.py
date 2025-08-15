from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from manageproject.models import Project, Task
from api.serializers import ProjectSerializer, TaskSerializer
from drf_spectacular.utils import extend_schema
from users.permission import IsAdminOrReadOnly, IsManagerOrReadOnly, IsDeveloperOrReadOnly


@extend_schema(
    summary="Получение списка проектов",
    description="Этот эндпоинт позволяет получить список всех проектов в базе данных. "
                "Вы также можете добавить новый проект с помощью POST-запроса.",
    responses={200: ProjectSerializer(many=True)}
)
class ProjectListCreateAPIView(ListCreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAdminOrReadOnly]

@extend_schema(
    summary="Работа с конкретным проектом",
    description="Позволяет получить информацию о проекте, обновить его данные или удалить.",
    responses={
        200: ProjectSerializer,
        204: None
    }
)

class ProjectDetailAPIView(RetrieveUpdateDestroyAPIView):
    """
    Представление для работы с отдельным проектом: просмотр, обновление и удаление.
    """
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAdminOrReadOnly, IsManagerOrReadOnly]

@extend_schema(
    summary="Получение списка проектов",
    description="Этот эндпоинт позволяет получить список всех задач в базе данных. "
                "Вы также можете добавить новую задачу с помощью POST-запроса.",
    responses={200: TaskSerializer(many=True)}
)
class TaskListCreateAPIView(ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAdminOrReadOnly, IsManagerOrReadOnly]

@extend_schema(
    summary="Работа с конкретнjой задачей",
    description="Позволяет получить информацию о задаче, обновить её данные или удалить.",
    responses={
        200: TaskSerializer,
        204: None
    }
)

class TaskDetailAPIView(RetrieveUpdateDestroyAPIView):
    """
    Представление для работы с отдельным проектом: просмотр, обновление и удаление.
    """
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsManagerOrReadOnly, IsDeveloperOrReadOnly]


