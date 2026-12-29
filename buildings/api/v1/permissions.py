from rest_framework.permissions import BasePermission


class IsAdminOrBuildingManager(BasePermission):
    """
    Allow access only to admins and building managers.
    Object-level access is restricted to buildings
    managed by the current user.
    """

    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            return False

        if user.is_superuser or user.role in ['ADMIN', "BUILDING_MANAGER"]:
            return True


    def has_object_permission(self, request, view, obj):
        user = request.user

        if user.is_superuser or user.role == "ADMIN":
            return True

        if user.role == "BUILDING_MANAGER":
            if hasattr(obj, "manager_id"):
                return obj.manager_id == user.id

            if hasattr(obj, "building"):
                return obj.building.manager_id == user.id

        return False
