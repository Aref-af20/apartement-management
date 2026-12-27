from django.contrib import admin
from .models import Building, Unit
# Register your models here.



@admin.register(Building)
class BuildingAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'manager', 'floors_count', 'units_count', 'created_at',)

    search_fields = ('name', 'address', 'manager__username')




@admin.register(Unit)
class UnitgAdmin(admin.ModelAdmin):
    list_display = ('id', 'building', 'unit_number' , 'floor', 'area')

    list_filter = ('building', 'floor')

    search_fields = ('unit_number', 'building__name')