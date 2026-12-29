from rest_framework import generics
from buildings.models import Building, Unit
from .serializers import BuildingSerializer, UnitSerializer
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .permissions import IsAdminOrBuildingManager
from .swagger import (
    building_create_docs,
    building_list_docs,
    building_retrieve_docs,
    building_update_docs,
    building_partial_update_docs,
    building_delete_docs,
    unit_list_docs,
    unit_create_docs,
    unit_retrieve_docs,
    unit_update_docs,
    unit_partial_update_docs,
    unit_delete_docs,
)




class BuildingListCreateView(generics.ListCreateAPIView):
    serializer_class = BuildingSerializer
    permission_classes = [IsAdminOrBuildingManager]

    def get_queryset(self):
        user = self.request.user

        if not user.is_authenticated:
            return Building.objects.none()

        if user.is_superuser or user.role == "ADMIN":
            return Building.objects.all()

        return Building.objects.filter(manager=user)
    


    def perform_create(self, serializer):
        user = self.request.user

        if user.role or user.is_superuser == "ADMIN":
            serializer.save()
        else:
            serializer.save(manager=user)


    @building_list_docs
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @building_create_docs
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)




class BuildingDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = BuildingSerializer
    permission_classes = [IsAdminOrBuildingManager]

    def get_queryset(self):
        user = self.request.user

        if not user.is_authenticated:
            return Building.objects.none()

        if user.role or user.is_superuser == "ADMIN":
            return Building.objects.all()

        return Building.objects.filter(manager=user)

    def perform_update(self, serializer):
        user = self.request.user

        if user.role == "ADMIN":
            serializer.save()
        else:
            serializer.save(manager=user)


    @building_retrieve_docs
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @building_update_docs
    def put(self, request, *args, **kwargs):
        return super().put(request, *args, **kwargs)

    @building_partial_update_docs
    def patch(self, request, *args, **kwargs):
        return super().patch(request, *args, **kwargs)




class BuildingDeleteView(generics.DestroyAPIView):
    """Delete Building"""
    queryset = Building.objects.all()
    serializer_class = BuildingSerializer
    permission_classes = [IsAdminUser]


    @building_delete_docs
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)



class UnitListCreateView(generics.ListCreateAPIView):
    """List & Create"""
    serializer_class = UnitSerializer
    permission_classes = [IsAdminOrBuildingManager]

    def get_queryset(self):
        user = self.request.user

        if not user.is_authenticated:
            return Unit.objects.none()

        if user.is_superuser or user.role == "ADMIN":
            return Unit.objects.select_related("building").all()

        return Unit.objects.select_related("building").filter(
            building__manager=user)


    @unit_list_docs
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @unit_create_docs
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)




class UnitDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = UnitSerializer
    permission_classes = [IsAdminOrBuildingManager]

    def get_queryset(self):
        user = self.request.user

        if not user.is_authenticated:
            return Building.objects.none()

        if user.role or user.is_superuser == "ADMIN":
            return Unit.objects.select_related("building").all()

        return Unit.objects.select_related("building").filter(
            building__manager=user
        )

    @unit_retrieve_docs
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    @unit_update_docs
    def put(self, request, *args, **kwargs):
        return super().put(request, *args, **kwargs)

    @unit_partial_update_docs
    def patch(self, request, *args, **kwargs):
        return super().patch(request, *args, **kwargs)

    @unit_delete_docs
    def delete(self, request, *args, **kwargs):
        return super().delete(request, *args, **kwargs)
