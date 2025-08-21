from rest_framework import permissions



class CheckRole(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.role=='client':
            return True
        return False


class CheckAutherReview(permissions.BasePermission):
    def has_object_permission(self, request, view,obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return obj.owner==request.user


class HotelCreateRole(permissions.BasePermission):

    def has_permission(self, request, view):
        if request.user.role == 'owner':
            return True
        else:
            return False

class HotelEditeOwner(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user







