import element_controller as ec
import geometry_controller as gc
from compas.geometry import Frame
from compas.geometry import Vector
from typing_extensions import Self

from compas_cadwork.conversions.primitives import point_to_cadwork
from compas_cadwork.conversions.primitives import point_to_compas
from compas_cadwork.conversions.primitives import vector_to_cadwork
from compas_cadwork.conversions.primitives import vector_to_compas
from compas_cadwork.elements.element import Element
from compas_cadwork.elements.element import T
from compas_cadwork.transaction import notify_element_creation
from compas_cadwork.transaction import notify_element_modification


class OrientedElement(Element[T]):
    """Cadwork element with a frame (position and rotation)."""

    @property
    def frame(self) -> Frame:
        """Reference frame."""
        p1 = point_to_compas(gc.get_p1(self.id))
        x_axis = vector_to_compas(gc.get_xl(self.id))
        y_axis = vector_to_compas(gc.get_yl(self.id))
        return Frame(p1, x_axis, y_axis)

    @frame.setter
    def frame(self, value: Frame) -> None:
        old_p1 = gc.get_p1(self.id)
        old_x_axis = gc.get_xl(self.id)
        old_y_axis = gc.get_yl(self.id)
        new_p1 = point_to_cadwork(value.point)
        new_x_axis = vector_to_cadwork(value.xaxis)
        new_y_axis = vector_to_cadwork(value.yaxis)
        ec.apply_transformation_coordinate(
            [self.id],
            old_p1,
            old_x_axis,
            old_y_axis,
            new_p1,
            new_x_axis,
            new_y_axis,
        )
        notify_element_modification(self.id)

    def translate(self, vector: Vector) -> None:
        """Translate element by the given vector.

        Parameters
        ----------
        vector : Vector
            The vector by which to translate the element.
        """
        ec.move_element([self.id], vector_to_cadwork(vector))
        notify_element_modification(self.id)

    def duplicate(self, vector: Vector) -> Self:
        """Duplicate element by the given vector.

        Parameters
        ----------
        vector : Vector
            The vector by which to duplicate the element.

        Returns
        -------
        Self
            New element.
        """
        new_element_ids = ec.copy_elements([self.id], vector_to_cadwork(vector))
        if len(new_element_ids) != 1:
            raise RuntimeError(f"Failed to copy Cadwork element with ID {self.id}")
        notify_element_creation(new_element_ids[0])
        return self.__class__(new_element_ids[0])
