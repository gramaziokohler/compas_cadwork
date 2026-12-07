from datetime import date
from unittest import mock
from uuid import UUID

import pytest
from typing_extensions import assert_type

from compas_cadwork.ifc_uuid import IfcUUID
from compas_cadwork.materials.layer_stack import AnyLayerStack
from compas_cadwork.materials.layer_stack import FloorLayerStack
from compas_cadwork.materials.layer_stack import RoofLayerStack
from compas_cadwork.materials.layer_stack import WallLayerStack
from compas_cadwork.project import Project
from compas_cadwork.storey import Storey


def test_gets_guid(cadwork) -> None:
    project = Project()
    cadwork.uc.get_project_guid.return_value = "{12345678-AAAA-BBBB-CCCC-DDEE12345678}"
    assert project.guid == UUID("12345678-aaaa-bbbb-cccc-ddee12345678")


def test_gets_name(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.uc.get_project_name.return_value = "???"
    assert project.name is None
    cadwork.uc.get_project_name.return_value = ""
    assert project.name is None

    # With value
    cadwork.uc.get_project_name.return_value = "Project Name"
    assert project.name == "Project Name"


def test_sets_name(cadwork) -> None:
    project = Project()

    # Without value
    project.name = None
    cadwork.uc.set_project_name.assert_called_with("")

    # With value
    project.name = "Test Value"
    cadwork.uc.set_project_name.assert_called_with("Test Value")


def test_gets_part(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.uc.get_project_part.return_value = "???"
    assert project.part is None
    cadwork.uc.get_project_part.return_value = ""
    assert project.part is None

    # With value
    cadwork.uc.get_project_part.return_value = "Project Part"
    assert project.part == "Project Part"


def test_sets_part(cadwork) -> None:
    project = Project()

    # Without value
    project.part = None
    cadwork.uc.set_project_part.assert_called_with("")

    # With value
    project.part = "Test Value"
    cadwork.uc.set_project_part.assert_called_with("Test Value")


def test_gets_number(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.uc.get_project_number.return_value = "???"
    assert project.number is None
    cadwork.uc.get_project_number.return_value = ""
    assert project.number is None

    # With value
    cadwork.uc.get_project_number.return_value = "Project Number"
    assert project.number == "Project Number"


def test_sets_number(cadwork) -> None:
    project = Project()

    # Without value
    project.number = None
    cadwork.uc.set_project_number.assert_called_with("")

    # With value
    project.number = "Test Value"
    cadwork.uc.set_project_number.assert_called_with("Test Value")


def test_gets_deadline(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.uc.get_project_deadline.return_value = "???"
    assert project.deadline is None
    cadwork.uc.get_project_deadline.return_value = ""
    assert project.deadline is None

    # With value
    cadwork.uc.get_project_deadline.return_value = "31.12.2026"
    assert project.deadline == date(2026, 12, 31)


def test_sets_deadline(cadwork) -> None:
    project = Project()

    # Without value
    project.deadline = None
    cadwork.uc.set_project_deadline.assert_called_with("")

    # With value
    project.deadline = date(2029, 1, 12)
    cadwork.uc.set_project_deadline.assert_called_with("12.01.2029")


def test_gets_architect(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.uc.get_project_architect.return_value = "???"
    assert project.architect is None
    cadwork.uc.get_project_architect.return_value = ""
    assert project.architect is None

    # With value
    cadwork.uc.get_project_architect.return_value = "Jane Doe"
    assert project.architect == "Jane Doe"


def test_sets_architect(cadwork) -> None:
    project = Project()

    # Without value
    project.architect = None
    cadwork.uc.set_project_architect.assert_called_with("")

    # With value
    project.architect = "Test Value"
    cadwork.uc.set_project_architect.assert_called_with("Test Value")


def test_gets_customer(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.uc.get_project_customer.return_value = "???"
    assert project.customer is None
    cadwork.uc.get_project_customer.return_value = ""
    assert project.customer is None

    # With value
    cadwork.uc.get_project_customer.return_value = "John Smith"
    assert project.customer == "John Smith"


def test_sets_customer(cadwork) -> None:
    project = Project()

    # Without value
    project.customer = None
    cadwork.uc.set_project_customer.assert_called_with("")

    # With value
    project.customer = "Test Value"
    cadwork.uc.set_project_customer.assert_called_with("Test Value")


def test_gets_designer(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.uc.get_project_designer.return_value = "???"
    assert project.designer is None
    cadwork.uc.get_project_designer.return_value = ""
    assert project.designer is None

    # With value
    cadwork.uc.get_project_designer.return_value = "Alice Scott"
    assert project.designer == "Alice Scott"


def test_sets_designer(cadwork) -> None:
    project = Project()

    # Without value
    project.designer = None
    cadwork.uc.set_project_designer.assert_called_with("")

    # With value
    project.designer = "Test Value"
    cadwork.uc.set_project_designer.assert_called_with("Test Value")


def test_gets_element_by_cadwork_id(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.ec.check_element_id.return_value = False
    with pytest.raises(ValueError, match=r"Could not find a Cadwork element with ID #1000"):
        _ = project.element(cadwork_id=1000)
    cadwork.ec.check_element_id.assert_called_once_with(1000)

    # With value
    cadwork.cadwork.element_type.return_value.is_panel.return_value = True
    cadwork.ec.check_element_id.return_value = True
    element = project.element(cadwork_id=12345)
    cadwork.ec.check_element_id.assert_called_with(12345)
    assert element.id == 12345


def test_gets_element_by_guid(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.ec.get_element_from_cadwork_guid.return_value = 0
    with pytest.raises(
        ValueError,
        match=r"Could not find a Cadwork element with GUID '{DEADBEEF-0000-0000-0000-000000000000}'",
    ):
        _ = project.element(guid=UUID("deadbeef-0000-0000-0000-000000000000"))

    # With value
    cadwork.cadwork.element_type.return_value.is_panel.return_value = True
    cadwork.ec.get_element_from_cadwork_guid.return_value = 12345
    cadwork.ec.get_element_cadwork_guid.return_value = "{2B21165D-9454-46A0-A992-6B4AA043D58D}"
    element = project.element(guid=UUID("2b21165d-9454-46a0-a992-6b4aa043d58d"))
    cadwork.ec.get_element_from_cadwork_guid.assert_called_with("{2B21165D-9454-46A0-A992-6B4AA043D58D}")
    cadwork.ec.get_element_cadwork_guid.assert_called_with(12345)
    assert element.id == 12345
    assert element.guid == UUID("2b21165d-9454-46a0-a992-6b4aa043d58d")


def test_gets_element_by_ifc_guid(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.bc.get_element_id_from_base64_ifc_guid.return_value = 0
    with pytest.raises(ValueError, match=r"Could not find a Cadwork element with IFC GUID '3UhRxl0000000000000000'"):
        _ = project.element(ifc_guid=IfcUUID("deadbeef-0000-0000-0000-000000000000"))

    # With value
    cadwork.cadwork.element_type.return_value.is_panel.return_value = True
    cadwork.bc.get_element_id_from_base64_ifc_guid.return_value = 54321
    element = project.element(ifc_guid=IfcUUID("921ab9eb-3b21-46c8-baa4-dfffc33b59be"))
    cadwork.bc.get_element_id_from_base64_ifc_guid.assert_called_with("2I6hdhEo56oBgat$$3Erc_")
    assert element.id == 54321
    cadwork.bc.get_ifc_guid.return_value = "{921AB9EB-3B21-46C8-BAA4-DFFFC33B59BE}"
    assert element.ifc_guid == IfcUUID("921ab9eb-3b21-46c8-baa4-dfffc33b59be")
    cadwork.bc.get_ifc_guid.assert_called_with(54321)


def test_gets_elements(cadwork) -> None:
    project = Project()

    # Without elements
    cadwork.ec.get_all_identifiable_element_ids.return_value = []
    assert len(list(project.elements())) == 0

    # With elements
    cadwork.cadwork.element_type.return_value.is_panel.return_value = True
    cadwork.ec.get_all_identifiable_element_ids.return_value = [505, 404, 303, 202, 101]
    assert [x.id for x in project.elements()] == [505, 404, 303, 202, 101]


def test_gets_selected_elements(cadwork) -> None:
    project = Project()

    # Without elements
    cadwork.ec.get_active_identifiable_element_ids.return_value = []
    assert len(list(project.selected_elements())) == 0

    # With elements
    cadwork.cadwork.element_type.return_value.is_panel.return_value = True
    cadwork.ec.get_active_identifiable_element_ids.return_value = [505, 404, 303, 202, 101]
    assert [x.id for x in project.selected_elements()] == [505, 404, 303, 202, 101]


def test_gets_material_by_cadwork_id(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.mc.get_name.return_value = ""
    with pytest.raises(ValueError, match=r"Could not find a Cadwork material with ID #1000"):
        _ = project.material(cadwork_id=1000)
    cadwork.mc.get_name.assert_called_once_with(1000)

    # With value
    cadwork.mc.get_name.return_value = "Material Name"
    material = project.material(cadwork_id=12345)
    cadwork.mc.get_name.assert_called_with(12345)
    assert material.id == 12345


def test_gets_material_by_name(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.mc.get_material_id.return_value = 0
    with pytest.raises(ValueError, match=r"Could not find a Cadwork material with name 'Test Value'"):
        _ = project.material(name="Test Value")
    cadwork.mc.get_material_id.assert_called_once_with("Test Value")

    # With value
    cadwork.mc.get_material_id.return_value = 12345
    cadwork.mc.get_name.return_value = "Material Name"
    material = project.material(name="Material Name")
    cadwork.mc.get_material_id.assert_called_with("Material Name")
    cadwork.mc.get_name.assert_called_with(12345)
    assert material.id == 12345


def test_raises_on_getting_material_by_name_when_longer_name_exists(cadwork) -> None:
    project = Project()
    cadwork.mc.get_material_id.return_value = 12345
    cadwork.mc.get_name.return_value = "Holzfaser"
    with pytest.raises(ValueError, match=r"Could not find a Cadwork material with name 'Holz'"):
        _ = project.material(name="Holz")
    cadwork.mc.get_material_id.assert_called_once_with("Holz")
    cadwork.mc.get_name.assert_called_once_with(12345)


def test_creates_material_by_name(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.mc.get_material_id.return_value = 0
    cadwork.mc.create_material.return_value = 1000
    material = project.material(name="Test Value", create=True)
    assert material.id == 1000
    cadwork.mc.get_material_id.assert_called_once_with("Test Value")
    cadwork.mc.create_material.assert_called_once()
    cadwork.mc.set_name.assert_called_once_with(1000, "Test Value")
    cadwork.mc.get_material_id.reset_mock()
    cadwork.mc.create_material.reset_mock()
    cadwork.mc.set_name.reset_mock()

    # With value
    cadwork.mc.get_material_id.return_value = 2000
    cadwork.mc.get_name.return_value = "Existing Name"
    material = project.material(name="Existing Name", create=True)
    assert material.id == 2000
    cadwork.mc.get_material_id.assert_called_once_with("Existing Name")
    cadwork.mc.create_material.assert_not_called()


def test_creates_material_by_name_when_longer_name_exists(cadwork) -> None:
    project = Project()
    cadwork.mc.get_material_id.return_value = 2000
    cadwork.mc.get_name.return_value = "Holzfaser"
    cadwork.mc.create_material.return_value = 3000
    material = project.material(name="Holz", create=True)
    assert material.id == 3000
    cadwork.mc.get_material_id.assert_called_once_with("Holz")
    cadwork.mc.get_name.assert_called_once_with(2000)
    cadwork.mc.create_material.assert_called_once()
    cadwork.mc.set_name.assert_called_once_with(3000, "Holz")


def test_gets_materials(cadwork) -> None:
    project = Project()

    # Without materials
    cadwork.mc.get_all_materials.return_value = []
    assert len(list(project.materials())) == 0

    # With materials
    cadwork.mc.get_all_materials.return_value = [100, 200, 300, 301]
    assert [x.id for x in project.materials()] == [100, 200, 300, 301]


def test_gets_layer_stack_by_cadwork_id(cadwork) -> None:
    cadwork.mlc.get_multi_layer_framed_floors.return_value = [100]
    cadwork.mlc.get_multi_layer_solid_floors.return_value = [200, 300]
    cadwork.mlc.get_multi_layer_framed_roofs.return_value = [400, 500]
    cadwork.mlc.get_multi_layer_solid_roofs.return_value = [600]
    cadwork.mlc.get_multi_layer_walls.return_value = [700]
    cadwork.mlc.get_multi_layer_log_walls.return_value = [800]
    cadwork.mlc.get_multi_layer_solid_walls.return_value = [900]
    project = Project()

    # Without value
    with pytest.raises(ValueError, match=r"Could not find a Cadwork layer stack with ID #101"):
        _ = project.layer_stack(cadwork_id=101)

    # Without type filter
    layer_stack = project.layer_stack(cadwork_id=800)
    assert_type(layer_stack, AnyLayerStack)
    assert layer_stack == WallLayerStack(800)

    # With type filter
    layer_stack = project.layer_stack(cadwork_id=500, stack_type=RoofLayerStack)
    assert_type(layer_stack, RoofLayerStack)
    assert layer_stack == RoofLayerStack(500)


def test_gets_layer_stacks(cadwork) -> None:
    cadwork.mlc.get_multi_layer_framed_floors.return_value = [100, 200]
    cadwork.mlc.get_multi_layer_solid_floors.return_value = []
    cadwork.mlc.get_multi_layer_framed_roofs.return_value = [300]
    cadwork.mlc.get_multi_layer_solid_roofs.return_value = []
    cadwork.mlc.get_multi_layer_walls.return_value = [400]
    cadwork.mlc.get_multi_layer_log_walls.return_value = []
    cadwork.mlc.get_multi_layer_solid_walls.return_value = []
    project = Project()
    assert list(project.layer_stacks()) == [
        FloorLayerStack(100),
        FloorLayerStack(200),
        RoofLayerStack(300),
        WallLayerStack(400),
    ]


def test_gets_storey(cadwork) -> None:
    project = Project()

    # Without value
    cadwork.bc.get_all_storeys.return_value = []
    with pytest.raises(ValueError, match=r"Could not find a Cadwork storey with name 'S' in building 'B'"):
        _ = project.storey(name="S", building="B")
    cadwork.bc.get_all_storeys.assert_called_once_with("B")

    # With value
    cadwork.bc.get_all_storeys.return_value = ["EG", "Storey Name"]
    storey = project.storey(name="Storey Name", building="Building Name")
    cadwork.bc.get_all_storeys.assert_called_with("Building Name")
    assert storey.name == "Storey Name"
    assert storey.building == "Building Name"


def test_creates_storey(cadwork) -> None:
    project = Project()
    cadwork.bc.get_all_storeys.return_value = ["OG", "EG", "Existing Storey"]
    storey = project.storey(name="Existing Storey", building="Existing Building", create=True)
    assert storey.name == "Existing Storey"
    assert storey.building == "Existing Building"
    cadwork.bc.get_all_storeys.assert_not_called()
    cadwork.bc.set_building_and_storey.assert_called_once_with([], "Existing Building", "Existing Storey")


def test_gets_storeys(cadwork) -> None:
    cadwork.bc.get_all_buildings.return_value = ["B1", "B2"]
    cadwork.bc.get_all_storeys.side_effect = lambda x: ["D", "E", "E0", "E1"] if x == "B1" else ["C", "D", "E"]
    project = Project()

    # Without building
    assert list(project.storeys()) == [
        Storey(name="D", building="B1"),
        Storey(name="E", building="B1"),
        Storey(name="E0", building="B1"),
        Storey(name="E1", building="B1"),
        Storey(name="C", building="B2"),
        Storey(name="D", building="B2"),
        Storey(name="E", building="B2"),
    ]
    cadwork.bc.get_all_buildings.assert_called_once()
    cadwork.bc.get_all_storeys.assert_has_calls([mock.call("B1"), mock.call("B2")])
    cadwork.bc.get_all_buildings.reset_mock()
    cadwork.bc.get_all_storeys.reset_mock()

    # With building
    assert list(project.storeys(building="B2")) == [
        Storey(name="C", building="B2"),
        Storey(name="D", building="B2"),
        Storey(name="E", building="B2"),
    ]
    cadwork.bc.get_all_buildings.assert_not_called()
    cadwork.bc.get_all_storeys.assert_called_once_with("B2")


def test_contains_attributes(cadwork) -> None:
    cadwork.uc.get_project_user_attribute.side_effect = lambda x: "Test Value" if x == 100 else "???"
    project = Project()
    assert 200 not in project.attributes
    cadwork.uc.get_project_user_attribute.assert_called_once_with(200)
    assert 100 in project.attributes
    cadwork.uc.get_project_user_attribute.assert_called_with(100)


def test_gets_attributes(cadwork) -> None:
    cadwork.uc.get_project_user_attribute.side_effect = lambda x: "Test Value" if x == 100 else "???"
    project = Project()
    with pytest.raises(KeyError):
        _ = project.attributes[200]
    cadwork.uc.get_project_user_attribute.assert_called_once_with(200)
    assert project.attributes[100] == "Test Value"
    cadwork.uc.get_project_user_attribute.assert_called_with(100)


def test_sets_attributes(cadwork) -> None:
    project = Project()
    project.attributes[100] = "New Value"
    cadwork.uc.set_project_user_attribute.assert_called_once_with(100, "New Value")


def test_deletes_attributes(cadwork) -> None:
    cadwork.uc.get_project_user_attribute.side_effect = lambda x: "Test Value" if x == 100 else "???"
    project = Project()
    with pytest.raises(KeyError):
        del project.attributes[200]
    cadwork.uc.get_project_user_attribute.assert_called_once_with(200)
    cadwork.uc.set_project_user_attribute.assert_not_called()
    del project.attributes[100]
    cadwork.uc.get_project_user_attribute.assert_called_with(100)
    cadwork.uc.set_project_user_attribute.assert_called_with(100, "")


def test_raises_on_iterate_attributes() -> None:
    project = Project()
    with pytest.raises(TypeError):
        _ = list(project.attributes.keys())
    with pytest.raises(TypeError):
        _ = len(project.attributes)


def test_contains_attribute_keys(cadwork) -> None:
    cadwork.uc.get_project_user_attribute_name.side_effect = lambda x: "Test Value" if x == 100 else ""
    project = Project()
    assert 200 not in project.attribute_keys
    cadwork.uc.get_project_user_attribute_name.assert_called_once_with(200)
    assert 100 in project.attribute_keys
    cadwork.uc.get_project_user_attribute_name.assert_called_with(100)


def test_gets_attribute_keys(cadwork) -> None:
    cadwork.uc.get_project_user_attribute_name.side_effect = lambda x: "Test Value" if x == 100 else ""
    project = Project()
    with pytest.raises(KeyError):
        _ = project.attribute_keys[200]
    cadwork.uc.get_project_user_attribute_name.assert_called_once_with(200)
    assert project.attribute_keys[100] == "Test Value"
    cadwork.uc.get_project_user_attribute_name.assert_called_with(100)


def test_sets_attribute_keys(cadwork) -> None:
    project = Project()
    project.attribute_keys[100] = "New Value"
    cadwork.uc.set_project_user_attribute_name.assert_called_once_with(100, "New Value")


def test_deletes_attribute_keys(cadwork) -> None:
    cadwork.uc.get_project_user_attribute_name.side_effect = lambda x: "Test Value" if x == 100 else ""
    project = Project()
    with pytest.raises(KeyError):
        del project.attribute_keys[200]
    cadwork.uc.get_project_user_attribute_name.assert_called_once_with(200)
    cadwork.uc.set_project_user_attribute_name.assert_not_called()
    del project.attribute_keys[100]
    cadwork.uc.get_project_user_attribute_name.assert_called_with(100)
    cadwork.uc.set_project_user_attribute_name.assert_called_with(100, "")


def test_raises_on_iterate_attribute_keys() -> None:
    project = Project()
    with pytest.raises(TypeError):
        _ = list(project.attribute_keys.keys())
    with pytest.raises(TypeError):
        _ = len(project.attribute_keys)


def test_contains_data(cadwork) -> None:
    cadwork.uc.get_project_data.side_effect = lambda x: "Test Value" if x == "existingKey" else ""
    project = Project()
    assert "missingKey" not in project.data
    cadwork.uc.get_project_data.assert_called_once_with("missingKey")
    assert "existingKey" in project.data
    cadwork.uc.get_project_data.assert_called_with("existingKey")


def test_gets_data(cadwork) -> None:
    cadwork.uc.get_project_data.side_effect = lambda x: "Test Value" if x == "existingKey" else ""
    project = Project()
    with pytest.raises(KeyError):
        _ = project.data["missingKey"]
    cadwork.uc.get_project_data.assert_called_once_with("missingKey")
    assert project.data["existingKey"] == "Test Value"
    cadwork.uc.get_project_data.assert_called_with("existingKey")


def test_sets_data(cadwork) -> None:
    project = Project()
    project.data["newKey"] = "New Value"
    cadwork.uc.set_project_data.assert_called_once_with("newKey", "New Value")


def test_deletes_data(cadwork) -> None:
    cadwork.uc.get_project_data.side_effect = lambda x: "Test Value" if x == "existingKey" else ""
    project = Project()
    with pytest.raises(KeyError):
        del project.data["missingKey"]
    cadwork.uc.get_project_data.assert_called_once_with("missingKey")
    cadwork.uc.delete_project_data.assert_not_called()
    del project.data["existingKey"]
    cadwork.uc.get_project_data.assert_called_with("existingKey")
    cadwork.uc.delete_project_data.assert_called_with("existingKey")


def test_iterates_data(cadwork) -> None:
    data = {
        "1st": "First",
        "2nd": "Second",
        "3rd": "",
        "4th": "Fourth",
    }
    cadwork.uc.get_project_data_keys.return_value = list(data.keys())
    cadwork.uc.get_project_data.side_effect = lambda x: data[x]
    project = Project()
    assert len(project.data) == 3
    assert list(project.data.keys()) == ["1st", "2nd", "4th"]
    assert list(project.data.values()) == ["First", "Second", "Fourth"]


def test_repr(cadwork) -> None:
    project = Project()
    cadwork.uc.get_project_guid.return_value = "{12345678-AAAA-BBBB-CCCC-DDEE12345678}"
    cadwork.uc.get_project_name.return_value = "???"
    assert repr(project) == "Project(guid=UUID('12345678-aaaa-bbbb-cccc-ddee12345678'), name=None)"
