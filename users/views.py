from django.contrib.admindocs.views import TemplateDetailView
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from users.models import Role, CustomUser
from django.contrib.auth.models import User
from django.contrib.auth.views import LoginView
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from users.forms import RegistrationForm, LoginForm, RoleForm
from django.urls import reverse_lazy


class MainView(TemplateView):
    template_name = "users/main.html"

class UserManageView(TemplateView):
    template_name = "users/user_home.html"


class UserListView(ListView):
    model = CustomUser
    users = CustomUser.objects.all()
    template_name = 'users/user_list.html'
    context_object_name = 'users'


class RegistrationView(CreateView):
    model = CustomUser
    form_class = RegistrationForm
    context_object_name = 'customuser'
    success_url = reverse_lazy('users:manage_user')


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request, request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('users:manage_user')
    form = LoginForm()
    return render(request, 'users/login.html', {'form': form})


class UserDetailView(DetailView):
    model = CustomUser
    template = 'users/user_detail'
    context_object_name = 'custmuser'
    # permission_classes = [IsAdminOrReadOnly]


class RoleListView(ListView):
    model = Role
    roles = Role.objects.all()
    template_name = 'role_list.html'
    context_object_name = 'roles'


class RoleDetailView(DetailView):
    model = Role
    template = 'usess/role_detail'
    context_object_name = 'role'


class RoleCreateView(CreateView):
    model = Role
    form_class = RoleForm
    success_url = reverse_lazy('users:role_list')


class RoleUpdateView(UpdateView):
    model = Role
    form_class = RoleForm
    success_url = reverse_lazy('users:role_list')


class RoleDeleteView(DeleteView):
    pk_url_kwarg = 'pk'
    queryset = Role.objects.all()
    success_url = reverse_lazy('users:rolek_list')
