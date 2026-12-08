from __future__ import annotations

from os import urandom
from typing import TYPE_CHECKING
from typing import Final

import material_controller as mc


if TYPE_CHECKING:
    from cadwork import MaterialId


_MAX_MATERIAL_NAME_LENGTH = 30
"""Maximum number of characters for a material name."""


def get_exact_material_id(name: str) -> MaterialId:
    """Get material with exactly the provided name.

    NOTE: If the exact name doesn't exist, Cadwork API returns the first material that matches the start of the name.
    We create this helper to get only exact matches.

    Parameters
    ----------
    name : str
        Material name.

    Returns
    -------
    MaterialId
        Material ID, `0` for non-existing material.
    """
    material_id = mc.get_material_id(name)
    if material_id != 0 and mc.get_name(material_id) == name:
        return material_id
    return 0


def _ensure_name_is_valid(name: str) -> None:
    """Ensure material name is valid.

    Parameters
    ----------
    name : str
        Material name.

    Raises
    ------
    ValueError
        If material name is empty or too long.
    """
    if name == "":
        raise ValueError("Material name cannot be empty")
    if len(name) > _MAX_MATERIAL_NAME_LENGTH:
        raise ValueError(f"Material name cannot be longer than {_MAX_MATERIAL_NAME_LENGTH} characters")


class Material:
    """A material used in a Cadwork project."""

    id: Final[MaterialId]

    @classmethod
    def create(cls, name: str, raise_on_duplicate: bool = True) -> Material:
        """Create new material.

        Parameters
        ----------
        name : str
            New material name.
        raise_on_duplicate : bool
            Whether to raise an error if the material name is already in use. Otherwise, returns the existing material.

        Returns
        -------
        Material
            New material instance.

        Raises
        ------
        ValueError
            If material name is empty, too long or already in use.
        """
        _ensure_name_is_valid(name)

        # Return existing material or raise on duplicate
        cadwork_id = get_exact_material_id(name)
        if cadwork_id != 0:
            if raise_on_duplicate:
                raise ValueError(f"Name is already in use in material #{cadwork_id}")
            return cls(cadwork_id)

        # Create new material
        # NOTE: `mc.create_material()` also returns the first material that matches the start of the name.
        # Thus, we do some trickery to avoid this behavior.
        tmp_name = urandom(_MAX_MATERIAL_NAME_LENGTH // 2).hex()
        cadwork_id = mc.create_material(tmp_name)
        mc.set_name(cadwork_id, name)
        return cls(cadwork_id)

    def __init__(self, cadwork_id: MaterialId) -> None:
        """Create new instance wrapping a Cadwork material.

        NOTE: Avoid calling directly, use ``Project.material()`` instead to get an error in case of invalid ID.

        Parameters
        ----------
        cadwork_id : MaterialId
            Cadwork material ID.
        """
        self.id = cadwork_id

    @property
    def name(self) -> str:
        """Material name.

        NOTE: This has to be unique, no other material in the project can have the same name.
        """
        raw_value = mc.get_name(self.id)
        if raw_value == "":
            raise RuntimeError(f"Cadwork material #{self.id} no longer exists")
        return raw_value

    @name.setter
    def name(self, value: str) -> None:
        _ensure_name_is_valid(value)

        # Ignore if value doesn't change
        if self.name == value:
            return

        # Raise on duplicate name
        cadwork_id = get_exact_material_id(value)
        if cadwork_id != 0:
            raise ValueError(f"Name is already in use in material #{cadwork_id}")

        # Call Cadwork API
        mc.set_name(self.id, value)

    @property
    def group(self) -> str | None:
        """Material group name."""
        raw_value = mc.get_group(self.id)
        return None if raw_value == "" else raw_value

    @group.setter
    def group(self, value: str | None) -> None:
        mc.set_group(self.id, value or "")

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Material) and self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)

    def __repr__(self) -> str:
        try:
            return f"Material(id={self.id!r}, name={self.name!r})"
        except RuntimeError:
            return f"Material(id={self.id!r}, name=<invalid>)"
