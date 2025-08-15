from rest_framework.permissions import BasePermission

class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.role.rolename == 'admin') or request.method in ('GET', 'HEAD', 'OPTIONS')

class IsManagerOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.role.rolename == 'manager') or request.method in ('GET', 'HEAD', 'OPTIONS')

class IsDeveloperOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.role.rolename == 'developer') or request.method in ('GET', 'HEAD', 'OPTIONS')