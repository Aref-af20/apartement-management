from rest_framework import serializers

from buildings.models import Building, Unit


class BuildingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Building
        fields = [
            "id",
            "name",
            "address",
            "floors_count",
            "units_count",
            "manager",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]


class UnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Unit
        fields = [
            "id",
            "building",
            "unit_number",
            "floor",
            "area",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "created_at", "updated_at"]

        
    def validate_building(self, building):
        request = self.context.get("request")

        if request and request.user.is_authenticated:
            user = request.user

            if (
                user.role == "BUILDING_MANAGER"
                and building.manager_id != user.id
            ):
                raise serializers.ValidationError(
                    "You can only manage units in your own building."
                )

        return building    
