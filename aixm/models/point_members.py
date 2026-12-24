from __future__ import annotations

from dataclasses import dataclass

from aixm.models.point_array_property_type import PointArrayPropertyType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class PointMembers(PointArrayPropertyType):
    """
    This property element contains a list of points.

    The order of the elements is significant and shall be preserved when
    processing the array.
    """

    class Meta:
        name = "pointMembers"
        namespace = "http://www.opengis.net/gml/3.2"
