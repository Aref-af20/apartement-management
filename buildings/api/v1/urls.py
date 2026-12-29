from django.urls import path

from .views import (
    BuildingListCreateView,
    BuildingDetailView,
    BuildingDeleteView,
    UnitListCreateView,
    UnitDetailView,
)

urlpatterns = [
    path("list-create/", BuildingListCreateView.as_view(), name="building-list-create"),
    path("detail/<int:pk>/", BuildingDetailView.as_view(), name="building-detail"),
    path("delete/<int:pk>/", BuildingDeleteView.as_view(), name="Building-delete"),
    path("units/list-create/", UnitListCreateView.as_view(), name="unit-list-create"),
    path("units/detail/<int:pk>/", UnitDetailView.as_view(), name="unit-detail"),
]
