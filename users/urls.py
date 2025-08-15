
from django.urls import path
from users.views import RegistrationView, UserListView, UserDetailView, user_login, MainView, \
    UserManageView
from users.views import RoleListView, RoleDetailView, RoleCreateView, RoleUpdateView, RoleDeleteView

app_name = 'users'


urlpatterns = [
    path('', MainView.as_view(), name = 'main'),
    path('usermanage/', UserManageView.as_view(), name='manage_user'),
    path('login/', user_login, name='login'),
    path('registr/', RegistrationView.as_view(), name='registr'),
    path('users/', UserListView.as_view(), name='user_list'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user_detail'),
    path('roles/', RoleListView.as_view(), name = 'role_list' ),
    path('role/<int:pk>/', RoleDetailView.as_view(), name = 'role_detail' ),
    path('create_role/', RoleCreateView.as_view(), name='create_role'),
    path('edit_role/<int:pk>/', RoleUpdateView.as_view(), name='update_role'),
    path('delete_role/<int:pk>/',RoleDeleteView.as_view(), name='delete_role'),
]