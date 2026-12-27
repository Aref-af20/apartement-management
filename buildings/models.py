from django.db import models
from django.conf import settings
# Create your models here.




class Building(models.Model):
    name = models.CharField(max_length=150)
    address = models.TextField()
    floors_count = models.PositiveSmallIntegerField()
    units_count = models.PositiveSmallIntegerField()
    manager = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="managed_buildings")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Unit(models.Model):
    building = models.ForeignKey(
        Building, on_delete=models.CASCADE, related_name='units')

    unit_number = models.CharField(max_length=10)
    floor = models.PositiveSmallIntegerField()
    area = models.DecimalField(max_digits=8, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True),
    updated_at = models.DateTimeField(auto_now=True)


    class Meta: 
        constraints = [
            models.UniqueConstraint(
                fields= ["building", "unit_number"],
                name = 'unique unit_number_per_building')
            ]

        def __str__(self):
            return f"{self.building.name} - Unit {self.unit_number}"