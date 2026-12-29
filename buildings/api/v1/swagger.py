from drf_yasg.utils import swagger_auto_schema


# Building API Documention

building_list_docs = swagger_auto_schema(
    operation_summary="List Buildings",
    operation_description="Retrieve a list of all registered buildings.",
    operation_id="list_buildings",
    tags=["Buildings"],
)

building_create_docs = swagger_auto_schema(
    operation_summary="Create Building",
    operation_description="Register a new building in the system.",
    operation_id="create_building",
    tags=["Buildings"],
)



building_retrieve_docs = swagger_auto_schema(
    operation_summary="Retrieve Building Details",
    operation_description="Retrieve the details of a specific building.",
    operation_id="retrieve_building",
    tags=["Buildings"],
)

building_update_docs = swagger_auto_schema(
    operation_summary="Update Building",
    operation_description="Replace the details of an existing building.",
    operation_id="update_building",
    tags=["Buildings"],
)

building_partial_update_docs = swagger_auto_schema(
    operation_summary="Partially Update Building",
    operation_description="Update selected fields of an existing building.",
    operation_id="partial_update_building",
    tags=["Buildings"],
)

building_delete_docs = swagger_auto_schema(
    operation_summary="Delete Building",
    operation_description="Delete a specific building from the system.",
    operation_id="delete_building",
    tags=["Buildings"],
)


# Unit API Documentation

unit_list_docs = swagger_auto_schema(
    operation_summary="List Units",
    operation_description="Retrieve a list of all registered units.",
    operation_id="list_units",
    tags=["Units"],
)

unit_create_docs = swagger_auto_schema(
    operation_summary="Create Unit",
    operation_description="Register a new unit in a building.",
    operation_id="create_unit",
    tags=["Units"],
)

unit_retrieve_docs = swagger_auto_schema(
    operation_summary="Retrieve Unit Details",
    operation_description="Retrieve the details of a specific unit.",
    operation_id="retrieve_unit",
    tags=["Units"],
)

unit_update_docs = swagger_auto_schema(
    operation_summary="Update Unit",
    operation_description="Replace the details of an existing unit.",
    operation_id="update_unit",
    tags=["Units"],
)

unit_partial_update_docs = swagger_auto_schema(
    operation_summary="Partially Update Unit",
    operation_description="Update selected fields of an existing unit.",
    operation_id="partial_update_unit",
    tags=["Units"],
)

unit_delete_docs = swagger_auto_schema(
    operation_summary="Delete Unit",
    operation_description="Delete a specific unit from the system.",
    operation_id="delete_unit",
    tags=["Units"],
)
